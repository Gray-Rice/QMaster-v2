<template>
    <AdminNavbar />
    <div class="main_cont">
        <Response :messages="messages" @clear="messages = []" />
            <!-- User details -->
            <div class="card mb-4 shadow-lg rounded-4 d-flex" style="margin:auto; max-width: 80vw;">
                <h3 class="mt-4 text-center">Users</h3>
                    <div class="p-3">
                      <div v-if="users.length === 0" class="text-muted text-center">No Users found.</div>
                        <details v-for="user in users" :key="user.id" class="card mt-2 mb-2">
                            <summary> {{ user.username }} ({{ user.fullname}})</summary>
                            <div style="padding-left: 2%;">
                            <p><strong>Name:</strong> {{ user.fullname }}</p>
                            <p><strong>DOB:</strong> {{ user.dob }}</p>
                            <p><strong>Qualification:</strong> {{ user.qualification }}</p>
                            <button class="btn btn-outline-primary btn-sm mb-3" @click="export_quiz(user.username)"> Export CSV </button>
                            </div>
                        </details>
                    </div>
            </div>
    </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'

const users = ref([])
const messages = ref([])

async function load_users() {
    const res = await fetch('http://localhost:5000/api/users', {
      method: 'GET',
      headers: {
        'Content-Type': 'application/json',
        Authorization: `Bearer ${localStorage.getItem('token')}`
      },
    })
    
    const data = await res.json()
    
    if (!res.ok) {
      messages.value = [{ type: 'error', text: data.error || data.msg || 'Failed to fetch users' }]
      return
    }
    users.value = data.users
}

async function export_quiz(username) {
  try {
    const res = await fetch('http://localhost:5000/api/export/quiz', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${localStorage.getItem('token')}`
      },
      body: JSON.stringify({ 
        username : username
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
    a.download = `user_report.csv`
    a.click()
    window.URL.revokeObjectURL(url)
  } catch (err) {
    console.error('Error exporting report:', err)
  }
}

onMounted(() => {
  load_users()
})

</script>