import { createRouter, createWebHistory } from 'vue-router'


const routes = [
  { path: '/', component: () => import('../views/home.vue') },
  { path: '/login', component: () => import('../views/login.vue') },
  { path: '/register', component: () => import('../views/register.vue') },
  { path: '/admin/dashboard', meta: { requiresAuth: true, role: 'admin' }, component: () => import('../views/admindash.vue') },
  { path: '/user/dashboard', meta: { requiresAuth: true, role: 'user' }, component: () => import('../views/userdash.vue') },
  { path: '/logout', component: () => import('../views/logout.vue')},
  { path: '/search', component: () => import('../views/search.vue'),meta: { requiresAuth: true}},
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
