"""Census so hoc cho abstract ProtoGuard (arXiv:2612.48936).

Chi dung cac con so in trong abstract chinh thuc tren arXiv; khong chay
he goc. Ti le chinh xac dung Fraction, thu vien chuan thuan.
"""
import math
from fractions import Fraction

GCR_SKILLS = Fraction(41, 1000)    # macro-averaged goal completion, skills-only
GCR_FULL = Fraction(989, 1000)     # macro-averaged, full configuration
GCR_EXTERNAL_MAX = Fraction(226, 1000)  # tot nhat trong 3 workflow baseline ngoai
EXTERNAL_BASELINES = 3

TIME_SKILLS = Fraction(2496, 10)   # giay, mean execution time
TIME_FULL = Fraction(476, 10)      # giay
TOKEN_FALL = Fraction(915, 1000)   # runtime token cost/trial giam 91,5%


def gcr_gain_points():
    return (GCR_FULL - GCR_SKILLS) * 100


def gcr_ratio():
    return GCR_FULL / GCR_SKILLS


def failure_cut_relative():
    """Phan that bai bi cat: (95,9 - 1,1) / 95,9."""
    return ((1 - GCR_SKILLS) - (1 - GCR_FULL)) / (1 - GCR_SKILLS)


def failure_ratio():
    return (1 - GCR_SKILLS) / (1 - GCR_FULL)


def external_gap_points():
    """Khoang cach toi thieu full vs baseline ngoai tot nhat."""
    return (GCR_FULL - GCR_EXTERNAL_MAX) * 100


def external_over_skills():
    return GCR_EXTERNAL_MAX / GCR_SKILLS


def time_saved_seconds():
    return TIME_SKILLS - TIME_FULL


def time_remaining():
    return TIME_FULL / TIME_SKILLS


def speedup():
    return TIME_SKILLS / TIME_FULL


def token_remaining():
    return 1 - TOKEN_FALL


def token_ratio():
    return 1 / token_remaining()


def tokens_per_second_ratio():
    """Token/giay tuong doi: token con 8,5% trong 19,07% thoi gian.

    Minh hoa tu hai so trung binh abstract in; hai trung binh co the
    khac cach gop (macro vs mean) nen day la ti le suy ra, khong phai
    so do truc tiep.
    """
    return token_remaining() / time_remaining()


def cost_per_success_ratio(cost_remaining):
    """Chi phi moi lan thanh cong tuong doi, neu ti le thanh cong nhan
    len gcr_ratio() lan va chi phi/trial con cost_remaining."""
    return cost_remaining / gcr_ratio()


def worst_setting_lower_bound(settings):
    """Can duoi cua setting te nhat neu macro-mean 98,9% tren `settings`
    setting trong so bang nhau va cac setting con lai toi da 100%.

    Tra ve Fraction co the am (vo nghia) khi settings lon: do chinh la
    diem -- macro-mean khong chan duoc setting te nhat neu khong biet
    so setting.
    """
    return GCR_FULL * settings - (settings - 1)


def best_skills_setting_upper_bound(settings):
    """Can tren cua setting tot nhat cua skills-only (macro-mean 4,1%)."""
    return min(Fraction(1), GCR_SKILLS * settings)


def min_denominator(pct_one_decimal):
    """Mau so nho nhat k/n lam tron thanh pct (1 chu so thap phan)."""
    for n in range(1, 5000):
        k = round(pct_one_decimal / 100 * n)
        if round(k / n * 100, 1) == pct_one_decimal:
            return k, n
    raise ValueError(pct_one_decimal)


def wilson(k, n, z=1.959964):
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - h, c + h


def zero_violation_upper(n):
    """Can tren Wilson 95% cho ti le vi pham that khi quan sat 0/n.

    Abstract noi runtime enforcement loai bo vi pham da giao (delivered)
    nhung khong in so trial/vi pham bi chan, nen chi minh hoa theo n.
    """
    return wilson(0, n)[1]


def rounding_bounds_gcr_ratio():
    lo = Fraction(9885, 10000) / Fraction(415, 10000)
    hi = Fraction(9895, 10000) / Fraction(405, 10000)
    return lo, hi
