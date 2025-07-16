<template>
<div class="container text-center mt-5">
    <h1>{{ message }}</h1>
    <p v-if="redirecting">Redirecting to login...</p>
</div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'

const message = ref('Logging out...')
const redirecting = ref(false)
const router = useRouter()

onMounted(() => {
  // Step 1: Clear auth data
  localStorage.clear()

  // Step 2: Update message
  message.value = 'Logout successful'
  redirecting.value = true

  // Step 3: Redirect to login
  setTimeout(() => {
    router.push('/login')
  }, 1500)
})
</script>
  