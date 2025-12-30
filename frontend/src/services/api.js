// API 基础配置
const API_BASE_URL = 'http://localhost:8001';

// 通用的 fetch 封装函数
const api = {
  baseURL: API_BASE_URL,
  timeout: 300000, // 请求超时时间（300秒）
  
  // GET 请求
  get: async (url, options = {}) => {
    return fetch(`${API_BASE_URL}${url}`, {
      method: 'GET',
      headers: {
        'Content-Type': 'application/json',
        ...options.headers
      },
      ...options
    });
  },
  
  // POST 请求
  post: async (url, data, options = {}) => {
    return fetch(`${API_BASE_URL}${url}`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        ...options.headers
      },
      body: JSON.stringify(data),
      ...options
    });
  },
  
  // PUT 请求
  put: async (url, data, options = {}) => {
    return fetch(`${API_BASE_URL}${url}`, {
      method: 'PUT',
      headers: {
        'Content-Type': 'application/json',
        ...options.headers
      },
      body: JSON.stringify(data),
      ...options
    });
  },
  
  // DELETE 请求
  delete: async (url, options = {}) => {
    return fetch(`${API_BASE_URL}${url}`, {
      method: 'DELETE',
      headers: {
        'Content-Type': 'application/json',
        ...options.headers
      },
      ...options
    });
  }
};

export default api;