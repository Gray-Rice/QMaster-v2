<template>
    <div v-if="messages.length" class="response mb-3">
      <div
        v-for="(message, index) in messages"
        :key="index"
        class="card mt-2 mb-2 shadow-lg rounded-3 text-center"
        style="margin:auto; max-width: 60vw; min-width: fit-content;"
      >
        <p class="mt-3 mb-3">{{ message }}</p>
      </div>
    </div>
  </template>
  
  <script setup>
  defineProps({
    messages: {
      type: Array,
      required: true,
      default: () => []
    }
  })
  </script>
  