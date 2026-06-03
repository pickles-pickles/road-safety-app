import {apiClient} from './client';

export type AuthResponse = {
  access: string;
  refresh: string;
};

export async function register(email: string, password: string): Promise<AuthResponse> {
  const response = await apiClient.post<AuthResponse>('/auth/register', {email, password});
  return response.data;
}

export async function login(email: string, password: string): Promise<AuthResponse> {
  const response = await apiClient.post<AuthResponse>('/auth/login', {email, password});
  return response.data;
}
