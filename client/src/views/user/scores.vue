<template>
  <div class="main_cont">
    <!-- If there are attempts -->
    <div v-if="Object.keys(alist).length > 0">
      <div
        v-for="(attempts, quizName) in alist"
        :key="quizName"
        class="card mb-3 rounded-3"
        style="max-width: 80vw; margin: auto;"
      >
        <div class="card-body">
          <h4 class="mt-3">{{ quizName }} :</h4>

          <details v-for="(attempt, index) in attempts" :key="index">
            <summary>Attempt {{ index + 1 }}</summary>
            <table
              class="mt-3 table table-bordered border-dark"
              style="max-width: fit-content; margin: auto;"
            >
              <tbody>
                <tr>
                  <td><strong>Score:</strong></td>
                  <td>{{ attempt[2] }}</td>
                </tr>
                <tr>
                  <td><strong>Score (%):</strong></td>
                  <td>{{ ((attempt[2] / attempt[3][0]) * 100).toFixed(2) }}</td>
                </tr>
                <tr>
                  <td><strong>Total Questions:</strong></td>
                  <td>{{ attempt[3][0] }}</td>
                </tr>
                <tr>
                  <td><strong>Attempted:</strong></td>
                  <td>{{ attempt[3][0] - attempt[3][1] }}</td>
                </tr>
              </tbody>
            </table>
            <div class="text-center mt-3 mb-2">
              <router-link :to="`/user/report/${attempt[0]}`" class="btn submit-btn">
                View Report
              </router-link>
            </div>
          </details>
        </div>
      </div>
    </div>

    <!-- If no attempts -->
    <div v-else>
      <p class="text-center">No attempts to display</p>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'

// Store fetched attempts
const alist = ref({})

// Read user ID from localStorage (you can also use Vuex or props if preferred)
const username = localStorage.getItem('username')

// Fetch attempts on mount
onMounted(async () => {
  try {
    const res = await fetch(`http://localhost:5000/api/scores/${username}`)
    if (res.ok) {
      alist.value = await res.json()
    } else {
      console.error('Failed to fetch attempts')
    }
  } catch (err) {
    console.error('Network error while fetching attempts:', err)
  }
})
</script>
