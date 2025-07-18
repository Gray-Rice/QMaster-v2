<template>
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
</template>

<script setup>
defineProps({
  messages: {
    type: Array,
    default: () => []
  }
});
</script>
