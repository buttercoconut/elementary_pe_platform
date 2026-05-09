<script setup>
import { ref } from 'vue';
import axios from 'axios';

const activities = ref([]);

async function fetchActivities() {
  try {
    const response = await axios.get('http://localhost:8000/activities');
    activities.value = response.data;
  } catch (err) {
    console.error(err);
  }
}

fetchActivities();
</script>

<style scoped>
.activity-list {
  margin: 1rem;
}
</style>
