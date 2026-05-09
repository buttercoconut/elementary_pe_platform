<template>
  <div>
    <h2>체육 활동 목록</h2>
    <ul>
      <li v-for="activity in activities" :key="activity.id">
        <strong>{{ activity.name }}</strong> - {{ activity.description }}
      </li>
    </ul>
  </div>
</template>

<script setup>
import { ref, onMounted } from "vue";
import axios from "axios";

const activities = ref([]);

const fetchActivities = async () => {
  try {
    const { data } = await axios.get("http://localhost:8000/activities/");
    activities.value = data;
  } catch (e) {
    console.error("Error fetching activities", e);
  }
};

onMounted(fetchActivities);
</script>

<style scoped>
ul {
  list-style: none;
  padding: 0;
}
li {
  margin-bottom: 0.5rem;
}
</style>
