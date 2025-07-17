<template>
    <nav class="navbar navbar-dark fixed-top" style="background-color: #3b4f61;">
        <div class="container-fluid d-flex flex-wrap gap-3 justify-content-start">

        <RouterLink to="/user" class="nav-block" >Dashboard</RouterLink>
        <RouterLink to="/search" class="nav-block" >Search</RouterLink>
        <RouterLink to="/user/scores/" class="nav-block">Scores</RouterLink>

        <div class="ms-auto">
        <div class="dropdown">
          <a class="nav-block dropdown-toggle" href="#" data-bs-toggle="dropdown" role="button" >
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
import { useRoute } from 'vue-router'

const route = useRoute()
const username = localStorage.getItem('username') || 'User'

</script>