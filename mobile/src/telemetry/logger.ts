import type {TelemetryLogEvent} from './schema';

export function emitTelemetryLog(event: TelemetryLogEvent): void {
  console.log(JSON.stringify(event));
}
