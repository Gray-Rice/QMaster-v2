import { createRouter, createWebHistory } from 'vue-router'
import home from '../views/home.vue'
import login from '../views/login.vue'
import register from '../views/register.vue'

const routes = [
  { path: '/', component: home },
  { path: '/login', component: login },
  { path: '/register', component: register }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router
