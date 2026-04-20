import hashlib
import io
import os
import time

import lasio

here = os.path.dirname(__file__)
path = os.path.join(here, "tests", "examples", "1.2", "sample_big.las")
baseline = os.path.join(here, "_bench_output.las")

las = lasio.read(path)

buf = io.StringIO()
las.write(buf, version=2.0)
new_output = buf.getvalue()

with open(baseline) as f:
    old_output = f.read()

print("old len:", len(old_output))
print("new len:", len(new_output))
print("old sha:", hashlib.sha256(old_output.encode()).hexdigest()[:16])
print("new sha:", hashlib.sha256(new_output.encode()).hexdigest()[:16])
print("identical:", old_output == new_output)

if old_output != new_output:
    for i, (a, b) in enumerate(zip(old_output, new_output)):
        if a != b:
            lo = max(0, i - 40)
            hi = min(len(old_output), i + 40)
            print("first diff @", i)
            print("old:", repr(old_output[lo:hi]))
            print("new:", repr(new_output[lo:hi]))
            break

N = 5
durations = []
for _ in range(N):
    buf = io.StringIO()
    t0 = time.perf_counter()
    las.write(buf, version=2.0)
    durations.append(time.perf_counter() - t0)

print("durations (s):", ["%.3f" % d for d in durations])
print("best (s):", "%.3f" % min(durations))
