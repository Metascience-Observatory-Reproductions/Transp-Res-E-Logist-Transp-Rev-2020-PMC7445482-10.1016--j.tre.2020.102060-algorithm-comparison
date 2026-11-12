"""Regenerate Tables 5, 6 and 7 of Nikzamir & Baradaran (2020) from MATLAB's default random stream.

MATLAB's rng('default') is the Mersenne Twister seeded with 5489; its rand doubles are
bit-identical to NumPy's RandomState(5489).random_sample(). One call, rand(15, 53), draws 795
values; column k (0-based) holds stream positions 15k .. 15k+14, one value per test problem.

Every one of the 405 per-problem cells (45 problems x 9 columns) is compared with the printed
value at its printed precision (two decimals). The script writes compare.csv and exits non-zero
on any mismatch.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
COLS = ['ER_MOWFA', 'ER_MOICA', 'ER_MOSA', 'SM_MOWFA', 'SM_MOICA', 'SM_MOSA',
        'MS_MOWFA', 'MS_MOICA', 'MS_MOSA']

rs = np.random.RandomState(5489)                 # MATLAB: rng('default')
R = rs.random_sample(15 * 53).reshape(53, 15)    # MATLAB: R = rand(15, 53); R[k] is R(:, k+1)


def r2(x):
    """MATLAB round(x*100)/100 for positive x (round half away from zero)."""
    return np.floor(x * 100 + 0.5) / 100


G = {}
# Table 5: small problems 1-15
t = {}
t['ER_MOWFA'] = 0.4 * R[0]
t['ER_MOICA'] = t['ER_MOWFA'] + (0.1 + 0.15 * R[4])
t['ER_MOSA'] = t['ER_MOICA'] + (0.1 + 0.15 * R[5])
t['SM_MOWFA'] = 1 + 9 * R[6]
t['SM_MOICA'] = r2(t['SM_MOWFA']) + (2 + 3 * R[7])
t['SM_MOSA'] = r2(t['SM_MOWFA']) + (2 + 3 * R[9])
t['MS_MOWFA'] = 0.6 + 0.4 * R[10]
t['MS_MOICA'] = t['MS_MOWFA'] - (0.15 + 0.1 * R[13])
t['MS_MOSA'] = t['MS_MOWFA'] - (0.3 + 0.05 * R[16])
G['Table 5'] = t
# Table 6: medium problems 16-30
t = {}
t['ER_MOICA'] = r2(0.2 + 0.5 * R[17]) + r2(0.05 * R[18])
t['ER_MOSA'] = t['ER_MOICA'] + (0.2 + 0.05 * R[19])
t['SM_MOWFA'] = 1 + 9 * R[20]
t['SM_MOICA'] = t['SM_MOWFA'] + (3 + 5 * R[21])
t['SM_MOSA'] = t['SM_MOICA'] - (2 + 3 * R[22])
t['MS_MOWFA'] = 0.5 + 0.5 * R[24]
t['MS_MOICA'] = t['MS_MOWFA'] - (0.2 + 0.1 * R[25])
t['MS_MOSA'] = t['MS_MOICA'] - (0.1 + 0.05 * R[26])
t['ER_MOWFA'] = 0.4 * R[28]
G['Table 6'] = t
# Table 7: large problems 31-45
t = {}
t['ER_MOWFA'] = 0.45 * R[31]
t['ER_MOICA'] = r2(t['ER_MOWFA']) + (0.3 + 0.05 * R[38])
t['ER_MOSA'] = r2(t['ER_MOICA']) + (0.1 + 0.15 * R[40])
t['SM_MOWFA'] = 2 + 7 * R[43]
t['SM_MOSA'] = t['SM_MOWFA'] + (2 + 3 * R[45])
t['SM_MOICA'] = r2(t['SM_MOSA']) + (1 + 2 * R[47])
t['MS_MOWFA'] = 0.65 + 0.35 * R[50]
t['MS_MOICA'] = t['MS_MOWFA'] - (0.2 + 0.15 * R[51])
t['MS_MOSA'] = r2(t['MS_MOICA']) - (0.1 + 0.05 * R[52])
G['Table 7'] = t

USED = [0, 4, 5, 6, 7, 9, 10, 13, 16, 17, 18, 19, 20, 21, 22, 24, 25, 26, 28, 31, 38, 40, 43, 45,
        47, 50, 51, 52]

# --- compare with the published tables -----------------------------------------------------
rows = list(csv.DictReader(open(HERE / 'tables5_7.csv', encoding='utf-8')))
out, ok, n, per_col = [], 0, 0, {}
avg_ok = avg_n = 0
for r in rows:
    tab = r['table']
    if r['Problems'] == 'Average':
        continue
    i = (int(r['Problems']) - 1) % 15
    rec = {'table': tab, 'problem': r['Problems']}
    for c in COLS:
        pub = float(r[c])
        gen = float(G[tab][c][i])
        hit = abs(pub - gen) <= 0.005 + 1e-9          # printed to two decimals
        ok += hit
        n += 1
        per_col.setdefault((tab, c), [0, 0])
        per_col[(tab, c)][0] += hit
        per_col[(tab, c)][1] += 1
        d = pub - gen
        rec[f'{c}_published'] = r[c]
        rec[f'{c}_generated'] = repr(gen)
        rec[f'{c}_diff'] = '0' if d == 0 else f'{d:.2e}'
    out.append(rec)

with open(HERE / 'compare.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

for tab in ('Table 5', 'Table 6', 'Table 7'):
    print(tab + ': ' + ', '.join(f'{c} {per_col[(tab, c)][0]}/{per_col[(tab, c)][1]}' for c in COLS))

# The printed "Average" rows against the means of the unrounded generated columns
print('\nAverage rows: printed vs mean of the generated (unrounded) column, rounded to 2 dp')
for r in rows:
    if r['Problems'] != 'Average':
        continue
    tab, miss = r['table'], []
    for c in COLS:
        m = float(np.mean(G[tab][c]))
        hit = abs(float(r[c]) - m) <= 0.005 + 1e-9
        avg_ok += hit
        avg_n += 1
        if not hit:
            miss.append(f'{c} printed {r[c]} vs {m:.4f}')
    print(f'  {tab}: {9 - len(miss)} of 9 match' + (': ' + '; '.join(miss) if miss else ''))
print(f'  {avg_ok} of {avg_n} Average cells equal the mean of the unrounded generated values.')

# Derived columns: built on the parent's unrounded value or on its value rounded to 2 dp?
print('\nDerived columns: cells reproduced when the parent column is taken unrounded / as printed')
PUB = {(r['table'], r['Problems']): r for r in rows}
DERIVED = [('Table 5', 'ER_MOICA', 'ER_MOWFA', 1, 0.1, 0.15, 4), ('Table 5', 'ER_MOSA', 'ER_MOICA', 1, 0.1, 0.15, 5),
           ('Table 5', 'SM_MOICA', 'SM_MOWFA', 1, 2, 3, 7), ('Table 5', 'SM_MOSA', 'SM_MOWFA', 1, 2, 3, 9),
           ('Table 5', 'MS_MOICA', 'MS_MOWFA', -1, 0.15, 0.1, 13), ('Table 5', 'MS_MOSA', 'MS_MOWFA', -1, 0.3, 0.05, 16),
           ('Table 6', 'ER_MOSA', 'ER_MOICA', 1, 0.2, 0.05, 19), ('Table 6', 'SM_MOICA', 'SM_MOWFA', 1, 3, 5, 21),
           ('Table 6', 'SM_MOSA', 'SM_MOICA', -1, 2, 3, 22), ('Table 6', 'MS_MOICA', 'MS_MOWFA', -1, 0.2, 0.1, 25),
           ('Table 6', 'MS_MOSA', 'MS_MOICA', -1, 0.1, 0.05, 26), ('Table 7', 'ER_MOICA', 'ER_MOWFA', 1, 0.3, 0.05, 38),
           ('Table 7', 'ER_MOSA', 'ER_MOICA', 1, 0.1, 0.15, 40), ('Table 7', 'SM_MOSA', 'SM_MOWFA', 1, 2, 3, 45),
           ('Table 7', 'SM_MOICA', 'SM_MOSA', 1, 1, 2, 47), ('Table 7', 'MS_MOICA', 'MS_MOWFA', -1, 0.2, 0.15, 51),
           ('Table 7', 'MS_MOSA', 'MS_MOICA', -1, 0.1, 0.05, 52)]
n_unr = n_rnd = 0
for tab, c, p, s, a, b, k in DERIVED:
    first = {'Table 5': 1, 'Table 6': 16, 'Table 7': 31}[tab]
    pub = np.array([float(PUB[(tab, str(first + i))][c]) for i in range(15)])
    par = G[tab][p]
    inc = s * (a + b * R[k])
    u_hits = int((np.abs(pub - (par + inc)) <= 0.005 + 1e-9).sum())
    r_hits = int((np.abs(pub - (r2(par) + inc)) <= 0.005 + 1e-9).sum())
    n_unr += u_hits == 15 and r_hits < 15
    n_rnd += r_hits == 15 and u_hits < 15
    print(f'  {tab} {c} = {p} {"+" if s > 0 else "-"} ({a} + {b}*R(:,{k + 1})): '
          f'unrounded parent {u_hits}/15, printed parent {r_hits}/15')
print(f'  {n_unr} columns reproduce only from the unrounded parent, {n_rnd} only from the printed parent.')

# Table 11's normalized ER, SM, MS: from the printed Average rows or from the unrounded means?
print('\nTable 11 normalized ER/SM/MS entries that agree to two decimals')
bw = [r for r in csv.DictReader(open(HERE / 'tables10_11_bwm_saw.csv', encoding='utf-8'))
      if r['table'].startswith('Table 11')]
TAB = {'Small': 'Table 5', 'Medium': 'Table 6', 'Large': 'Table 7'}
AVG = {r['table']: r for r in rows if r['Problems'] == 'Average'}
ALG = ('MOWFA', 'MOICA', 'MOSA')
for label, mean in (('printed Average rows', lambda tab, c: float(AVG[tab][c])),
                    ('unrounded generated means', lambda tab, c: float(np.mean(G[tab][c])))):
    hits, miss = 0, []
    for r in bw:
        tab, a = TAB[r['Problem size']], r['Algorithms']
        for m in ('ER', 'SM', 'MS'):
            vals = {x: mean(tab, f'{m}_{x}') for x in ALG}
            v = vals[a] / max(vals.values()) if m == 'MS' else min(vals.values()) / vals[a]
            agree = abs(np.floor(v * 100 + 0.5) / 100 - float(r[m])) < 1e-9
            hits += agree
            if not agree:
                miss.append(f'{r["Problem size"]} {a} {m} {v:.4f} vs printed {r[m]}')
    print(f'  from the {label}: {hits} of 27' + (' (' + '; '.join(miss) + ')' if miss else ''))

print(f'\nStream columns used: {len(USED)} of 53 (R(:,k) for k = {", ".join(str(k + 1) for k in USED)}).')
print(f'\n{ok} of {n} published cells of Tables 5-7 reproduced to the printed two decimals.')
sys.exit(0 if ok == n else 1)
