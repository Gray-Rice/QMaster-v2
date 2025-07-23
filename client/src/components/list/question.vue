<!-- Question List -->
<template>
  <select class="form-select mt-3" v-model="quid" required>
    <option value="" disabled>Select a Question</option>
    <option v-for="question in questions" :key="question.id" :value="question.id">
      {{ question.qstatement }}
    </option>
  </select>
</template>

<script setup>
import { ref, watch } from 'vue'

const props = defineProps({
  questions: Array,
  quid: String
})

const emit = defineEmits(['update:quid'])

const quid = ref(props.quid)

watch(() => props.quid, (val) => quid.value = val)
watch(quid, (val) => emit('update:quid', String(val)))
</script>
