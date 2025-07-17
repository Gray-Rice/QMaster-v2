<template>
  <UserDash />
  <div class="container mt-5 main_cont">
    <h1>Welcome, User</h1>
    <p>This is the user dashboard.</p>
    <RouterLink to="/logout" class="btn btn-danger">Logout</RouterLink>
  </div>
</template>

<script setup>
import UserDash from "../components/user-nav.vue"
</script>