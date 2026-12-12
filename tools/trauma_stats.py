"""Small, dependency-free toolkit for the project's analyses.

Diagnostic accuracy with confidence intervals, likelihood ratios and post-test probability,
sample size for diagnostic accuracy (Buderer), and bedside scores used in the handbook
(shock index, ABC, TASH, McKenney hemoperitoneum score, RTS, ISS).

Every formula is documented in handbook/09 and handbook/12. Standard library only (Python 3.8+).

Example:
    >>> from trauma_stats import diagnostic_accuracy
    >>> r = diagnostic_accuracy(tp=45, fp=3, fn=15, tn=137)
    >>> round(r['sensitivity'], 3), round(r['specificity'], 3)
    (0.75, 0.979)
"""
from __future__ import annotations
import math
from typing import Dict, Iterable, Optional, Tuple

Z95 = 1.959963984540054


# ----------------------------------------------------------------- intervals
def wilson_ci(successes: int, n: int, z: float = Z95) -> Tuple[float, float]:
    """Wilson score interval for a binomial proportion."""
    if n <= 0:
        return (float('nan'), float('nan'))
    p = successes / n
    denom = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / denom
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
    return (max(0.0, centre - half), min(1.0, centre + half))


def _log_ratio_ci(est: float, se_log: float, z: float = Z95) -> Tuple[float, float]:
    if est <= 0 or not math.isfinite(est) or not math.isfinite(se_log):
        return (float('nan'), float('nan'))
    return (math.exp(math.log(est) - z * se_log), math.exp(math.log(est) + z * se_log))


# ----------------------------------------------------------------- accuracy
def diagnostic_accuracy(tp: int, fp: int, fn: int, tn: int, z: float = Z95) -> Dict[str, object]:
    """Sensitivity, specificity, PPV, NPV (Wilson CIs) and likelihood ratios (log-method CIs).

    A 0.5 continuity correction is applied to the LR standard errors only when a cell is zero.
    """
    pos, neg = tp + fn, fp + tn
    sens = tp / pos if pos else float('nan')
    spec = tn / neg if neg else float('nan')
    ppv = tp / (tp + fp) if (tp + fp) else float('nan')
    npv = tn / (tn + fn) if (tn + fn) else float('nan')
    a, b, c, d = (tp, fp, fn, tn) if min(tp, fp, fn, tn) > 0 else (tp + .5, fp + .5, fn + .5, tn + .5)
    s_, sp_ = a / (a + c), d / (b + d)
    lr_pos = s_ / (1 - sp_) if sp_ < 1 else float('inf')
    lr_neg = (1 - s_) / sp_ if sp_ > 0 else float('inf')
    se_pos = math.sqrt(1 / a - 1 / (a + c) + 1 / b - 1 / (b + d))
    se_neg = math.sqrt(1 / c - 1 / (a + c) + 1 / d - 1 / (b + d))
    return {
        'n': pos + neg, 'prevalence': pos / (pos + neg) if (pos + neg) else float('nan'),
        'sensitivity': sens, 'sensitivity_ci': wilson_ci(tp, pos, z),
        'specificity': spec, 'specificity_ci': wilson_ci(tn, neg, z),
        'ppv': ppv, 'ppv_ci': wilson_ci(tp, tp + fp, z),
        'npv': npv, 'npv_ci': wilson_ci(tn, tn + fn, z),
        'lr_positive': lr_pos, 'lr_positive_ci': _log_ratio_ci(lr_pos, se_pos, z),
        'lr_negative': lr_neg, 'lr_negative_ci': _log_ratio_ci(lr_neg, se_neg, z),
        'accuracy': (tp + tn) / (pos + neg) if (pos + neg) else float('nan'),
    }


def post_test_probability(pretest: float, lr: float) -> float:
    """Bayes with odds: post-test odds = pre-test odds x LR."""
    if not 0 < pretest < 1:
        raise ValueError('pretest must be between 0 and 1')
    odds = pretest / (1 - pretest) * lr
    return odds / (1 + odds)


def auroc(scores_pos: Iterable[float], scores_neg: Iterable[float]) -> float:
    """Area under the ROC curve (Mann-Whitney; ties count 0.5)."""
    p, n = list(scores_pos), list(scores_neg)
    if not p or not n:
        return float('nan')
    wins = sum((1.0 if x > y else 0.5 if x == y else 0.0) for x in p for y in n)
    return wins / (len(p) * len(n))


def cohen_kappa(table: Iterable[Iterable[int]]) -> float:
    """Cohen's kappa from a square agreement table (rows: reader 1, cols: reader 2)."""
    t = [list(r) for r in table]
    k = len(t); n = sum(map(sum, t))
    po = sum(t[i][i] for i in range(k)) / n
    pe = sum(sum(t[i]) * sum(t[r][i] for r in range(k)) for i in range(k)) / (n * n)
    return (po - pe) / (1 - pe) if pe < 1 else float('nan')


# ----------------------------------------------------------------- sample size
def buderer_sample_size(expected: float, half_width: float, prevalence: float,
                        target: str = 'sensitivity', z: float = Z95) -> Dict[str, int]:
    """Buderer (1996): participants needed so the CI of sensitivity (or specificity) has a given half-width.

    n_condition = z^2 * p(1-p) / d^2 ; total = n_condition / prevalence (sensitivity)
    or n_condition / (1 - prevalence) (specificity).
    """
    if not (0 < expected < 1 and 0 < half_width < 1 and 0 < prevalence < 1):
        raise ValueError('arguments must be proportions in (0, 1)')
    n_cond = math.ceil(z * z * expected * (1 - expected) / (half_width ** 2))
    frac = prevalence if target == 'sensitivity' else (1 - prevalence)
    return {'n_with_condition' if target == 'sensitivity' else 'n_without_condition': n_cond,
            'n_total': math.ceil(n_cond / frac)}


# ----------------------------------------------------------------- bedside scores
def shock_index(hr: float, sbp: float) -> float:
    return hr / sbp


def abc_score(penetrating: bool, sbp: float, hr: float, fast_positive: bool) -> int:
    """ABC score (Nunez 2009): 1 point each; >= 2 suggests massive transfusion risk."""
    return int(penetrating) + int(sbp <= 90) + int(hr >= 120) + int(fast_positive)


def tash_score(sbp: float, hb: float, fast_fluid: bool, fracture_ais: Optional[int],
               hr: float, base_excess: float, male: bool) -> int:
    """TASH (Yucel 2006), 0-28. fracture_ais: AIS of complex long-bone/pelvic fracture (None if absent)."""
    pts = 0
    pts += 4 if sbp < 100 else 1 if sbp < 120 else 0
    pts += 8 if hb < 7 else 6 if hb < 9 else 4 if hb < 10 else 3 if hb < 11 else 2 if hb < 12 else 0
    pts += 3 if fast_fluid else 0
    if fracture_ais is not None:
        pts += 6 if fracture_ais >= 5 else 3 if fracture_ais >= 3 else 0
    pts += 2 if hr > 120 else 0
    pts += 4 if base_excess < -10 else 3 if base_excess < -6 else 1 if base_excess < -2 else 0
    pts += 1 if male else 0
    return pts


def tash_probability(score: float) -> float:
    """Logistic transform often reproduced for TASH: p = 1 / (1 + exp(4.9 - 0.3 * score)).

    WARNING: secondary sources disagree. With these coefficients TASH 16 gives ~48% (matching the
    "16 points = about 50%" statement), but a probability table in one trial protocol (TASH 21-23 ->
    71-82%) fits an intercept nearer -5.4. Check the original paper (Yucel 2006) before research use.
    """
    return 1 / (1 + math.exp(4.9 - 0.3 * score))


def mckenney_score(max_depth_cm: float, n_other_positive_areas: int) -> float:
    """McKenney (2001): depth (cm) of largest pocket + 1 per additional positive area; >= 3 predicted laparotomy."""
    return round(max_depth_cm + n_other_positive_areas, 1)


def rts(gcs: int, sbp: float, rr: float) -> float:
    """Revised Trauma Score (Champion 1989), weighted, range 0-7.8408."""
    def cg(g): return 4 if g >= 13 else 3 if g >= 9 else 2 if g >= 6 else 1 if g >= 4 else 0
    def cs(s): return 4 if s > 89 else 3 if s >= 76 else 2 if s >= 50 else 1 if s >= 1 else 0
    def cr(r): return 4 if 10 <= r <= 29 else 3 if r > 29 else 2 if r >= 6 else 1 if r >= 1 else 0
    return round(0.9368 * cg(gcs) + 0.7326 * cs(sbp) + 0.2908 * cr(rr), 4)


def iss(ais_by_region: Dict[str, int]) -> int:
    """Injury Severity Score from the highest AIS in each of the six ISS regions. Any AIS 6 -> 75."""
    vals = [v for v in ais_by_region.values() if v]
    if any(v >= 6 for v in vals):
        return 75
    top = sorted(vals, reverse=True)[:3]
    return sum(v * v for v in top)


if __name__ == '__main__':
    r = diagnostic_accuracy(45, 3, 15, 137)
    print({k: (round(v, 3) if isinstance(v, float) else tuple(round(x, 3) for x in v) if isinstance(v, tuple) else v) for k, v in r.items()})
    print('Post-test after positive FAST at 20% pre-test:', round(post_test_probability(.2, 37.5), 3))
    print('Buderer, sens 0.90 +/- 0.05, prevalence 20%:', buderer_sample_size(.9, .05, .2))
