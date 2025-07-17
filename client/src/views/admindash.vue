<template>
  <div><AdminNavbar /></div>
  <div class="container mt-5 main_cont">
    <h1>Welcome, Admin</h1>
    <p>This is the admin dashboard.</p>
    <RouterLink to="/logout" class="btn btn-danger">Logout</RouterLink>
  </div>
</template>

<script setup>
import AdminNavbar from '../components/admin-nav.vue'
</script>