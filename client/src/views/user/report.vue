<template>
    <UserNavbar />
    <Response :messages="messages" @clear="messages = []" />
    <div class="main_cont">
      <div v-if="attempt != null"><ScoreSummary :reportObject="attempt" /></div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import ScoreSummary from '@/components/quiz-sum.vue'

const route = useRoute()
const report_id = route.params.report_id

const attempt = ref(null)
const messages = ref([])

async function load_attempt() {
    try {
    const res = await fetch(`http://localhost:5000/api/report/${report_id}`, {
        method: 'GET',
        headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${localStorage.getItem('token')}`
        }
    })
    
    attempt.value = await res.json()

    if (!res.ok) {
        messages.value = [{ type: 'error', text: data.error || data.msg || 'Failed to fetch report.' }]
    }
    } 
    catch (err) {
    messages.value = [{ type: 'error', text: 'Network error while fetching report.' }] 
    }
}

onMounted(load_attempt)

</script>