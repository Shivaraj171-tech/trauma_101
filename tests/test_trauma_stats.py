"""Tests for tools/trauma_stats.py. Run:  python3 -m pytest tests  (or python3 tests/test_trauma_stats.py)"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'tools'))
import trauma_stats as ts


def close(a, b, tol=1e-3):
    return abs(a - b) <= tol


def test_wilson_known_value():
    lo, hi = ts.wilson_ci(81, 263)  # classic example: 0.308, CI about 0.255-0.366
    assert close(lo, 0.2553, 2e-3) and close(hi, 0.3662, 2e-3)


def test_accuracy_basic():
    r = ts.diagnostic_accuracy(tp=45, fp=3, fn=15, tn=137)
    assert close(r['sensitivity'], 0.75)
    assert close(r['specificity'], 137 / 140)
    assert close(r['lr_positive'], 0.75 / (3 / 140))
    lo, hi = r['sensitivity_ci']
    assert lo < 0.75 < hi


def test_handbook_bayes_example():
    # Handbook ch.12: sens 0.75, spec 0.98, pre-test 20% -> ~90% after positive, ~6% after negative
    lr_pos, lr_neg = 0.75 / 0.02, 0.25 / 0.98
    assert close(ts.post_test_probability(0.2, lr_pos), 0.904, 2e-3)
    assert close(ts.post_test_probability(0.2, lr_neg), 0.060, 2e-3)
    assert close(ts.post_test_probability(0.6, lr_neg), 0.277, 2e-3)


def test_buderer_handbook_example():
    r = ts.buderer_sample_size(0.90, 0.05, 0.20)
    assert r['n_with_condition'] == 139 and r['n_total'] == 695


def test_auroc_and_kappa():
    assert ts.auroc([3, 4, 5], [1, 2, 3]) == (8.5 / 9)
    assert close(ts.cohen_kappa([[20, 5], [10, 15]]), 0.4)


def test_scores():
    assert ts.abc_score(False, 88, 125, True) == 3
    assert close(ts.shock_index(120, 100), 1.2)
    assert ts.tash_score(sbp=95, hb=6.5, fast_fluid=True, fracture_ais=5, hr=130, base_excess=-12, male=True) == 28
    assert ts.tash_score(sbp=130, hb=14, fast_fluid=False, fracture_ais=None, hr=80, base_excess=0, male=False) == 0
    assert ts.mckenney_score(2.2, 1) == 3.2
    assert close(ts.rts(15, 120, 16), 7.8408)
    assert ts.iss({'chest': 4, 'abdomen': 3, 'extremity': 2, 'head': 1}) == 29
    assert ts.iss({'head': 6, 'chest': 2}) == 75


if __name__ == '__main__':
    for name, fn in list(globals().items()):
        if name.startswith('test_'):
            fn(); print('ok', name)
