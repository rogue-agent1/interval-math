#!/usr/bin/env python3
"""Interval arithmetic — operations preserving uncertainty bounds."""
import sys

class Interval:
    def __init__(self, lo, hi): self.lo, self.hi = min(lo,hi), max(lo,hi)
    def __repr__(self): return f"[{self.lo:.6g}, {self.hi:.6g}]"
    def __add__(s, o): return Interval(s.lo+o.lo, s.hi+o.hi)
    def __sub__(s, o): return Interval(s.lo-o.hi, s.hi-o.lo)
    def __mul__(s, o):
        ps = [s.lo*o.lo, s.lo*o.hi, s.hi*o.lo, s.hi*o.hi]
        return Interval(min(ps), max(ps))
    def __truediv__(s, o):
        if o.lo <= 0 <= o.hi: raise ZeroDivisionError("Division by interval containing 0")
        return s * Interval(1/o.hi, 1/o.lo)
    def __contains__(s, x): return s.lo <= x <= s.hi
    def width(s): return s.hi - s.lo
    def mid(s): return (s.lo + s.hi) / 2
    def overlaps(s, o): return s.lo <= o.hi and o.lo <= s.hi
    def intersect(s, o):
        if not s.overlaps(o): return None
        return Interval(max(s.lo, o.lo), min(s.hi, o.hi))
    def union(s, o): return Interval(min(s.lo, o.lo), max(s.hi, o.hi))

def cli():
    if len(sys.argv) < 2:
        print("Usage: interval_math <cmd> lo1 hi1 [lo2 hi2]"); print("  add|sub|mul|div|overlap|width"); sys.exit(1)
    cmd = sys.argv[1]
    a = Interval(float(sys.argv[2]), float(sys.argv[3]))
    if cmd == "width": print(f"{a} width={a.width():.6g} mid={a.mid():.6g}"); return
    b = Interval(float(sys.argv[4]), float(sys.argv[5]))
    ops = {"add": a+b, "sub": a-b, "mul": a*b, "div": a/b}
    if cmd in ops: print(f"{a} {cmd} {b} = {ops[cmd]}")
    elif cmd == "overlap": print(f"Overlaps: {a.overlaps(b)}, intersection: {a.intersect(b)}")

if __name__ == "__main__": cli()
