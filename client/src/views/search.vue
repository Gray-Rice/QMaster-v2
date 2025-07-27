<template>
  <div v-if="isAdmin">
    <AdminNavbar />
  </div>
  <div v-else>
    <UserNavbar />
  </div>
  <div class="main_cont">
    <h2 class="text-center">Search</h2>
    <form @submit.prevent="handleSearch" class="form-control mx-auto" style="max-width: 600px;">
      <label class="mt-2">Enter Keyword:</label>
      <input v-model="keyword" class="form-control mb-3" type="text" placeholder="username, subject ID, quiz..." required />

      <label>Category:</label>
      <select v-model="category" class="form-select">
        <option value="" disabled>Select Category</option>
        <option v-if="isAdmin" value="user">User</option>
        <option value="subject">Subject</option>
        <option value="chapter">Chapter</option>
        <option value="quiz">Quiz</option>
        <option value="question">Question</option>
      </select>

      <button class="mt-3 mb-2 btn btn-primary">Search</button>
    </form>

    <SearchResult v-if="result" :data="result" :type="type" :is-admin="isAdmin" />
    <div v-else-if="error" class="text-danger text-center mt-3">{{ error }}</div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import SearchResult from '@/components/search-results.vue'

const keyword = ref('')
const category = ref('')
const result = ref(null)
const type = ref('')
const error = ref('')
const isAdmin = localStorage.getItem('role') === 'admin'

const handleSearch = async () => {
  result.value = null
  error.value = ''

  const token = localStorage.getItem('token')

  const res = await fetch('http://localhost:5000/search', {
    method: 'POST',
    headers: {
      'Authorization': `Bearer ${token}`,
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({ keyword: keyword.value, category: category.value })
  })

  const data = await res.json()

  if (!res.ok) {
    error.value = data.error || 'Search failed'
    return
  }

  result.value = data.result
  type.value = data.type
}
</script>
