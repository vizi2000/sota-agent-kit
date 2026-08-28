/**
 * Autocheck spots (TypeScript). Optional Feedby ingest via FEEDBY_INGEST_URL.
 */

export interface AutocheckResult<T> {
  success: boolean;
  value?: T;
  error?: string;
  durationMs: number;
}

export function autocheckSpot<T>(
  name: string,
  fn: () => T,
  validator: (val: T) => boolean,
  errorMessage = "Value out of valid operational range"
): T {
  const start = performance.now();
  try {
    const res = fn();
    const durationMs = performance.now() - start;
    if (!validator(res)) {
      const err = `[Autocheck Failure] ${name}: ${errorMessage}`;
      reportAnomalyToFeedby(name, err, { durationMs, value: res });
      console.error(err);
    }
    return res;
  } catch (err: unknown) {
    const durationMs = performance.now() - start;
    const message = err instanceof Error ? err.message : "Execution exception";
    reportAnomalyToFeedby(name, message, { durationMs });
    throw err;
  }
}

export async function autocheckSpotAsync<T>(
  name: string,
  fn: () => Promise<T>,
  validator: (val: T) => boolean,
  errorMessage = "Value out of valid operational range"
): Promise<T> {
  const start = performance.now();
  try {
    const res = await fn();
    const durationMs = performance.now() - start;
    if (!validator(res)) {
      const err = `[Autocheck Failure] ${name}: ${errorMessage}`;
      reportAnomalyToFeedby(name, err, { durationMs, value: res });
      console.error(err);
    }
    return res;
  } catch (err: unknown) {
    const durationMs = performance.now() - start;
    const message = err instanceof Error ? err.message : "Execution exception";
    reportAnomalyToFeedby(name, message, { durationMs });
    throw err;
  }
}

function reportAnomalyToFeedby(
  spotName: string,
  message: string,
  metadata: Record<string, unknown>
): void {
  const url = process.env.FEEDBY_INGEST_URL;
  if (!url) return;
  fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      spot: spotName,
      message,
      metadata,
      timestamp: new Date().toISOString(),
    }),
  }).catch(() => {});
}
