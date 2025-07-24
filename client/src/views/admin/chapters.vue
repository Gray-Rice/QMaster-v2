<template>
    <AdminNavbar />
    <div class="main_cont">
        <Response :messages="messages" @clear="messages = []" />
        <!-- Chapter display -->
        <div class="card mb-4 shadow-lg rounded-4 d-flex" style="margin:auto; max-width: 80vw;">
            <h3 class="mt-4 text-center">Chapters</h3>
                <div class="p-3">
                    <div v-if="chapters.length === 0" class="text-muted text-center">No Chapters found.</div>
                    <details v-for="chapter in chapters" :key="chapter.id" class="card mt-2 mb-2">
                        <summary>{{ chapter.code }} - {{ chapter.name }} ({{ chapter.subject }})</summary>
                        <div style="padding-left: 2%;">
                        <p><strong>Subject:</strong> {{ chapter.subject }}</p>
                        <p><strong>Code:</strong> {{ chapter.code }}</p>
                        <p><strong>Name:</strong> {{ chapter.name }}</p>
                        <p><strong>Description:</strong> {{ chapter.description }}</p>
                        </div>
                    </details>
                </div>
        </div>

        <!-- Add Chapter-->
        <div class="card mb-4 shadow-lg rounded-4 d-flex" style="margin:auto; max-width: 80vw;">
            <h3 class="mt-4 text-center">Add Chapter</h3>
            <form @submit.prevent="add_chap">
                <sub_list :subjects="subjects" v-model:sid="new_chap.sid" />
                <input class="form-control mt-3" v-model="new_chap.code" placeholder="Course Code" required />
                <input class="form-control mt-3" v-model="new_chap.chapter" placeholder="Chapter Name" required />
                <input class="form-control mt-3" v-model="new_chap.description" placeholder="Description" required />
                <button class="btn btn-primary mt-3 mb-3" type="submit">Add</button>
            </form>
        </div>

        <!-- Edit Chapter -->
        <div class="card mb-4 shadow-lg rounded-4 d-flex" style="margin:auto; max-width: 80vw;">
            <h3 class="mt-4 text-center">Edit Chapter</h3>
            <!-- Chapter Selectiont -->
            <form @submit.prevent="load_edit" id="load_edit" style="display: block;">
                <chap_list :chapters="chapters" v-model:cid="edit_cid" />
                <button class="btn btn-primary mt-3 mb-3" type="submit">Next</button>
            </form>
            <form @submit.prevent="edit_chap" id="edit_form" style="display: none;">
                <input class="form-control mt-3" v-model="edit_val.chapter" placeholder="New Chapter Name" required />
                <input class="form-control mt-3" v-model="edit_val.description" placeholder="New Description" required />
                <button class="btn btn-warning mt-3 mb-3" type="submit">Update</button>
            </form>
        </div>

        <!-- Delete Chapter -->
        <div class="card mb-4 shadow-lg rounded-4 d-flex" style="margin:auto; max-width: 80vw;">
            <h3 class="mt-4 text-center">Delete Chapter</h3>
                <form @submit.prevent="del_chap">
                <chap_list :chapters="chapters" v-model:cid="del_cid" />
                <button class="btn btn-danger mt-3 mb-3" type="submit">Delete</button>
                </form>
        </div>
    </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import sub_list from '@/components/list/subject.vue'
import chap_list from '@/components/list/chapter.vue'

const messages = ref([])

const subjects = ref([])
const chapters = ref([])

const new_chap = ref({ code: '', chapter: '', description: '', sid: '' })
const edit_cid = ref('')
const edit_val = ref({ chapter: '', description: '' })
const del_cid = ref('')


onMounted(load_chap)

async function load_sub() {
    const res = await fetch('http://localhost:5000/api/subjects', {
        method: 'GET',
        headers: {
            'Content-Type': 'application/json',
            Authorization: `Bearer ${localStorage.getItem('token')}`
        },
    });
    const data = await res.json()
    if (!res.ok) {
        messages.value = [{ type: 'error', text: data.error || data.msg || 'Failed to fetch subjects' }];
        return;
    }
    subjects.value = data.subjects || []
}

async function load_chap() {
    load_sub()
    const res = await fetch('http://localhost:5000/api/chapters', {
        method: 'GET',
            headers: {
            'Content-Type': 'application/json',
            Authorization: `Bearer ${localStorage.getItem('token')}`
        },
    });
    const data = await res.json()
    if (!res.ok) {
        messages.value = [{ type: 'error', text: data.error || data.msg || 'Failed to fetch chapters' }];
        return;
    }
    chapters.value = data.chapters || []
}

async function add_chap() {
    const res = await fetch('http://localhost:5000/api/chapters', {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json',
        Authorization: `Bearer ${localStorage.getItem('token')}`
    },
    body: JSON.stringify(new_chap.value)
    });

    const data = await res.json()
    if (!res.ok) {
        messages.value = [{ type: 'error', text: data.error || data.msg || 'Failed to add chapter' }];
        return;
    }
    messages.value = [{ type: 'success', text: data.message || 'Chapter added' }];
    load_chap();
    new_chap.value = { code: '', chapter: '', description: '', sid: '' }
}

async function load_edit() {
  const selected = chapters.value.find(c => c.id == edit_cid.value)
  if (!selected) return
  
  edit_val.value.chapter = selected.name
  edit_val.value.description = selected.description

  const sel = document.getElementById('load_edit')
  if (sel) sel.style.display = 'none'
  const form = document.getElementById('edit_form')
  if (form) form.style.display = 'block'
}

async function edit_chap() {
    const res = await fetch('http://localhost:5000/api/chapters', {
        method: 'PUT',
        headers: {
            'Content-Type': 'application/json',
            Authorization: `Bearer ${localStorage.getItem('token')}`
        },
        body: JSON.stringify({
        chap_id: edit_cid.value,
        ...edit_val.value
        })
    })

    const data = await res.json()

    if (!res.ok) {
        messages.value = [{ type: 'error', text: data.error || data.msg || 'Failed to Edit chapter' }];
        return;
    }

    messages.value = [{ type: 'success', text: data.message || 'Chapter Edited' }]
    load_chap();
    edit_cid.value = ''
    const sel = document.getElementById('load_edit')
    if (sel) sel.style.display = 'block'
    const form = document.getElementById('edit_form')
    if (form) form.style.display = 'none'
}

async function del_chap() {
    if (!confirm('Are you sure you want to delete this chapter?')) return

    const res = await fetch('http://localhost:5000/api/chapters', {
        method: 'DELETE',
        headers: {
            'Content-Type': 'application/json',
            Authorization: `Bearer ${localStorage.getItem('token')}`
        },
        body: JSON.stringify({ chap_id: del_cid.value })
    })
    const data = await res.json()

    if (!res.ok) {
        messages.value = [{ type: 'error', text: data.error || 'Failed to Delete chapter' }];
        return;
    }

    messages.value = [{ type: 'success', text: data.message || 'Chapter Deleted' }];
    load_chap()
    del_cid.value = '';
}
</script>