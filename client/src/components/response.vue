<template>
  <div class="response_float">
  <div v-if="messages.length > 0" class="mt-3">
    <div
      v-for="(msg, index) in messages"
      :key="index"
      class="alert"
      :class="{
        'alert-success': msg.type === 'success',
        'alert-danger': msg.type === 'error',
        'alert-warning': msg.type === 'warn',
        'alert-info': msg.type === 'info'
      }"
      role="alert"
    >
      {{ msg.text }}
    </div>
  </div>
  </div>
</template>

<script setup>
import { watch, ref, toRef } from 'vue'

const props = defineProps({
  messages: {
    type: Array,
    default: () => []
  }
})

const emit = defineEmits(['clear'])

watch(
  () => props.messages,
  (newMessages) => {
    if (newMessages.length > 0) {
      setTimeout(() => emit('clear'), 1000)
    }
  }
)
</script>

<style scoped>
.response_float {
  position: fixed;
  top: 15vh;
  left: 50%;
  transform: translateX(-50%);
  z-index: 9999;
  display: flex;
  flex-direction: column;
  gap: 10px;
  max-width: 80vw;
  width: max-content;
}
</style>