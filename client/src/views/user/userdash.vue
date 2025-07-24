<template>
  <div>
    <UserNav />
    <div class="main_cont">
      <Response :msgs="messages" @clear="messages = []" />

      <!-- Welcome Message -->
      <p class="h4 mb-4">Welcome {{ username }}</p>

      <!-- Subjects Section -->
      <div class="card mb-4 justify-content-center shadow-lg rounded-4 d-flex mx-auto" style="max-width: 80vw;">
        <h3 class="mt-4 text-center">Subjects</h3>
        <div class="p-3">
          <div v-if="subjects.length === 0" class="text-muted text-center">No subjects found.</div>
          <details v-for="subject in subjects" :key="subject.id" class="card mt-2 mb-2" >
            <summary class="px-3 py-2">{{ subject.name }}</summary>
            <div class="px-4 py-2">
              <p class="mb-1"><strong>Code:</strong> {{ subject.code }}</p>
              <p class="mb-1"><strong>Description:</strong> {{ subject.description }}</p>
            </div>
          </details>
        </div>
      </div>

      <!-- Quizzes Section -->
      <div class="card mb-4 justify-content-center shadow-lg rounded-4 d-flex mx-auto" style="max-width: 80vw;">
        <h3 class="mt-4 text-center">Quizzes</h3>
        <div class="card-body p-3">
          <div v-if="quizzes.length === 0" class="text-muted text-center">No quizzes found.</div>
          <details
            v-for="quiz in quizzes"
            :key="quiz.id"
            class="card mt-2 mb-2"
          >
            <summary class="px-3 py-2">{{ quiz.name }}</summary>
            <div class="px-4 py-2">
              <p class="mb-1"><strong>Subject:</strong> {{ quiz.subject }}</p>
              <p class="mb-1"><strong>Chapter Name:</strong> {{ quiz.chapter }}</p>
              <p class="mb-1"><strong>Start:</strong> {{ new Date(quiz.start) }}</p>
              <p class="mb-1"><strong>End:</strong> {{ new Date(quiz.end) }}</p>
              <p class="mb-1"><strong>Duration:</strong> {{ quiz.dur }} minute(s)</p>
              <p class="mb-2"><strong>Description:</strong> {{ quiz.description }}</p>

              <!-- Quiz Availability Check using quiz.is_active -->
              <div v-if="quiz.is_active" class="mb-2">
                <a :href="`/user/quiz/${quiz.id}`" class="btn btn-primary">Goto Quiz</a>
              </div>
              <div v-else class="mb-2">
                 <p class="card-body mt-3 mb-3 card text-center bg-light" style="max-width: fit-content;">Quiz not available</p>
              </div>

              <a href="/user/scores/" class="btn btn-outline-secondary mt-1 mb-3">See Scores</a>
            </div>
          </details>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import UserNav from '@/components/user-nav.vue'; // Adjust path if necessary

const messages = ref([])

const username = localStorage.getItem('username') || 'User'
const quizzes = ref([])
const subjects = ref([])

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

onMounted(
  () => {
    load_quiz()
    load_sub()
  }
)

</script>

<style scoped>
/* Scoped styles if needed */
</style>