<template>
  <div class="p-3">
    <div v-if="questions.length === 0" class="text-center text-muted">
      No questions available.
    </div>

    <details v-for="(q, index) in questions" :key="q.id" class="card mt-2 mb-2">
      <summary><strong>Question {{ index + 1 }}</strong>: {{ q.qstatement }}</summary>
      <div class="p-3">
        <div v-for="(opt, i) in q.options" :key="i">
          <p><strong>Option {{ i + 1 }}:</strong> {{ opt }}</p>
        </div>
        <p><strong>Correct Option:</strong> {{ q.copt }}</p>

        <div v-if="editable" class="mt-3">
          <button class="btn btn-warning btn-sm me-2" @click="$emit('edit', q)">Edit</button>
        </div>

        <div v-if="deletable" class="mt-2">
          <button class="btn btn-danger btn-sm" @click="$emit('delete', q.id)">Delete</button>
        </div>
      </div>
    </details>
  </div>
</template>

<script setup>
const props = defineProps({
  questions: {
    type: Array,
    required: true
  },
  editable: {
    type: Boolean,
    default: false
  },
  deletable: {
    type: Boolean,
    default: false
  }
})

defineEmits(['edit', 'delete'])
</script>

<style scoped>
details {
  background-color: #f8f9fa;
  border-radius: 0.5rem;
  padding: 1rem;
}
summary {
  cursor: pointer;
  font-size: 1.1rem;
}
</style>