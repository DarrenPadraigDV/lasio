import io
import os
import time

import lasio

here = os.path.dirname(__file__)
path = os.path.join(here, "tests", "examples", "1.2", "sample_big.las")

las = lasio.read(path)
print("rows x cols:", las.data.shape)

# warmup
buf = io.StringIO()
las.write(buf, version=2.0)
baseline_output = buf.getvalue()

N = 3
durations = []
for _ in range(N):
    buf = io.StringIO()
    t0 = time.perf_counter()
    las.write(buf, version=2.0)
    durations.append(time.perf_counter() - t0)

print("durations (s):", ["%.3f" % d for d in durations])
print("best (s):", "%.3f" % min(durations))
print("output size (bytes):", len(baseline_output))

# Also save the output for later diffing
out_path = os.path.join(here, "_bench_output.las")
with open(out_path, "w") as f:
    f.write(baseline_output)
print("wrote:", out_path)
