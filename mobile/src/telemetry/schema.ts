export type TelemetryLogEvent = {
  event: string;
  trip_id?: string;
  value?: number;
  speed?: number;
  timestamp: string;
  metadata?: Record<string, unknown>;
};

export type TelemetryEvent = {
  trip_id: string;
  timestamp: string;
  latitude: number;
  longitude: number;
  speed_kmh: number;
  accuracy_meters?: number;
  acceleration_ms2?: number;
  gyro_z?: number;
};

export type DrivingEvent = {
  trip_id: string;
  type: 'hard_brake' | 'sharp_turn' | 'rapid_acceleration' | 'gps_accuracy_loss';
  timestamp: string;
  value: number;
  speed_kmh?: number;
  metadata?: Record<string, unknown>;
};
