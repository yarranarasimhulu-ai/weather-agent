import axios from 'axios';

const API_BASE_URL = 'http://192.168.1.51:8000/api';

export const weatherApi = {
  getCurrentWeather: (city: string) => axios.get(`${API_BASE_URL}/weather/${city}`),
  getForecast: (city: string) => axios.get(`${API_BASE_URL}/forecast/${city}`),
  getHistory: () => axios.get(`${API_BASE_URL}/history`),
};

export const WS_BASE_URL = 'ws://localhost:8000/ws/chat';
