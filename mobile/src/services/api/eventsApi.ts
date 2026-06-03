import {apiClient} from './client';
import type {DrivingEvent, TelemetryEvent} from '../../telemetry/schema';

export async function ingestTelemetry(event: TelemetryEvent): Promise<void> {
  await apiClient.post('/events/telemetry', event);
}

export async function ingestDrivingEvent(event: DrivingEvent): Promise<void> {
  await apiClient.post('/events/driving', event);
}
