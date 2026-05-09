import axios from 'axios';

const API_BASE = 'http://localhost:3000/api'; // Adjust as needed

export default {
  getActivities() {
    return axios.get(`${API_BASE}/activities`);
  },
  getActivity(id) {
    return axios.get(`${API_BASE}/activities/${id}`);
  },
  createActivity(data) {
    return axios.post(`${API_BASE}/activities`, data);
  },
  updateActivity(id, data) {
    return axios.put(`${API_BASE}/activities/${id}`, data);
  },
  deleteActivity(id) {
    return axios.delete(`${API_BASE}/activities/${id}`);
  },
};
