<template>
  <UserNavbar />
  <div class="main_cont">
    <div v-if="Object.keys(alist).length > 0">
      <div v-for="(attempts, quizName) in alist" :key="quizName" class="card mb-3 rounded-3" style="max-width: 80vw; margin: auto;" >
        <div class="card-body">
          <h4 class="mt-3 d-flex justify-content-between align-items-center">
            {{ quizName }} :
            <button class="btn btn-outline-primary btn-sm" @click="export_quiz(quizName)">
              Export CSV
            </button>
          </h4>
          <details v-for="(attempt, index) in attempts" :key="attempt.id">
            <summary>Attempt {{ index + 1 }} — {{ new Date(attempt.time) }}</summary>
            <table class="mt-3 table table-bordered border-dark" style="max-width: fit-content; margin: auto;" >
              <tbody>
                <tr>
                  <td><strong>Score:</strong></td>
                  <td>{{ attempt.marks }}</td>
                </tr>
                <tr>
                  <td><strong>Score (%):</strong></td>
                  <td>{{ ((attempt.marks / attempt.ratio[0]) * 100).toFixed(2) }}</td>
                </tr>
                <tr>
                  <td><strong>Total Questions:</strong></td>
                  <td>{{ attempt.ratio[0] }}</td>
                </tr>
                <tr>
                  <td><strong>Attempted:</strong></td>
                  <td>{{ attempt.ratio[0] - attempt.ratio[1] }}</td>
                </tr>
              </tbody>
            </table>
            <div class="text-center mt-3 mb-2">
              <router-link :to="`/user/report/${attempt.id}`" class="btn submit-btn"> View Report</router-link>
            </div>
          </details>
        </div>
      </div>
    </div>
    <div v-else>
      <p class="text-center">No attempts to display</p>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'

// Main state
const alist = ref({})
const username = localStorage.getItem("username")

// Fetch on mount
async function load_scores() {
  const user_id = localStorage.getItem('user_id')
  try {
    const res = await fetch(`http://localhost:5000/api/attempts`,{
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
            Authorization: `Bearer ${localStorage.getItem('token')}`
        },
        body: JSON.stringify({
            username: username,
      }),
    })
    if (res.ok) {
      const data = await res.json()
      alist.value = data.alist || {}  // Assuming the JSON has a top-level "alist"
    } else {
      console.error('Failed to fetch attempts')
    }
  } catch (err) {
    console.error('Network error while fetching attempts:', err)
  }
}

async function export_quiz(quizName) {
  try {
    const res = await fetch('http://localhost:5000/api/export/quiz', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${localStorage.getItem('token')}`
      },
      body: JSON.stringify({ 
        quiz_name: quizName,
        username : localStorage.getItem("username")
       })
    })

    if (!res.ok) {
      console.error('Failed to export report')
      return
    }

    // Get blob from response
    const blob = await res.blob()
    const url = window.URL.createObjectURL(blob)

    // Create temporary <a> to download file
    const a = document.createElement('a')
    a.href = url
    a.download = `${quizName}_report.csv`
    a.click()
    window.URL.revokeObjectURL(url)
  } catch (err) {
    console.error('Error exporting report:', err)
  }
}

onMounted(load_scores)

</script>
