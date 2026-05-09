<template>
  <div class="activity-list">
    <h2>Activities</h2>
    <button @click="showForm = true">Add Activity</button>
    <ul>
      <li v-for="act in activities" :key="act.id">
        <strong>{{ act.name }}</strong> – {{ act.duration_minutes }} min, {{ act.calories_burned }} kcal
        <button @click="edit(act)">Edit</button>
        <button @click="remove(act.id)">Delete</button>
      </li>
    </ul>
    <div v-if="showForm" class="form">
      <h3>{{ editMode ? 'Edit' : 'Add' }} Activity</h3>
      <input v-model="form.name" placeholder="Name" />
      <input v-model="form.description" placeholder="Description" />
      <input v-model.number="form.duration_minutes" placeholder="Duration (min)" type="number" />
      <input v-model.number="form.calories_burned" placeholder="Calories" type="number" />
      <button @click="save">Save</button>
      <button @click="cancel">Cancel</button>
    </div>
  </div>
</template>

<script>
import { mapState, mapActions } from 'vuex';
export default {
  data() {
    return {
      showForm: false,
      editMode: false,
      form: {
        id: null,
        name: '',
        description: '',
        duration_minutes: 0,
        calories_burned: 0,
      },
    };
  },
  computed: {
    ...mapState(['activities']),
  },
  created() {
    this.fetchActivities();
  },
  methods: {
    ...mapActions(['fetchActivities', 'addActivity', 'editActivity', 'removeActivity']),
    edit(act) {
      this.editMode = true;
      this.form = { ...act };
      this.showForm = true;
    },
    remove(id) {
      if (confirm('Delete this activity?')) {
        this.removeActivity(id);
      }
    },
    save() {
      if (this.editMode) {
        this.editActivity({ id: this.form.id, data: this.form });
      } else {
        this.addActivity(this.form);
      }
      this.cancel();
    },
    cancel() {
      this.showForm = false;
      this.editMode = false;
      this.form = {
        id: null,
        name: '',
        description: '',
        duration_minutes: 0,
        calories_burned: 0,
      };
    },
  },
};
</script>

<style scoped>
.activity-list {
  padding: 1rem;
}
.form {
  margin-top: 1rem;
  border: 1px solid #ccc;
  padding: 1rem;
}
</style>
