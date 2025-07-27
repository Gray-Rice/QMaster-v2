<template>
    <div class="text-center">
      <h2 class="mt-3 mb-3">{{ reportObject.quiz_name }}</h2>
      <p><strong>Submission Time:</strong> {{ new Date(reportObject.time) }}</p>
    </div>

    <table class="mt-3 table table-bordered" style="max-width: fit-content; margin: auto;">
      <tbody>
        <tr>
          <td><strong>Score:</strong></td>
          <td>{{ reportObject.score }}</td>
        </tr>
        <tr>
          <td><strong>Score (%):</strong></td>
          <td>{{ percentageScore }}</td>
        </tr>
        <tr>
          <td><strong>Total Questions:</strong></td>
          <td>{{ reportObject.ratio[0] }}</td>
        </tr>
        <tr>
          <td><strong>Attempted:</strong></td>
          <td>{{ reportObject.ratio[0] - reportObject.ratio[1] }}</td>
        </tr>
      </tbody>
    </table>

    <div class="mt-3 mb-3 container-fluid d-flex flex-wrap gap-3 justify-content-center text-center">
      <router-link to="/user/" class="nav-block">Home</router-link>
      <router-link to="/user/scores/" class="nav-block" >Back</router-link>
    </div>

    <div class="card rounded-4 shadow-lg" style="max-width: fit-content; min-width: 40vw; margin: auto;">
      <div class="card-body">
        <div class="text-center"><h3>Quiz Report</h3></div>
        <div
          v-for="(entry, key, index) in reportObject.report"
          :key="key"
        >
          <p><strong>{{ index + 1 }}) {{ entry.qstatement }}</strong></p>
          <div :style="{ color: entry.result ? 'green' : 'red' }">
            <p>
              Your Answer: {{ entry.select }}<br />
              Correct Answer: {{ entry.correct }}
            </p>
          </div>
        </div>
      </div>
    </div>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  reportObject: {
    type: Object,
    required: true
  }
})

const percentageScore = computed(() =>
  ((props.reportObject.score / props.reportObject.ratio[0]) * 100).toFixed(2)
)

</script>

<style scoped>
.btn {
  background-color: #5c67f2;
  color: white;
}
</style>
