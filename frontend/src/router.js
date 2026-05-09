import { createRouter, createWebHistory } from 'vue-router';
import ActivityList from './components/ActivityList.vue';
import ActivityDetail from './components/ActivityDetail.vue';

const routes = [
  { path: '/', name: 'Home', component: ActivityList },
  { path: '/activity/:id', name: 'ActivityDetail', component: ActivityDetail, props: true },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

export default router;
