<template>
<div class="container text-center mt-5">
    <h1>{{ message }}</h1>
    <p v-if="redirecting">Redirecting to login...</p>
</div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'

const message = ref('Logging out...')
const redirecting = ref(false)
const router = useRouter()


// Step 1: Clear auth data
localStorage.removeItem('token')
localStorage.removeItem('username')
localStorage.removeItem('role')

// Step 2: Update message
message.value = 'Logout successful'
redirecting.value = true

// Step 3: Redirect to login
setTimeout(() => {
    router.push('/login')
}, 1500)

</script>  