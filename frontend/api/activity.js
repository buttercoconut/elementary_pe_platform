import axios from 'axios';

const API_BASE = 'http://localhost:8000';

export const getActivities = () => axios.get(`${API_BASE}/activities/`).then(r => r.data);
export const createActivity = (data) => axios.post(`${API_BASE}/activities/`, data).then(r => r.data);
export const updateActivity = (id, data) => axios.put(`${API_BASE}/activities/${id}`, data).then(r => r.data);
export const deleteActivity = (id) => axios.delete(`${API_BASE}/activities/${id}`).then(r => r.data);
