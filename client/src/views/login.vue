<template>
  <div class="d-flex align-items-center" style="height: 100vh;">
    <div class="card shadow-lg rounded-4 text-center mx-auto" style="min-width: 30vh; background-color: #c2cfda; opacity: 0.6;">
      <div class="p-4">
        <h1 class="fw-bold">Quiz Master</h1>
        <h4 class="fw-bold">Sign In</h4>

        <p v-if="message" :class="{'text-success': success, 'text-danger': !success}">
          {{ message }}
        </p>

        <form @submit.prevent="handleLogin">
          <input class="form-control mb-3" v-model="username" type="email" placeholder="Username" required />
          <input class="form-control" v-model="password" type="password" placeholder="Password" required />
          <button class="mt-3 btn btn-primary" type="submit">Login</button>
        </form>

        <div class="pt-3">
          Don't have an account? <RouterLink to="/register">Register Now</RouterLink>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()

const username = ref('')
const password = ref('')
const message = ref('')
const success = ref(false)

const handleLogin = async () => {
  message.value = ''
  success.value = false

  try {
    const response = await fetch('http://localhost:5000/login', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ username: username.value, password: password.value }),
    })

    const data = await response.json()

    if (!response.ok) {
      message.value = data.error || 'Unknown Error'
      return
    }

    //Save token and redirect
    message.value = data.message
    success.value = true

    localStorage.setItem('token', data.token)

    //Decode token to extract role
    const base64Payload = data.token.split('.')[1]
    const payload = JSON.parse(atob(base64Payload))
    localStorage.setItem('role', payload.role)
    localStorage.setItem('username', payload.username)

    setTimeout(() => {
      if (payload.role === 'admin') {
        router.push('/admin/dashboard')
      } else {
        router.push('/user/dashboard')
      }
    }, 1000)

  } catch (err) {
    message.value = 'Error connecting to server'
  }
}
</script>
