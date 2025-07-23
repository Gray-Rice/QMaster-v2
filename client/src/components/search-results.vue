<template>
  <div class="mt-4">
    <div v-if="type === 'user'" class="card mx-auto p-4" style="max-width: 80vw;">
      <h3>Found User</h3>
      <p><strong>Username:</strong> {{ data[1] }}</p>
      <p><strong>ID:</strong> {{ data[0] }}</p>
      <p><strong>Full Name:</strong> {{ data[2] }}</p>
      <p><strong>Qualification:</strong> {{ data[3] }}</p>
      <p><strong>Date of Birth:</strong> {{ data[4] }}</p>
    </div>

    <div v-else-if="type === 'chapter'" class="card mx-auto p-4" style="max-width: 80vw;">
      <h3>Found Chapter</h3>
      <p><strong>Subject:</strong> {{ data[1] }}</p>
      <p><strong>Chapter:</strong> {{ data[3] }}</p>
      <p><strong>Code:</strong> {{ data[2] }}</p>
      <p><strong>Description:</strong> {{ data[4] }}</p>
    </div>

    <div v-else-if="type === 'question'" class="card mx-auto p-4" style="max-width: 80vw;">
      <h3>Found Question</h3>
      <p><strong>Quiz:</strong> {{ data[5] }}</p>
      <p><strong>Chapter:</strong> {{ data[6] }}</p>
      <p><strong>Subject:</strong> {{ data[7] }}</p>
      <p><strong>Question:</strong> {{ data[2] }}</p>
      <div>
        <p><strong>Options:</strong></p>
        <p v-for="(opt, i) in data[3].filter(o => o && o !== '')" :key="i">
          <strong>{{ i + 1 }}.</strong> {{ opt }}
        </p>
        <p v-if="isAdmin"><strong>Answer:</strong> {{ data[4] }}</p>
      </div>
    </div>

    <div v-else-if="type === 'quiz'" class="card mx-auto p-4" style="max-width: 80vw;">
      <h3>Found Quiz</h3>
      <p><strong>Quiz:</strong> {{ data[2] }}</p>
      <p><strong>Chapter:</strong> {{ data[7] }}</p>
      <p><strong>Subject:</strong> {{ data[8] }}</p>
      <p><strong>Description:</strong> {{ data[6] }}</p>
      <p><strong>Start:</strong> {{ data[3] }}</p>
      <p><strong>End:</strong> {{ data[4] }}</p>
      <p><strong>Duration:</strong> {{ data[5] }} Minutes</p>
    </div>

    <div v-else-if="type === 'subject'" class="card mx-auto p-4" style="max-width: 80vw;">
      <h3>Found Subject</h3>
      <p><strong>Subject:</strong> {{ data[2] }}</p>
      <p><strong>Code:</strong> {{ data[1] }}</p>
      <p><strong>Description:</strong> {{ data[3] }}</p>
    </div>
  </div>
</template>

<script setup>
defineProps({
  data: Array,
  type: String,
  isAdmin: Boolean
})
</script>
