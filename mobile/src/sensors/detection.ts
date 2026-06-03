import type {DrivingEvent, TelemetryEvent} from '../telemetry/schema';

const HARD_BRAKE_THRESHOLD = -8;
const RAPID_ACCELERATION_THRESHOLD = 7;
const GPS_ACCURACY_LOSS_METERS = 50;
const SHARP_TURN_GYRO_Z_THRESHOLD = 2.8;

export function detectDrivingEvents(sample: TelemetryEvent): DrivingEvent[] {
  const events: DrivingEvent[] = [];

  if (sample.acceleration_ms2 !== undefined && sample.acceleration_ms2 < HARD_BRAKE_THRESHOLD) {
    events.push(toDrivingEvent(sample, 'hard_brake', sample.acceleration_ms2));
  }

  if (sample.acceleration_ms2 !== undefined && sample.acceleration_ms2 > RAPID_ACCELERATION_THRESHOLD) {
    events.push(toDrivingEvent(sample, 'rapid_acceleration', sample.acceleration_ms2));
  }

  if (sample.gyro_z !== undefined && Math.abs(sample.gyro_z) > SHARP_TURN_GYRO_Z_THRESHOLD) {
    events.push(toDrivingEvent(sample, 'sharp_turn', sample.gyro_z));
  }

  if (sample.accuracy_meters !== undefined && sample.accuracy_meters > GPS_ACCURACY_LOSS_METERS) {
    events.push(toDrivingEvent(sample, 'gps_accuracy_loss', sample.accuracy_meters));
  }

  return events;
}

function toDrivingEvent(
  sample: TelemetryEvent,
  type: DrivingEvent['type'],
  value: number,
): DrivingEvent {
  return {
    trip_id: sample.trip_id,
    type,
    value,
    speed_kmh: sample.speed_kmh,
    timestamp: sample.timestamp,
  };
}
