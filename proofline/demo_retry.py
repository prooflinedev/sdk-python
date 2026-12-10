# demo_retry.py
import sys
sys.path.insert(0, r"D:\profline\sdk-python")

from proofline._transport import IDEMPOTENT_METHODS, retry_delay

print("=== IDEMPOTENT_METHODS ===")
for m in sorted(IDEMPOTENT_METHODS):
    print(f"  {m}")

print("\n=== Retry Behavior ===")
print(f"GET retries?    {'GET' in IDEMPOTENT_METHODS}")      # True
print(f"PUT retries?    {'PUT' in IDEMPOTENT_METHODS}")      # True
print(f"DELETE retries? {'DELETE' in IDEMPOTENT_METHODS}")   # True
print(f"POST retries?   {'POST' in IDEMPOTENT_METHODS}")     # False
print(f"PATCH retries?  {'PATCH' in IDEMPOTENT_METHODS}")    # False

print("\n=== Jitter on Exponential Backoff ===")
for attempt in range(4):
    base = float(2**attempt)
    delays = [retry_delay(None, attempt) for _ in range(20)]
    avg = sum(delays) / len(delays)
    print(f"  Attempt {attempt}: base={base}s, avg={avg:.3f}s (expected ~{base}s)")