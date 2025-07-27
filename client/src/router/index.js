import { createRouter, createWebHistory } from 'vue-router'


const routes = [
  { path: '/', component: () => import('../views/home.vue') },
  { path: '/login', component: () => import('../views/login.vue') },
  { path: '/register', component: () => import('../views/register.vue') },
  { path: '/logout', component: () => import('../views/logout.vue')},
  // Admin
  { path: '/admin/', meta: { protect: true, auth_level: 'admin' }, component: () => import('../views/admin/admindash.vue') },
  { path: '/admin/subject', meta: { protect: true, auth_level: 'admin' }, component: () => import('../views/admin/subjects.vue') },
  { path: '/admin/chapter', meta: { protect: true, auth_level: 'admin' }, component: () => import('../views/admin/chapters.vue') },
  { path: '/admin/quiz', meta: { protect: true, auth_level: 'admin' }, component: () => import('../views/admin/quiz.vue') },,
  { path: '/admin/questions', meta: { protect: true, auth_level: 'admin' }, component: () => import('../views/admin/question.vue') },
  { path: '/admin/user', meta: { protect: true, auth_level: 'admin' }, component: () => import('../views/admin/users.vue') },
  // User
  { path: '/user/', meta: { protect: true, auth_level: 'user' }, component: () => import('../views/user/userdash.vue') },
  { path: '/user/quiz/:quiz_id', meta: { protect: true, auth_level: 'user' }, component: () => import('../views/user/quiz.vue') },
  { path: '/user/scores', meta: { protect: true, auth_level: 'user' }, component: () => import('../views/user/scores.vue') },
  { path: '/user/report/:report_id', meta: { protect: true, auth_level: 'user' }, component: () => import('../views/user/report.vue') },
  { path: '/search', meta: { protect: true }, component: () => import('../views/search.vue') },
  
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

function token_valid() {
  const exp = localStorage.getItem('validity');
  if (!exp) return false;
  const current = Math.floor(Date.now() / 1500);
  return current <= parseInt(exp);
}

// Protoection
router.beforeEach((to, from, next) => {
  const np = ['/','/login', '/register']

  if (np.includes(to.path)){
    return next()
  }

  if (!token_valid()) {
    return next('/login')
  }

  const protect = to.meta.protect
  const req_level = to.meta.role

  const username = localStorage.getItem('username')
  const auth_level = localStorage.getItem('role')

  if (protect) {
    if (!username || !auth_level) {
      return next('/login')
    }

    if (req_level && auth_level !== req_level) {
      return next('/') // add unauthorised page later
    }
  }
  next()
})

export default router
