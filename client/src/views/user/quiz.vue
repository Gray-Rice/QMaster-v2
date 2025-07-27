<template>
  <div>
    <Response :msgs="messages" @clear="messages = []" />
    <div class="main_cont">
      <div class="text-center">
        <h2 class="mt-3 mb-3">Quiz</h2>
      </div>

      <div class="card" style="position: fixed; max-width: fit-content; min-width: 5vw; top: 10vh; right: 1vw">
        <div class="card-body">
          <p style="font-size: 24px; margin: auto;">{{ minutes }}:{{ paddedSeconds }}</p>
        </div>
      </div>

      <form @submit.prevent="submit_quiz" style="margin: auto; max-width: 50vw;">
        <div div v-for="(q, index) in qlist" :key="q.id">
          <fieldset class="form-control mb-3 border-dark" style="margin:auto ;max-height: 60vh;">
            <legend>{{ index + 1 }}. {{ q.qstatement }}</legend><br />
            <label class="mt-1">Options:</label><br />
            <div class="mb-2" style="padding-left: 1%;">
              <div v-for="option in q.options.filter(o => o && o !== '')" :key="option">
                <input type="radio" :name="q[0]" :value="option" v-model="answers[q.id]" /> {{ option }}
              </div>
            </div>
          </fieldset>
        </div>
        <button class="mt-3 mb-3 btn submit-btn border-dark" type="submit">Submit Questions</button>
      </form>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted  } from 'vue'
import { useRoute,useRouter } from 'vue-router'

const route = useRoute()
const router = useRouter()
const messages = ref([])

const username = localStorage.getItem('username') || 'User'

const quiz_id = route.params.quiz_id

// Sample API call to fetch quiz data
const qlist = ref([])
const duration = ref(0)
const answers = ref({})

const time_left = ref(0)
let interval = null

const minutes = computed(() => Math.floor(time_left.value / 60))
const paddedSeconds = computed(() => String(time_left.value % 60).padStart(2, '0'))

async function fetch_quiz() {
    const res = await fetch(`http://localhost:5000/api/quiz/${quiz_id}`, {
        method: 'GET',
        headers: {
            'Content-Type': 'application/json',
            Authorization: `Bearer ${localStorage.getItem('token')}`
        },
    });
    const data = await res.json()
    qlist.value = data.questions || []
    duration.value = data.dur
    time_left.value = +localStorage.getItem('time_left') || duration.value
    for(const q of qlist.value){
        answers.value[q.id] = ''
    }
}

const start_timer = () => {
  interval = setInterval(() => {
    if (time_left.value > 0) {
      time_left.value--
      localStorage.setItem('time_left', time_left.value)
    } else {
      localStorage.removeItem('time_left')
      clearInterval(interval)
      submit_quiz() // auto-submit on timeout
    }
  }, 1000)
}

const submit_quiz = async () => {
  clearInterval(interval)
  localStorage.removeItem('time_left')

  try {
    const res = await fetch(`http://localhost:5000/api/score/save/${quiz_id}`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        answers: answers.value,
        username: username
      }),
    })

    const data = await res.json()
    if (res.ok) {
      messages.value = { message: 'Quiz submitted successfully!', type: 'success' }
      router.push('/user/')
    } else {
      messages.value = { message: data.error || 'Submission failed.', type: 'danger' }
    }
  } catch (err) {
    messages.value = { message: 'Network error while submitting quiz.', type: 'danger' }
  }
}

onMounted(
    () => {
        fetch_quiz()
        start_timer()
    }
)
</script>
