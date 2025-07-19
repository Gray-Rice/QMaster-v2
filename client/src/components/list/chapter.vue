<!-- Chapter List -->
<template>
  <select class="form-select mt-3" v-model="cid" required>
    <option value="" disabled>Select a chapter</option>
    <option v-for="chapter in chapters" :key="chapter.id" :value="chapter.id">
      {{ chapter.code }} - {{ chapter.name }}
    </option>
  </select>
</template>

<script setup>
import { ref, watch } from 'vue'

const props = defineProps({
  chapters: Array,
  cid: String
})

const emit = defineEmits(['update:cid'])

const cid = ref(props.cid)

watch(() => props.cid, (val) => cid.value = val)
watch(cid, (val) => emit('update:cid', String(val)))
</script>
