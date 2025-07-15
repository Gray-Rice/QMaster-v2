<template>
  <div class="d-flex align-items-center" style="height: 100vh;">
    <div class="card shadow-lg rounded-4 text-center mx-auto" style="min-width: 50vh; background-color: #c2cfda; opacity: 0.6;">
      <div class="p-4">
        <h3 class="fw-bold">Enter Details</h3>
        <p v-if="message" class="text-success">{{ message }}</p>

        <form @submit.prevent="handleRegister" class="mb-2">
          <input class="form-control mt-3" v-model="form.fullname" type="text" placeholder="Full Name" required />
          <input class="form-control mt-3" v-model="form.qualification" type="text" placeholder="Qualification" required />
          <input class="form-control mt-3" v-model="form.dob" type="date" required />
          <input class="form-control mt-3" v-model="form.username" type="email" placeholder="Username" required />
          <input class="form-control mt-3" v-model="form.password" type="password" placeholder="Password" required />
          <button class="mt-3 btn btn-primary" type="submit">Register</button>
        </form>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()
const message = ref('')
const form = ref({
  fullname: '',
  qualification: '',
  dob: '',
  username: '',
  password: ''
})

const handleRegister = async () => {
  try {
    const res = await fetch('http://localhost:5000/register', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(form.value)
    })
    const data = await res.json()
    if (!res.ok) throw new Error(data.error || 'Registration failed')
    message.value = 'Registered successfully! Redirecting to Login'
    setTimeout(() => {
      router.push('/login')
    }, 1000)
  } catch (err) {
    message.value = err.message
    console.log(err)
  }
}
</script>
