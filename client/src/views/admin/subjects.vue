<template>
  <AdminNavbar />
    <div class="main_cont">
      <Response :messages="messages" @clear="messages = []" />
      <!-- Subject display -->
      <div class="card mb-4 shadow-lg rounded-4 d-flex" style="margin:auto; max-width: 80vw;">
            <h3 class="mt-4 text-center">Subjects</h3>
            <div class="p-3">
              <div v-if="subjects.length === 0" class="text-muted text-center">No Subjects found.</div>
                <details v-for="subject in subjects" :key="subject.id" class="card mt-2 mb-2">
                <summary>{{ subject.code }} - {{ subject.name }}</summary>
                <div style="padding-left: 2%;">
                    <p><strong>Code:</strong> {{ subject.code }}</p>
                    <p><strong>Name:</strong> {{ subject.name }}</p>
                    <p><strong>Description:</strong> {{ subject.description }}</p>
                </div>
                </details>
            </div>
        </div>
      <!-- Add Subject -->
      <div class="card mb-4 shadow-lg rounded-4 d-flex" style="margin:auto; max-width: 80vw;">
        <h3 class="mt-4 text-center">Add Subject</h3>
        <form @submit.prevent="add_sub">
          <input class="form-control mt-3" v-model="new_sub.code" placeholder="Course Code" required />
          <input class="form-control mt-3" v-model="new_sub.subject" placeholder="Subject Name" required />
          <input class="form-control mt-3" v-model="new_sub.description" placeholder="Description" required />
          <button class="btn btn-primary mt-3 mb-3" type="submit">Add</button>
        </form>
      </div>
  
      <!-- Edit Subject -->
      <div class="card mb-4 shadow-lg rounded-4 d-flex" style="margin:auto; max-width: 80vw;">
        <h3 class="mt-4 text-center">Edit Subject</h3>
        <!-- Subject Selectiont -->
        <form @submit.prevent="load_edit" id="load_edit" style="display: block;">
          <sub_list :subjects="subjects" v-model:sid="edit_sid" />
          <button class="btn btn-primary mt-3 mb-3" type="submit">Next</button>
        </form>

        <form @submit.prevent="edit_sub" id="edit_form" style="display: none;">
          <input class="form-control mt-3" v-model="edit_val.subject" placeholder="New Subject Name" required />
          <input class="form-control mt-3" v-model="edit_val.description" placeholder="New Description" required />
          <button class="btn btn-warning mt-3 mb-3" type="submit">Update</button>
        </form>
      </div>
  
      <!-- Delete Subject -->
      <div class="card mb-4 shadow-lg rounded-4 d-flex" style="margin:auto; max-width: 80vw;">
        <h3 class="mt-4 text-center">Delete Subject</h3>
        <form @submit.prevent="del_sub">
          <sub_list :subjects="subjects" v-model:sid="del_sid" />
          <button class="btn btn-danger mt-3 mb-3" type="submit">Delete</button>
        </form>
      </div>
    </div>
</template>
  
<script setup>
import { ref, onMounted, watch } from 'vue'
import sub_list from '@/components/list/subject.vue'


const subjects = ref([])
const edit_sid = ref('')
const del_sid = ref('')
const messages = ref([])

const new_sub = ref({ code: '', subject: '', description: '' })
const edit_val = ref({ name: '', description: '' })

onMounted(load_sub)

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
  
async function add_sub() {
  const res = await fetch('http://localhost:5000/api/subjects', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      Authorization: `Bearer ${localStorage.getItem('token')}`
    },
    body: JSON.stringify(new_sub.value)
  });

  const data = await res.json()
  if (!res.ok) {
    messages.value = [{ type: 'error', text: data.error || data.msg || 'Failed to add subject' }];
    return;
  }
  messages.value = [{ type: 'success', text: data.message || 'Subject added' }];
  load_sub();
  new_sub.value = { code: '', subject: '', description: '' };
}

async function load_edit() {
  const selected = subjects.value.find(s => s.id == edit_sid.value)
  if (!selected) return
  
  edit_val.value.subject = selected.name
  edit_val.value.description = selected.description

  const sel = document.getElementById('load_edit')
  if (sel) sel.style.display = 'none'
  const form = document.getElementById('edit_form')
  if (form) form.style.display = 'block'
}

async function edit_sub() {
  const res = await fetch('http://localhost:5000/api/subjects', {
    method: 'PUT',
    headers: {
      'Content-Type': 'application/json',
      Authorization: `Bearer ${localStorage.getItem('token')}`
    },
    body: JSON.stringify({
      sub_id: edit_sid.value,
      ...edit_val.value
    })
  })

  const data = await res.json()

  if (!res.ok) {
    messages.value = [{ type: 'error', text: data.error || data.msg || 'Failed to Edit subject' }];
    return;
  }

  messages.value = [{ type: 'success', text: data.message || 'Subject Edited' }];
  load_sub();
  edit_sid.value = '';
  const sel = document.getElementById('load_edit')
    if (sel) sel.style.display = 'block'
    const form = document.getElementById('edit_form')
    if (form) form.style.display = 'none'
}
  
async function del_sub() {
  if (!confirm('Are you sure you want to delete this subject?')) return

  const res = await fetch('http://localhost:5000/api/subjects', {
    method: 'DELETE',
    headers: {
      'Content-Type': 'application/json',
      Authorization: `Bearer ${localStorage.getItem('token')}`
    },
    body: JSON.stringify({ sub_id: del_sid.value })
  })
  const data = await res.json()

  if (!res.ok) {
    messages.value = [{ type: 'error', text: data.error || 'Failed to Delete subject' }];
    return;
  }

  messages.value = [data.message || 'Subject deleted']
  load_sub()
  del_sid.value = '';
}
</script>
  