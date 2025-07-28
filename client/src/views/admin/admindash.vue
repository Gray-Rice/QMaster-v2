<template>
  <div><AdminNavbar /></div>
  <div class="container mt-5 main_cont">
    <h1>Welcome, Admin</h1>
    <p>This is the admin dashboard.</p>
    <div class="mb-3"><button class="btn btn-primary btn-sm" @click="remind()">Trigger Reminder</button></div>
    <RouterLink to="/logout" class="btn btn-danger">Logout</RouterLink>
  </div>
</template>

<script setup>
import AdminNavbar from '@/components/admin-nav.vue'

async function remind(params) {
  try {
    const res = await fetch(`http://localhost:5000/reminder/daily`,{
        method: 'GET',
        headers: {
            'Content-Type': 'application/json',
            Authorization: `Bearer ${localStorage.getItem('token')}`
        },
    })
    if (!res.ok) {
      console.error('Failed to fetch attempts')
    }
  } catch (err) {
    console.error('Network error ', err)
  }
}

</script>