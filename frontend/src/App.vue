<template>
  <div class="app-container">
    <h1>Elementary PE Platform</h1>
    <router-view></router-view>
  </div>
</template>

<script setup>
import { createApp } from 'vue';
import App from './App.vue';
import router from './router';

createApp(App).use(router).mount('#app');
</script>

<style>
.app-container {
  font-family: Arial, sans-serif;
  padding: 1rem;
}
</style>
