import axios from 'axios';
import {storage} from '../../storage/mmkv';
import {emitTelemetryLog} from '../../telemetry/logger';

export const apiClient = axios.create({
  baseURL: 'http://localhost:8000/api',
  timeout: 10000,
});

apiClient.interceptors.request.use(config => {
  const token = storage.getString('auth.accessToken');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

apiClient.interceptors.response.use(
  response => response,
  error => {
    emitTelemetryLog({
      event: 'api_error',
      timestamp: new Date().toISOString(),
      metadata: {
        url: error.config?.url,
        method: error.config?.method,
        status: error.response?.status,
      },
    });
    return Promise.reject(error);
  },
);
