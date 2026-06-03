import * as Location from 'expo-location';
import {Accelerometer, Gyroscope} from 'expo-sensors';
import type {TelemetryEvent} from '../telemetry/schema';

type SensorSnapshot = {
  accelerationMs2?: number;
  gyroZ?: number;
};

const snapshot: SensorSnapshot = {};

export async function requestSensorPermissions(): Promise<boolean> {
  const foreground = await Location.requestForegroundPermissionsAsync();
  if (foreground.status !== Location.PermissionStatus.GRANTED) {
    return false;
  }

  await Location.requestBackgroundPermissionsAsync();
  return true;
}

export function subscribeMotionSensors(): () => void {
  Accelerometer.setUpdateInterval(500);
  Gyroscope.setUpdateInterval(500);

  const accelerometer = Accelerometer.addListener(reading => {
    snapshot.accelerationMs2 = reading.y * 9.81;
  });

  const gyroscope = Gyroscope.addListener(reading => {
    snapshot.gyroZ = reading.z;
  });

  return () => {
    accelerometer.remove();
    gyroscope.remove();
  };
}

export async function readTelemetrySample(tripId: string): Promise<TelemetryEvent | undefined> {
  const location = await Location.getCurrentPositionAsync({
    accuracy: Location.Accuracy.Balanced,
  });

  if (!location.coords.latitude || !location.coords.longitude) {
    return undefined;
  }

  return {
    trip_id: tripId,
    timestamp: new Date(location.timestamp).toISOString(),
    latitude: location.coords.latitude,
    longitude: location.coords.longitude,
    speed_kmh: Math.max(0, (location.coords.speed ?? 0) * 3.6),
    accuracy_meters: location.coords.accuracy ?? undefined,
    acceleration_ms2: snapshot.accelerationMs2,
    gyro_z: snapshot.gyroZ,
  };
}
