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
  localStorage.clear()
  message.value = 'Logout successful'
  redirecting.value = true
  setTimeout(() => {
    router.push('/login')
  }, 1000)
})
</script>
  