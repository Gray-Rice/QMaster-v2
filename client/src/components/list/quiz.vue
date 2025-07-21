<!-- quiz List -->
<template>
  <select class="form-select mt-3" v-model="qid" required>
    <option value="" disabled>Select a quiz</option>
    <option v-for="quiz in quizzes" :key="quiz.id" :value="quiz.id">
      {{ quiz.name }} - Chapter:- {{ quiz.chapter }}
    </option>
  </select>
</template>

<script setup>
import { ref, watch } from 'vue'

const props = defineProps({
  quizzes: Array,
  qid: String
})

const emit = defineEmits(['update:qid'])

const qid = ref(props.qid)

watch(() => props.qid, (val) => qid.value = val)
watch(qid, (val) => emit('update:qid', String(val)))
</script>
