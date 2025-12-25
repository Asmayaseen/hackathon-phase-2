// [Task]: T018
// [Spec]: specs/001-phase-ii-web-app/spec.md
// [Phase]: Hackathon II Phase II

import axios, { AxiosInstance, AxiosRequestConfig } from 'axios';

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

// Create axios instance with base configuration
const apiClient: AxiosInstance = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
  timeout: 10000, // 10 second timeout
});

// Request interceptor to inject JWT token
apiClient.interceptors.request.use(
  (config) => {
    // Get JWT token from localStorage
    const token = typeof window !== 'undefined' ? localStorage.getItem('auth_token') : null;

    if (token && config.headers) {
      config.headers.Authorization = `Bearer ${token}`;
    }

    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor to handle auth errors
apiClient.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      // Token expired or invalid - clear local storage and redirect to login
      if (typeof window !== 'undefined') {
        localStorage.removeItem('auth_token');
        localStorage.removeItem('user_id');
        localStorage.removeItem('user_email');
        window.location.href = '/login';
      }
    }
    return Promise.reject(error);
  }
);

// Authentication API
export const authAPI = {
  register: async (email: string, password: string) => {
    const response = await apiClient.post('/api/auth/register', { email, password });
    return response.data;
  },

  login: async (email: string, password: string) => {
    const response = await apiClient.post('/api/auth/login', { email, password });
    return response.data;
  },
};

// Tasks API
export const tasksAPI = {
  list: async (userId: number, completed?: boolean) => {
    const params = completed !== undefined ? { completed } : {};
    const response = await apiClient.get(`/api/${userId}/tasks`, { params });
    return response.data;
  },

  create: async (userId: number, title: string, description?: string) => {
    const response = await apiClient.post(`/api/${userId}/tasks`, { title, description });
    return response.data;
  },

  get: async (userId: number, taskId: number) => {
    const response = await apiClient.get(`/api/${userId}/tasks/${taskId}`);
    return response.data;
  },

  update: async (userId: number, taskId: number, title?: string, description?: string) => {
    const response = await apiClient.put(`/api/${userId}/tasks/${taskId}`, { title, description });
    return response.data;
  },

  delete: async (userId: number, taskId: number) => {
    const response = await apiClient.delete(`/api/${userId}/tasks/${taskId}`);
    return response.data;
  },

  toggleComplete: async (userId: number, taskId: number) => {
    const response = await apiClient.patch(`/api/${userId}/tasks/${taskId}/complete`);
    return response.data;
  },
};

// Helper functions for token management
export const setAuthToken = (token: string, userId: number, email: string) => {
  if (typeof window !== 'undefined') {
    localStorage.setItem('auth_token', token);
    localStorage.setItem('user_id', userId.toString());
    localStorage.setItem('user_email', email);
  }
};

export const getAuthToken = (): string | null => {
  if (typeof window !== 'undefined') {
    return localStorage.getItem('auth_token');
  }
  return null;
};

export const getUserId = (): number | null => {
  if (typeof window !== 'undefined') {
    const userId = localStorage.getItem('user_id');
    return userId ? parseInt(userId, 10) : null;
  }
  return null;
};

export const clearAuth = () => {
  if (typeof window !== 'undefined') {
    localStorage.removeItem('auth_token');
    localStorage.removeItem('user_id');
    localStorage.removeItem('user_email');
  }
};

export const isAuthenticated = (): boolean => {
  return getAuthToken() !== null && getUserId() !== null;
};

export default apiClient;
