import { createRouter, createWebHistory } from 'vue-router'


const routes = [
  { path: '/', component: () => import('../views/home.vue') },
  { path: '/login', component: () => import('../views/login.vue') },
  { path: '/register', component: () => import('../views/register.vue') },
  { path: '/admin/', meta: { requiresAuth: true, role: 'admin' }, component: () => import('../views/admin/admindash.vue') },
  { path: '/admin/subject', meta: { requiresAuth: true, role: 'admin' }, component: () => import('../views/admin/subjects.vue') },
  { path: '/user/', meta: { requiresAuth: true, role: 'user' }, component: () => import('../views/user/userdash.vue') },
  { path: '/search', meta: { requiresAuth: true }, component: () => import('../views/search.vue') },
  { path: '/logout', component: () => import('../views/logout.vue')}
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
