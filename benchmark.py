"""In 6 bang census cho abstract ProtoGuard (arXiv:2612.48936)."""
from fractions import Fraction

import protoguard_lab as pg


def pct(fr):
    return f"{float(fr) * 100:.2f}%"


print("Bang 1 - Goal completion rate (macro-averaged)")
print(f"  skills-only {pct(pg.GCR_SKILLS)} -> full {pct(pg.GCR_FULL)}"
      f"  (+{float(pg.gcr_gain_points()):.1f} diem, x{float(pg.gcr_ratio()):.2f})")
print(f"  that bai {pct(1 - pg.GCR_SKILLS)} -> {pct(1 - pg.GCR_FULL)}"
      f"  (cat {pct(pg.failure_cut_relative())} tuong doi,"
      f" ti le {float(pg.failure_ratio()):.2f}x)")
lo, hi = pg.rounding_bounds_gcr_ratio()
print(f"  ti le GCR theo lam tron: [{float(lo):.2f}; {float(hi):.2f}]x")

print("Bang 2 - Baseline ngoai (3 workflow, tot nhat 22,6%)")
print(f"  full hon baseline tot nhat >= {float(pg.external_gap_points()):.1f} diem"
      f" (x{float(pg.GCR_FULL / pg.GCR_EXTERNAL_MAX):.2f})")
print(f"  baseline tot nhat / skills-only = x{float(pg.external_over_skills()):.2f};"
      " 2 baseline con lai khong co so")

print("Bang 3 - Thoi gian va token")
print(f"  thoi gian {float(pg.TIME_SKILLS)}s -> {float(pg.TIME_FULL)}s"
      f" (tiet kiem {float(pg.time_saved_seconds()):.1f}s,"
      f" con {pct(pg.time_remaining())}, nhanh x{float(pg.speedup()):.2f})")
print(f"  token/trial con {pct(pg.token_remaining())}"
      f" (x{float(pg.token_ratio()):.2f} it hon);"
      f" token/giay suy ra con {pct(pg.tokens_per_second_ratio())}")

print("Bang 4 - Chi phi moi lan thanh cong (suy ra, cung caveat macro/mean)")
for name, rem in [("token", pg.token_remaining()), ("thoi gian", pg.time_remaining())]:
    r = pg.cost_per_success_ratio(rem)
    print(f"  {name}/thanh cong con {pct(r)} (x{float(1 / r):.1f} it hon)")

print("Bang 5 - Macro-mean khong chan setting te nhat neu thieu so setting")
for s in (5, 10, 20, 50, 100):
    print(f"  {s:>3} setting: full te nhat >= {pct(max(Fraction(0), pg.worst_setting_lower_bound(s)))}"
          f" | skills tot nhat <= {pct(pg.best_skills_setting_upper_bound(s))}")

print("Bang 6 - Mau so nho nhat va can tren 0 vi pham (minh hoa)")
for p in (4.1, 98.9, 22.6):
    k, n = pg.min_denominator(p)
    print(f"  {p}% khop tu {k}/{n}")
for n in (50, 100, 500, 1000):
    print(f"  0 vi pham/{n} trial: can tren Wilson 95% {pg.zero_violation_upper(n) * 100:.2f}%")
