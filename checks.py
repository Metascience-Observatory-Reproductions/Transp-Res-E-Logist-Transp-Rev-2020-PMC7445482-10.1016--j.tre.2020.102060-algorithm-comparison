"""Consistency checks on Tables 5-11 of Nikzamir & Baradaran (2020) that need no generator.

1. Spread of the gaps between algorithms, problem by problem (Tables 5-7).
2. The "Average" rows against the means of the printed values (Tables 5-7).
3. The 2-sample t-tests of Tables 8-9, recomputed from the 15 printed per-problem values.
4. The normalized decision matrix and ultimate scores of Table 11, from the Average rows and
   the Table 10 weights.
"""

import csv
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
COLS = ['ER_MOWFA', 'ER_MOICA', 'ER_MOSA', 'SM_MOWFA', 'SM_MOICA', 'SM_MOSA',
        'MS_MOWFA', 'MS_MOICA', 'MS_MOSA']
SIZE = {'Table 5': 'Small', 'Table 6': 'Medium', 'Table 7': 'Large'}

rows = list(csv.DictReader(open(HERE / 'tables5_7.csv', encoding='utf-8')))
V = {t: np.array([[float(r[c]) for c in COLS] for r in rows if r['table'] == t and r['Problems'] != 'Average'])
     for t in SIZE}
AVG = {t: {c: float(r[c]) for c in COLS} for r in rows if r['Problems'] == 'Average' for t in [r['table']]}
col = {c: i for i, c in enumerate(COLS)}

print('1. Gaps between algorithms, problem by problem (min .. max over the 15 problems)')
pairs = [('ER_MOICA', 'ER_MOWFA'), ('ER_MOSA', 'ER_MOICA'), ('SM_MOICA', 'SM_MOWFA'), ('SM_MOSA', 'SM_MOWFA'),
         ('SM_MOICA', 'SM_MOSA'), ('MS_MOWFA', 'MS_MOICA'), ('MS_MOWFA', 'MS_MOSA'), ('MS_MOICA', 'MS_MOSA')]
for t in SIZE:
    parts = []
    for a, b in pairs:
        d = V[t][:, col[a]] - V[t][:, col[b]]
        parts.append(f'{a[:2]} {a[3:]}-{b[3:]} {d.min():.2f}..{d.max():.2f}')
    print(f'   {t}: ' + '; '.join(parts))
ms_order = all((V[t][:, 6] > V[t][:, 7]).all() and (V[t][:, 7] > V[t][:, 8]).all() for t in SIZE)
sm_best = sum(int((V[t][:, 3] < V[t][:, 4]).sum() + (V[t][:, 3] < V[t][:, 5]).sum()) for t in SIZE)
er_best = sum(int((V[t][:, 0] < V[t][:, 1]).sum() + (V[t][:, 0] < V[t][:, 2]).sum()) for t in SIZE)
print(f'   MS ordered MOWFA > MOICA > MOSA in all 45 problems: {ms_order}')
print(f'   MOWFA has the lower SM in {sm_best} of 90 pairwise comparisons and the lower ER in {er_best} of 90.')

print('\n2. Average rows vs the mean of the 15 printed values')
n_ok = 0
for t in SIZE:
    miss = []
    for c in COLS:
        m = V[t][:, col[c]].mean()
        ok = abs(round(m + 1e-12, 2) - AVG[t][c]) < 1e-9
        n_ok += ok
        if not ok:
            miss.append(f'{c}: printed {AVG[t][c]:.2f}, mean of printed values {m:.4f}')
    print(f'   {t}: {9 - len(miss)} of 9 agree' + ('; ' + '; '.join(miss) if miss else ''))
print(f'   {n_ok} of 27 Average cells equal the rounded mean of the printed values.')

print('\n3. Tables 8-9: equal-variance 2-sample t-test on the 15 printed values per algorithm (df 28)')
tt = list(csv.DictReader(open(HERE / 'tables8_9_ttests.csv', encoding='utf-8')))
tabs = {v: k for k, v in SIZE.items()}
n_ci = n_ci_tr = n_p = n_rows = n_p_r = n_p_t = 0
p_miss = []
ci_miss = []
for r in tt:
    m = r['Performance measure']
    if m not in ('ER', 'SM', 'MS'):
        continue
    t = tabs[r['Problem size']]
    other = 'MOICA' if 'MOICA' in r['comparison'] else 'MOSA'
    x, y = V[t][:, col[f'{m}_MOWFA']], V[t][:, col[f'{m}_{other}']]
    res = stats.ttest_ind(x, y, equal_var=True)
    ci = res.confidence_interval(0.95)
    lo, hi, p = float(r['Lower bound']), float(r['Upper bound']), float(r['p-Value'])
    rounded = abs(round(ci.low, 2) - lo) < 1e-9 and abs(round(ci.high, 2) - hi) < 1e-9
    trunc = abs(np.trunc(ci.low * 100) / 100 - lo) < 1e-9 and abs(np.trunc(ci.high * 100) / 100 - hi) < 1e-9
    mant = r['p-Value'].lower().split('e')[0].replace('.', '').lstrip('0')
    sig = max(len(mant), 1)                                  # significant digits as printed
    e = int(np.floor(np.log10(res.pvalue))) - (sig - 1)      # exponent of the last printed digit
    p_round = abs(round(res.pvalue / 10.0 ** e) - p / 10.0 ** e) < 1e-6
    p_trunc = abs(np.floor(res.pvalue / 10.0 ** e + 1e-9) - p / 10.0 ** e) < 1e-6
    n_p_r += p_round
    n_p_t += p_trunc
    p_ok = p_round or p_trunc
    if not p_ok:
        p_miss.append(f'{r["table"]} {r["Problem size"]} {m} vs {other}')
    n_rows += 1
    n_ci += rounded
    n_ci_tr += trunc
    if not (rounded or trunc):
        ci_miss.append(f'{r["table"]} {r["Problem size"]} {m} vs {other}')
    n_p += p_ok
    print(f'   {r["table"]} {r["Problem size"]:6s} {m} MOWFA vs {other:5s}: printed [{lo:.2f}, {hi:.2f}] p={r["p-Value"]:10s}'
          f' recomputed [{ci.low:.4f}, {ci.high:.4f}] p={res.pvalue:.3e}')
print(f'   {n_rows} ER/SM/MS rows: both bounds equal the recomputed CI rounded in {n_ci}, truncated in {n_ci_tr}'
      + (f' (neither: {"; ".join(ci_miss)})' if ci_miss else '') + '; '
      f'p-value, at its printed significant digits, equals the recomputed one rounded in {n_p_r}, truncated in {n_p_t}, '
      f'either in {n_p}' + (f' (not: {"; ".join(p_miss)})' if p_miss else '') + '.')

print('\n4. Table 11: normalized ER, SM, MS from the Average rows (cost: min/x for ER, SM; benefit: x/max for MS)')
bw = list(csv.DictReader(open(HERE / 'tables10_11_bwm_saw.csv', encoding='utf-8')))
W = {r['Problem size']: {k: float(r[k]) for k in ('ER', 'SM', 'MS', 'ATO', 'ATA')} for r in bw if r['table'].startswith('Table 10')}
n_ok = n_all = s_ok = 0
for r in bw:
    if not r['table'].startswith('Table 11'):
        continue
    t = tabs[r['Problem size']]
    a = r['Algorithms']
    calc = {}
    for m in ('ER', 'SM'):
        vals = [AVG[t][f'{m}_{x}'] for x in ('MOWFA', 'MOICA', 'MOSA')]
        calc[m] = min(vals) / AVG[t][f'{m}_{a}']
    vals = [AVG[t][f'MS_{x}'] for x in ('MOWFA', 'MOICA', 'MOSA')]
    calc['MS'] = AVG[t][f'MS_{a}'] / max(vals)
    for m in ('ER', 'SM', 'MS'):
        n_all += 1
        n_ok += abs(round(calc[m], 2) - float(r[m])) < 1e-9
    score = sum(W[r['Problem size']][k] * float(r[k]) for k in ('ER', 'SM', 'MS', 'ATO', 'ATA'))
    printed = float(r['Ultimate score'].lstrip('*'))
    s_ok += abs(round(score, 2) - printed) < 1e-9
    print(f'   {r["Problem size"]:6s} {a:5s}: ER {calc["ER"]:.3f} ({r["ER"]}), SM {calc["SM"]:.3f} ({r["SM"]}), '
          f'MS {calc["MS"]:.3f} ({r["MS"]}); score {score:.4f} ({r["Ultimate score"]})')
print(f'   {n_ok} of {n_all} normalized ER/SM/MS entries and {s_ok} of 9 ultimate scores agree to two decimals.')
