<template>
  <AdminNavbar />
  <div class="main_cont">
    <Response :messages="messages" @clear="messages = []" />

    <!-- All Questions Grouped By Quiz -->
    <div class="card mb-4 shadow-lg rounded-4 d-flex" style="margin:auto; max-width: 80vw;">
      <h3 class="mt-4 text-center">All Questions (Grouped by Quiz)</h3>
      <div class="p-3">
        <div v-if="questions.length === 0" class="text-muted text-center">No questions found.</div>
        <details v-for="(quests, quiz) in questions" :key="quiz" class="card mt-2 mb-2">
          <summary><strong>{{ quiz }}</strong></summary>
          <ul class="list-group list-group-flush">
            <li class="list-group-item" v-for="(q, index) in quests" :key="q.id">
              <p><strong>Q{{ index + 1 }}:</strong> {{ q.qstatement }}</p>
              <ul>
                <li v-for="(opt, i) in q.options.filter(o => o && o !== '')" :key="i" >
                  Option {{ i + 1 }}: {{ opt }}
                </li>
              </ul>
              <p><strong>Correct Option:</strong> {{ q.copt }}</p>
            </li>
          </ul>
        </details>
      </div>
    </div>

    <!-- Add Questions Button -->
    <div class="card mb-4 shadow-lg rounded-4 d-flex" style="margin:auto; max-width: 80vw;">
      <h3 class="mt-4 mb-3 text-center">Add Questions</h3>
      <form @submit.prevent="add_form">
        <quiz_list :quizzes="quizzes" v-model:qid="add_quiz" />
        <input type="number" v-model.number="quest_count" class="form-control mt-3" placeholder="No. of Questions" required />
        <button type="submit" class="mt-3 mb-3 btn" style="background-color: #3b4f61; color: white;">Add Questions</button>
      </form>
    </div>

    <!-- Add Questions Popup  -->
    <div v-if="showAddForm" class="popup-overlay">
      <div class="popup-form">
        <h5 class="text-center">Enter {{ quest_count }} Questions</h5>
        <form @submit.prevent="submit_quests">
          <div v-for="n in quest_count" :key="n" class="form-control mb-3">
            <h6>Question {{ n }}</h6>
            <input class="form-control mb-1" v-model="new_quests[n - 1].qstatement" placeholder="Question Statement" required />
            <input v-for="i in 4" :key="i" class="form-control mb-1" v-model="new_quests[n - 1].options[i - 1]" :placeholder="`Option ${i}`" :required="i < 3" />
            <input type="number" class="form-control mb-1" v-model.number="new_quests[n - 1].copt" placeholder="Correct Option (1-4)" required max="4" />
          </div>
          <div class="d-flex justify-content-between">
            <button class="btn btn-secondary" @click.prevent="showAddForm = false">Cancel</button>
            <button class="btn btn-success" type="submit">Submit</button>
          </div>
        </form>
      </div>
    </div>

    <!-- Edit Questions -->
    <div class="card mb-4 shadow-lg rounded-4 d-flex" style="margin:auto; max-width: 80vw;">
      <h3 class="mt-4 mb-3 text-center">Edit Questions</h3>
      <form @submit.prevent="fetch_edit()">
        <quiz_list :quizzes="quizzes" v-model:qid="edit_qid" />
        <button type="submit" class="mt-3 mb-3 btn submit-btn">Next</button>
      </form>
      <div v-if="edit_quests.length">
        <form @submit.prevent="load_edit" id="load_edit" style="display: block;">
            <quest_list :questions="edit_quests" v-model:quid="edit_quid" />
            <button class="btn submit-btn mt-3 mb-3" type="submit">Edit</button>
        </form>
        <form @submit.prevent="edit_quest" id="edit_form" style="display: none;">
            <input class="form-control mt-3" v-model="edit_val.qstatement" placeholder="New Statement" required />
            <input v-for="i in 4" :key="i" class="form-control mt-3" v-model="edit_val.options[i - 1]" :placeholder="`Option ${i}`" :required="i <= 2" />
            <label>Correct Option (1-4):</label>
            <input  type="number" class="form-control" v-model.number="edit_val.copt" placeholder="Enter option number (1-4)" min="1" max="4" required />
            <button class="btn btn-warning mt-3 mb-3" type="submit">Update</button>
        </form>
      </div>
    </div>

    <!-- Delete Questions -->
    <div class="card mb-4 shadow-lg rounded-4 d-flex" style="margin:auto; max-width: 80vw;">
      <h3 class="mt-4 mb-3 text-center">Delete Questions</h3>
      <form @submit.prevent="fetch_del()">
        <quiz_list :quizzes="quizzes" v-model:qid="del_qid" />
        <button type="submit" class="mt-3 mb-3 btn submit-btn">Fetch Questions</button>
      </form>
      <div v-if="del_quests.length">
        <form @submit.prevent="del_quest" id="load_edit" style="display: block;">
            <quest_list :questions="del_quests" v-model:quid="del_quid" />
            <button class="btn btn-danger mt-3 mb-3" type="submit">Delete</button>
        </form>
      </div>
    </div>

    
  </div>
</template>

<script setup>
import { onMounted, ref,watch } from 'vue'
import AdminNavbar from '@/components/admin-nav.vue'
import Response from '@/components/response.vue'
import quiz_list from '@/components/list/quiz.vue'
import quest_list from '@/components/list/question.vue'

const messages = ref([])
const add_quiz = ref('')
const quest_count = ref('')
const showAddForm = ref(false)
const edit_quests = ref([])
const del_quests = ref([])

const new_quests = ref([])
const questions = ref({})

const quizzes = ref([])

const edit_qid = ref('')
const edit_quid = ref('')
const edit_val = ref({ 
    qstatement: '', 
    options: ['', '', '', ''], 
    copt: null
})

const del_qid = ref('')
const del_quid = ref('')

onMounted(load_quest)

async function load_quest() {
    load_quiz()
    const res = await fetch('http://localhost:5000/api/questions  ', {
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
    questions.value = data.questions || {}
}

async function load_quiz() {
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

async function add_form(){
  new_quests.value = Array.from({ length: quest_count.value }, () => ({
    qstatement: '',
    options: ['', '', '', ''],
    copt: 1
  }))
  showAddForm.value = true;
}

async function submit_quests() {
  try {
    const res = await fetch(`http://localhost:5000/api/questions`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        Authorization: `Bearer ${localStorage.getItem('token')}`
      },
      body: JSON.stringify({
        quiz_id: add_quiz.value,
        questions: new_quests.value
      })
    })
    const data = await res.json()
    if (!res.ok) {
      messages.value = [{ type: 'error', text: data.error || 'Error adding questions' }]
      return
    }
    messages.value = [{ type: 'success', text: data.message || 'Questions added successfully' }]
    showAddForm.value = false
  } catch (err) {
    messages.value = [{ type: 'error', text: 'Unexpected error while submitting questions.' }]
  }
  add_quiz.value = ''
  quest_count.value = ''
  load_quest()
}

async function fetch_edit() {
  const quiz = quizzes.value.find(q => q.id == edit_qid.value);
  if (!quiz) {
    messages.value = [{ type: 'error', text: 'Selected quiz not found.' }];
    return;
  }
  const quizName = quiz.name;
  const data = questions.value[quizName];
  edit_quests.value = data;
}

async function fetch_del() {
  const quiz = quizzes.value.find(q => q.id == del_qid.value);
  if (!quiz) {
    messages.value = [{ type: 'error', text: 'Selected quiz not found.' }];
    return;
  }
  const quizName = quiz.name;
  const data = questions.value[quizName];
  del_quests.value = data;
}

async function load_edit() {
  const selected = edit_quests.value.find(q => q.id == edit_quid.value)
  if (!selected) return
  
  edit_val.value.qstatement = selected.qstatement
  edit_val.value.options = selected.options || ['', '', '', '']
  edit_val.value.copt = selected.copt || null

  const sel = document.getElementById('load_edit')
  if (sel) sel.style.display = 'none'
  const form = document.getElementById('edit_form')
  if (form) form.style.display = 'block'
}

async function edit_quest() {
    const res = await fetch('http://localhost:5000/api/questions', {
        method: 'PUT',
        headers: {
            'Content-Type': 'application/json',
            Authorization: `Bearer ${localStorage.getItem('token')}`
        },
        body: JSON.stringify({
        quest_id: edit_quid.value,
        ...edit_val.value
        })
    })

    const data = await res.json()

    if (!res.ok) {
        messages.value = [{ type: 'error', text: data.error || data.msg || 'Failed to Edit question' }];
        return;
    }

    messages.value = [{ type: 'success', text: data.message || 'Question Edited' }]
    load_quest();
    edit_quid.value = ''
    edit_qid.value = ''
    edit_quests.value = []
    const sel = document.getElementById('load_edit')
    if (sel) sel.style.display = 'block'
    const form = document.getElementById('edit_form')
    if (form) form.style.display = 'none'
}

async function del_quest() {
    if (!confirm('Are you sure you want to delete this question?')) return

    const res = await fetch('http://localhost:5000/api/questions', {
        method: 'DELETE',
        headers: {
            'Content-Type': 'application/json',
            Authorization: `Bearer ${localStorage.getItem('token')}`
        },
        body: JSON.stringify({ quest_id: del_quid.value })
    })
    const data = await res.json()

    if (!res.ok) {
        messages.value = [{ type: 'error', text: data.error || 'Failed to Delete question' }];
        return;
    }

    messages.value = [{ type: 'success', text: data.message || 'Question Deleted' }];
    del_qid.value = '';
    del_quid.value = '';
    del_quests.value = []
    load_quest()
}

</script>

<style scoped>
.main_cont {
  padding-top: 80px;
}
.popup-overlay {
  position: fixed;
  top: 0; left: 0; right: 0; bottom: 0;
  background: rgba(0, 0, 0, 0.5);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 9999;
}
.popup-form {
  background: white;
  padding: 2rem;
  border-radius: 10px;
  width: 80vw;
  max-height: 80vh;
  overflow-y: auto;
  box-shadow: 0 0 10px rgba(0,0,0,0.2);
}
</style>
