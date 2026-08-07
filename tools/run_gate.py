#!/usr/bin/env python3
"""Run-gate: execute every pattern, fail loudly on any failure.

⛔ NOT `subprocess.run(..., timeout=)`. That kills only the DIRECT child, so a pattern
that spawns a worker (threads are fine; a subprocess is not) leaves the grandchild
running at 100% CPU after the gate has moved on and reported. Measured against a
fixture built to orphan on purpose: the old semantics left the grandchild RUNNING,
these reap it. Same discipline as the library's mutation ruler.

A timeout is reported as TIMEOUT, not silently folded into FAIL — "it hung" and "it
asserted" are different findings, and a gate that cannot tell them apart sends you
looking for a logic bug that is really a deadlock.
"""
import os
import signal
import subprocess
import sys
import time
from pathlib import Path

TIMEOUT = 90

root = Path(__file__).resolve().parent.parent
files = sorted((root / "patterns").rglob("*.py"))
failed, timed_out = [], []

for f in files:
    t0 = time.time()
    p = subprocess.Popen(
        [sys.executable, str(f)],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        start_new_session=True,          # own process group, so killpg reaches the tree
    )
    try:
        _, err = p.communicate(timeout=TIMEOUT)
        state = "PASS" if p.returncode == 0 else "FAIL"
        if p.returncode != 0:
            failed.append((f, (err or "").strip().splitlines()[-1:] or [""]))
    except subprocess.TimeoutExpired:
        try:
            os.killpg(os.getpgid(p.pid), signal.SIGKILL)
        except (ProcessLookupError, PermissionError):
            pass
        p.communicate()
        state = "TIME"
        timed_out.append(f)
    print(f"{state:4s} {time.time()-t0:6.1f}s  {f.relative_to(root)}")

print(f"\n{len(files)-len(failed)-len(timed_out)}/{len(files)} PASS")
if failed:
    print(f"{len(failed)} FAILED:")
    for f, msg in failed:
        print(f"  {f.relative_to(root)}: {msg[0] if msg else ''}")
if timed_out:
    print(f"{len(timed_out)} TIMED OUT (>{TIMEOUT}s):")
    for f in timed_out:
        print(f"  {f.relative_to(root)}")
sys.exit(1 if (failed or timed_out) else 0)
