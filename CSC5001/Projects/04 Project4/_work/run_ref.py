import subprocess, sys, time, os

PY = sys.executable
files = ['A-sample-1', 'A-sample-2', 'A-practice', 'A-scale']
for f in files:
    src = os.path.join('data', f + '.in')
    t0 = time.perf_counter()
    with open(src, 'rb') as fh:
        r = subprocess.run([PY, '_work/A_ref.py'], stdin=fh, capture_output=True)
    dt = time.perf_counter() - t0
    out = r.stdout.decode().split('\n')
    print('%-14s %7.1f ms   L=%-8s second-line-fields=%d' % (f, dt * 1000, out[0], len(out[1].split())))
