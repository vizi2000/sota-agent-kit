"""
Autocheck spots (Python). Optional Feedby ingest via FEEDBY_INGEST_URL.
"""
import time, functools, os, json, urllib.request


def autocheck_spot(name: str, validator=None, error_msg="Value out of valid range"):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            start = time.time()
            try:
                result = func(*args, **kwargs)
                duration_ms = (time.time() - start) * 1000
                if validator and not validator(result):
                    err = f"[Autocheck Failure] {name}: {error_msg} (got: {result})"
                    print(err)
                    _report_anomaly(name, err, duration_ms)
                return result
            except Exception as e:
                duration_ms = (time.time() - start) * 1000
                _report_anomaly(name, str(e), duration_ms)
                raise e
        return wrapper
    return decorator


def _report_anomaly(spot_name: str, message: str, duration_ms: float):
    feedby_url = os.getenv("FEEDBY_INGEST_URL")
    if not feedby_url:
        return
    try:
        req = urllib.request.Request(
            feedby_url,
            data=json.dumps(
                {"spot": spot_name, "message": message, "duration_ms": duration_ms}
            ).encode("utf-8"),
            headers={"Content-Type": "application/json"},
        )
        urllib.request.urlopen(req, timeout=1)
    except Exception:
        pass
