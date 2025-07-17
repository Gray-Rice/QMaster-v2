<template>
    <select class="form-select mt-3" v-model="sid" required>
      <option value="" disabled>Select a subject</option>
      <option v-for="subject in subjects" :key="subject.id" :value="subject.id" >
        {{ subject.code }} - {{ subject.name }}
      </option>
    </select>
</template>
  
<script setup>
defineProps({
subjects: Array,
sid: String
})
defineEmits(['update:sid'])
</script>
  