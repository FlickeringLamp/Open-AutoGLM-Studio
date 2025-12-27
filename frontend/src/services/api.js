import axios from 'axios';

// axios实例
const api = axios.create({
  baseURL: 'http://localhost:8001', // 后端API地址
  timeout: 300000, // 请求超时时间（300秒）
  headers: {
    'Content-Type': 'application/json',
  },
});

export default api;