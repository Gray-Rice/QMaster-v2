<template>
  <nav class="navbar navbar-dark fixed-top" style="background-color: #3b4f61;">
    <div class="container-fluid d-flex flex-wrap gap-3 justify-content-start">

      <!-- Static nav blocks with unique IDs -->
      <RouterLink id="nav-dashboard" to="/admin" class="nav-block">Dashboard</RouterLink>
      <RouterLink id="nav-user" to="/admin/user" class="nav-block">User</RouterLink>
      <RouterLink id="nav-subject" to="/admin/subject" class="nav-block">Subject</RouterLink>
      <RouterLink id="nav-chapter" to="/admin/chapter" class="nav-block">Chapter</RouterLink>
      <RouterLink id="nav-quiz" to="/admin/quiz" class="nav-block">Quiz</RouterLink>
      <RouterLink id="nav-questions" to="/admin/questions" class="nav-block">Questions</RouterLink>
      <RouterLink id="nav-search" to="/search" class="nav-block">Search</RouterLink>

      <!-- User dropdown -->
      <div class="ms-auto">
        <div class="dropdown">
          <a
            class="nav-block dropdown-toggle"
            href="#"
            data-bs-toggle="dropdown"
            role="button"
          >
            {{ username }}
          </a>
          <ul class="dropdown-menu dropdown-menu-end">
            <li>
              <RouterLink class="dropdown-item text-danger" to="/logout">Logout</RouterLink>
            </li>
          </ul>
        </div>
      </div>

    </div>
  </nav>
</template>

<script setup>
import { onMounted, watch } from 'vue'
import { useRoute } from 'vue-router'

const route = useRoute()
const username = localStorage.getItem('username') || 'User'

</script>

<style scoped>
.nav-block {
  padding: 10px 15px;
  color: white;
  background-color: #4c6377;
  border-radius: 8px;
  text-decoration: none;
  display: inline-block;
  font-weight: 500;
  transition: background-color 0.3s ease;
}

.nav-block:hover {
  background-color: #5f7790;
}

.active-block {
  background-color: #1f2e3c;
  font-weight: bold;
  box-shadow: 0 0 6px #222;
}
</style>
