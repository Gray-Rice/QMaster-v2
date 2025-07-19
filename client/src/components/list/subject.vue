<!-- subject list -->
<template>
    <select class="form-select mt-3" v-model="select_sid" required>
      <option value="" disabled>Select a subject</option>
      <option v-for="subject in subjects" :key="subject.id" :value="subject.id" >
        {{ subject.code }} - {{ subject.name }}
      </option>
    </select>
</template>
  
<script setup>
import { ref, watch } from 'vue'

const props = defineProps({
  subjects: Array,
  sid: String
})

const emit = defineEmits(['update:sid'])

const select_sid = ref(props.sid)

// Emit changes when select_sid updates
watch(select_sid, (newVal) => {
  emit('update:sid', String(newVal))
})

// Keep select_sid in sync if prop changes externally
watch(() => props.sid, (val) => {
  if (val !== select_sid.value) {
    select_sid.value = val
  }
})
</script>
  