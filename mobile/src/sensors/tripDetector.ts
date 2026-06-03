export type TripDetectionSample = {
  timestampMs: number;
  speedKmh: number;
};

export type TripDetectionSignal = 'start_trip' | 'end_trip' | undefined;

const MOVING_SPEED_KMH = 15;
const MOVING_REQUIRED_MS = 2 * 60 * 1000;
const STOPPED_REQUIRED_MS = 7 * 60 * 1000;

export class TripDetector {
  private movingSinceMs?: number;
  private stoppedSinceMs?: number;
  private active = false;

  update(sample: TripDetectionSample): TripDetectionSignal {
    const isMoving = sample.speedKmh > MOVING_SPEED_KMH;

    if (!this.active) {
      if (!isMoving) {
        this.movingSinceMs = undefined;
        return undefined;
      }

      this.movingSinceMs ??= sample.timestampMs;
      if (sample.timestampMs - this.movingSinceMs >= MOVING_REQUIRED_MS) {
        this.active = true;
        this.stoppedSinceMs = undefined;
        return 'start_trip';
      }
      return undefined;
    }

    if (isMoving) {
      this.stoppedSinceMs = undefined;
      return undefined;
    }

    this.stoppedSinceMs ??= sample.timestampMs;
    if (sample.timestampMs - this.stoppedSinceMs >= STOPPED_REQUIRED_MS) {
      this.active = false;
      this.movingSinceMs = undefined;
      return 'end_trip';
    }

    return undefined;
  }
}
