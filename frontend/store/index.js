import { createStore } from 'vuex';
import * as activityApi from '../api/activity';

export default createStore({
  state: {
    activities: [],
    loading: false,
    error: null,
  },
  mutations: {
    setActivities(state, activities) {
      state.activities = activities;
    },
    setLoading(state, loading) {
      state.loading = loading;
    },
    setError(state, error) {
      state.error = error;
    },
  },
  actions: {
    async fetchActivities({ commit }) {
      commit('setLoading', true);
      try {
        const activities = await activityApi.getActivities();
        commit('setActivities', activities);
      } catch (e) {
        commit('setError', e.message);
      } finally {
        commit('setLoading', false);
      }
    },
    async addActivity({ dispatch }, data) {
      await activityApi.createActivity(data);
      dispatch('fetchActivities');
    },
    async editActivity({ dispatch }, { id, data }) {
      await activityApi.updateActivity(id, data);
      dispatch('fetchActivities');
    },
    async removeActivity({ dispatch }, id) {
      await activityApi.deleteActivity(id);
      dispatch('fetchActivities');
    },
  },
});
