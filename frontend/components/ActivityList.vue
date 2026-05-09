
<template>
  <div>
    <h1>체육 활동 목록</h1>
    <ul>
      <li v-for="activity in activities" :key="activity.id">
        {{ activity.name }} - {{ activity.description }}
      </li>
    </ul>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'

const activities = ref([])

onMounted(async () => {
  const res = await axios.get('http://localhost:8000/activities')
  activities.value = res.data
})
</script>

<style scoped>
ul {
  list-style: none;
  padding: 0;
}
li {
  margin: 8px 0;
}
</style>
