import {ingestDrivingEvent, ingestTelemetry} from '../../services/api/eventsApi';
import {endTrip, startTrip} from '../../services/api/tripsApi';
import {detectDrivingEvents} from '../../sensors/detection';
import {emitTelemetryLog} from '../../telemetry/logger';
import type {TelemetryEvent} from '../../telemetry/schema';

export async function beginTrip() {
  const trip = await startTrip();
  emitTelemetryLog({event: 'trip_started', trip_id: trip.id, timestamp: trip.started_at});
  return trip;
}

export async function finishTrip(tripId: string) {
  const trip = await endTrip(tripId);
  emitTelemetryLog({
    event: 'trip_ended',
    trip_id: trip.id,
    timestamp: trip.ended_at ?? new Date().toISOString(),
  });
  return trip;
}

export async function submitTelemetrySample(sample: TelemetryEvent): Promise<void> {
  await ingestTelemetry(sample);
  emitTelemetryLog({
    event: 'telemetry_sample',
    trip_id: sample.trip_id,
    speed: sample.speed_kmh,
    timestamp: sample.timestamp,
  });

  const drivingEvents = detectDrivingEvents(sample);
  await Promise.all(
    drivingEvents.map(async event => {
      await ingestDrivingEvent(event);
      emitTelemetryLog({
        event: event.type,
        trip_id: event.trip_id,
        value: event.value,
        speed: event.speed_kmh,
        timestamp: event.timestamp,
      });
    }),
  );
}
