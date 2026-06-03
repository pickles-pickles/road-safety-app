import {apiClient} from './client';

export type Trip = {
  id: string;
  started_at: string;
  ended_at?: string;
  status: 'active' | 'ended';
};

export async function startTrip(): Promise<Trip> {
  const response = await apiClient.post<Trip>('/trips/start');
  return response.data;
}

export async function endTrip(tripId: string): Promise<Trip> {
  const response = await apiClient.post<Trip>('/trips/end', {trip_id: tripId});
  return response.data;
}

export async function getTripHistory(): Promise<Trip[]> {
  const response = await apiClient.get<Trip[]>('/trips/history');
  return response.data;
}
