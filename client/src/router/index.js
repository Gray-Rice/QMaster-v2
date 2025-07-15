import { createRouter, createWebHistory } from 'vue-router'
import home from '../views/home.vue'
import login from '../views/login.vue'
import register from '../views/register.vue'
import admindash from '../views/admindash.vue'
import userdash from '../views/userdash.vue'

const routes = [
  { path: '/', component: home },
  { path: '/login', component: login },
  { path: '/register', component: register },
  { path: '/admin/dashboard', component: admindash, meta: { requiresAuth: true, role: 'admin' } },
  { path: '/user/dashboard', component: userdash, meta: { requiresAuth: true, role: 'user' } },
  { path: '/logout', component: logout}
]

const router = createRouter({
  history: createWebHistory(),
  routes
})


// Route guard
router.beforeEach((to, from, next) => {
  const requiresAuth = to.meta.requiresAuth
  const expectedRole = to.meta.role

  const username = localStorage.getItem('username')
  const role = localStorage.getItem('role')
  

  if (requiresAuth) {
    if (!username || !role) {
      return next('/login')
    }

    if (expectedRole && role !== expectedRole) {
      return next('/') // add unauthorised page
    }
  }

  next()
})

export default router
