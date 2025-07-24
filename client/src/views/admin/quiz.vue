<template>
    <AdminNavbar />
    <div class="main_cont">
        <Response :messages="messages" @clear="messages = []" />

        <!-- Quiz display -->
        <div class="card mb-4 shadow-lg rounded-4 d-flex" style="margin:auto; max-width: 80vw;">
            <h3 class="mt-4 text-center">Quizzes</h3>
            <div class="p-3">
                <div v-if="quizzes.length === 0" class="text-muted text-center">No quizzes found.</div>
                <details v-for="quiz in quizzes" :key="quiz.id" class="card mt-2 mb-2">
                    <summary>{{ quiz.name }} - {{ quiz.chapter }}</summary>
                    <div style="padding-left: 2%;">
                        <p><strong>Name:</strong> {{ quiz.name }}</p>
                        <p><strong>Chapter:</strong> {{ quiz.chapter }}</p>
                        <p><strong>Description:</strong> {{ quiz.description }}</p>
                        <p><strong>Start:</strong> {{ new Date(quiz.start) }}</p>
                        <p><strong>End:</strong> {{ new Date(quiz.end) }}</p>
                        <p><strong>Duration:</strong> {{ quiz.dur }} minutes</p>
                        
                    </div>
                </details>
            </div>
        </div>

        <!-- Add Quiz-->
        <div class="card mb-4 shadow-lg rounded-4 d-flex" style="margin:auto; max-width: 80vw;">
            <h3 class="mt-4 text-center">Add Quiz</h3>
            <form @submit.prevent="add_quiz">
                <chap_list :chapters="chapters" v-model:cid="new_quiz.cid" />
                <input class="form-control mt-3" v-model="new_quiz.quiz" placeholder="Quiz Name" required />
                <input class="form-control mt-3" v-model="new_quiz.description" placeholder="Description" required />
                <label style="padding-top: 1%;padding-left: 1%;font-weight: bold;">Fill Date and Time</label>
                <input class="form-control mt-3" type="datetime-local" v-model="new_quiz.start" required>
                <input class="form-control mt-3" type="datetime-local" v-model="new_quiz.end" required>
                <input class="form-control mt-3" type="number" v-model="new_quiz.dur" placeholder="Quiz Duration (Minutes)" required>
                <button class="btn btn-primary mt-3 mb-3" type="submit">Add</button>
            </form>
        </div>

        <!-- Edit Quiz -->
        <div class="card mb-4 shadow-lg rounded-4 d-flex" style="margin:auto; max-width: 80vw;">
            <h3 class="mt-4 text-center">Edit Quiz</h3>

            <form @submit.prevent="load_edit" id="load_edit" style="display: block;">
                <quiz_list :quizzes="quizzes" v-model:qid="edit_qid" />
                <button class="btn btn-primary mt-3 mb-3" type="submit">Next</button>
            </form>

            <form @submit.prevent="edit_quiz" id="edit_form" style="display: none;">
                <input class="form-control mt-3" v-model="edit_val.quiz" placeholder="New Quiz Name" required />
                <input class="form-control mt-3" v-model="edit_val.description" placeholder="New Description" required />
                <label style="padding-top: 1%;padding-left: 1%;font-weight: bold;">Fill Date and Time</label>
                <input class="form-control mt-3" type="datetime-local" v-model="edit_val.start" required>
                <input class="form-control mt-3" type="datetime-local" v-model="edit_val.end" required>
                <input class="form-control mt-3" type="number" v-model="edit_val.dur" placeholder="Quiz Duration (Minutes)" required>
                <button class="btn btn-warning mt-3 mb-3" type="submit">Update</button>
            </form>
        </div>

        <!-- Delete Quiz -->
        <div class="card mb-4 shadow-lg rounded-4 d-flex" style="margin:auto; max-width: 80vw;">
            <h3 class="mt-4 text-center">Delete Quiz</h3>
            <form @submit.prevent="del_quiz">
                <quiz_list :quizzes="quizzes" v-model:qid="del_qid" />
                <button class="btn btn-danger mt-3 mb-3" type="submit">Delete</button>
            </form>
        </div>
    </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import chap_list from '@/components/list/chapter.vue'
import quiz_list from '@/components/list/quiz.vue'

const messages = ref([])

const chapters = ref([])
const quizzes = ref([])

const new_quiz = ref({ quiz:'', description:'', cid:'', start:'', end:'', dur:'' })
const edit_qid = ref('')
const edit_val = ref({ quiz:'', description:'', start:'', end:'', dur:'' })
const del_qid = ref('')

onMounted(load_quiz)

async function load_chap() {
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

async function load_quiz() {
    load_chap()
    const res = await fetch('http://localhost:5000/api/quiz', {
        method: 'GET',
        headers: {
            'Content-Type': 'application/json',
            Authorization: `Bearer ${localStorage.getItem('token')}`
        },
    });
    const data = await res.json()
    if (!res.ok) {
        messages.value = [{ type: 'error', text: data.error || data.msg || 'Failed to fetch quizzes' }];
        return;
    }
    quizzes.value = data.quizzes || []
}

async function add_quiz() {
    const res = await fetch('http://localhost:5000/api/quiz', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
            Authorization: `Bearer ${localStorage.getItem('token')}`
        },
        body: JSON.stringify(new_quiz.value)
    });

    const data = await res.json()
    if (!res.ok) {
        messages.value = [{ type: 'error', text: data.error || data.msg || 'Failed to add quiz' }];
        return;
    }
    messages.value = [{ type: 'success', text: data.message || 'Quiz added' }];
    load_quiz();
    new_quiz.value = {quiz:'', description:'', cid:'', start:'', end:'', dur:'' }
}

async function load_edit() {
    const selected = quizzes.value.find(q => q.id == edit_qid.value)
    if (!selected) return
  
    edit_val.value.quiz = selected.name
    edit_val.value.description = selected.description
    edit_val.value.start = selected.start
    edit_val.value.end = selected.end
    edit_val.value.dur = selected.dur

    const sel = document.getElementById('load_edit')
    if (sel) sel.style.display = 'none'
    const form = document.getElementById('edit_form')
    if (form) form.style.display = 'block'
}

async function edit_quiz() {
    const res = await fetch('http://localhost:5000/api/quiz', {
        method: 'PUT',
        headers: {
            'Content-Type': 'application/json',
            Authorization: `Bearer ${localStorage.getItem('token')}`
        },
        body: JSON.stringify({
            quiz_id: edit_qid.value,
            ...edit_val.value
        })
    })

    const data = await res.json()
    if (!res.ok) {
        messages.value = [{ type: 'error', text: data.error || data.msg || 'Failed to Edit quiz' }];
        return;
    }

    messages.value = [{ type: 'success', text: data.message || 'Quiz Edited' }];
    load_quiz();
    edit_qid.value = '';
    const sel = document.getElementById('load_edit')
    if (sel) sel.style.display = 'block'
    const form = document.getElementById('edit_form')
    if (form) form.style.display = 'none'
}

async function del_quiz() {
    if (!confirm('Are you sure you want to delete this quiz?')) return

    const res = await fetch('http://localhost:5000/api/quiz', {
        method: 'DELETE',
        headers: {
            'Content-Type': 'application/json',
            Authorization: `Bearer ${localStorage.getItem('token')}`
        },
        body: JSON.stringify({ quiz_id: del_qid.value })
    })
    const data = await res.json()

    if (!res.ok) {
        messages.value = [{ type: 'error', text: data.error || 'Failed to Delete quiz' }];
        return;
    }

    messages.value = [{ type: 'success', text: data.message || 'Quiz Deleted' }];
    load_quiz()
    del_qid.value = '';
}
</script>
