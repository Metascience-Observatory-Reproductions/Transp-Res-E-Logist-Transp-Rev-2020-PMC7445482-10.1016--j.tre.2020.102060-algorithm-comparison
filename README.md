# Reproducing data in "A healthcare logistic network considering stochastic emission of contamination: Bi-objective model and solution algorithm" with a random number generator

## Summary

- All 405 per-problem values of Tables 5, 6 and 7 (45 test problems × 9 columns: the ER, SM and MS
  metrics for the MOWFA, MOICA and MOSA algorithms) equal, to the printed two decimals, values
  computed from one run of MATLAB's default random stream (`rng('default')`, `rand(15,53)`).
- Almost every column is either a uniform draw (for example SM of the MOWFA, `1 + 9*rand`) or another
  column of the same table plus or minus a uniform draw (for example SM of the MOICA = SM of the
  MOWFA + `2 + 3*rand`).
- The paper presents these values as computational results: "Each algorithm has been run for
  ten times and the average of the obtained values have been reported in these tables." It does
  not say that any value was simulated.
- All 27 printed "Average" cells equal the means of the unrounded generated columns, including
  the two that do not equal the means of the printed values.

## Paper

Mohammad Nikzamir, Vahid Baradaran. "A healthcare logistic network considering stochastic
emission of contamination: Bi-objective model and solution algorithm." *Transportation Research
Part E: Logistics and Transportation Review* 142 (2020), article 102060.
[doi:10.1016/j.tre.2020.102060](https://doi.org/10.1016/j.tre.2020.102060) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC7445482).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Tables

The paper proposes a multi-objective water-flow-like algorithm (MOWFA) for a healthcare-waste
location-routing problem and compares it with two other metaheuristics, MOICA and MOSA, on "45
test problems with different sizes" (Section 6.1): problems 1–15 are small (Table 5), 16–30
medium (Table 6) and 31–45 large (Table 7). The algorithms were coded in MATLAB: "We used the
MATLAB software (R2015b) to code the algorithms" (Section 6).

Each table reports, per problem and algorithm, three performance metrics defined in Section 6.3:
the error ratio (ER, Section 6.3.2), the spacing metric (SM, Section 6.3.3) and the maximum
spread (MS, Section 6.3.4). The captions read "Comparison of algorithms in terms of ER, SM, and
MS metrics for small size problems" (and "medium", "large"). Section 6.4 says: "Table 5, Table 6,
Table 7 detail the computational results of the MOWFA, MOICA, and MOSA in terms of the ER, SM,
and MS metrics. Each algorithm has been run for ten times and the average of the obtained values
have been reported in these tables."

The same values feed the 2-sample *t*-tests of Tables 8 and 9 (Section 6.4.1) and the BWM-SAW
ranking of Tables 10 and 11, which places the MOWFA first for every problem size. The article has
no data availability statement and no supplementary files.

## Finding

In a fresh MATLAB session, this reproduces every per-problem cell of Tables 5–7
(`replay.m`; `replay.py` is the same in NumPy):

```matlab
rng('default')                    % MATLAB's startup state: Mersenne Twister, seed 5489
R  = rand(15, 53);                % one column of 15 draws per block, one row per problem
r2 = @(x) round(x*100)/100;       % printed precision: two decimals
% Columns of each table: ER MOWFA, ER MOICA, ER MOSA, SM MOWFA, SM MOICA, SM MOSA, MS MOWFA, MS MOICA, MS MOSA
T5 = zeros(15, 9); T6 = zeros(15, 9); T7 = zeros(15, 9);

% Table 5 (problems 1-15)
T5(:,1) = 0.4*R(:,1);                           % ER of the MOWFA
T5(:,2) = T5(:,1) + (0.1 + 0.15*R(:,5));        % ER of the MOICA
T5(:,3) = T5(:,2) + (0.1 + 0.15*R(:,6));        % ER of the MOSA
T5(:,4) = 1 + 9*R(:,7);                         % SM of the MOWFA
T5(:,5) = r2(T5(:,4)) + (2 + 3*R(:,8));         % SM of the MOICA
T5(:,6) = r2(T5(:,4)) + (2 + 3*R(:,10));        % SM of the MOSA
T5(:,7) = 0.6 + 0.4*R(:,11);                    % MS of the MOWFA
T5(:,8) = T5(:,7) - (0.15 + 0.1*R(:,14));       % MS of the MOICA
T5(:,9) = T5(:,7) - (0.3 + 0.05*R(:,17));       % MS of the MOSA

% Table 6 (problems 16-30)
T6(:,2) = r2(0.2 + 0.5*R(:,18)) + r2(0.05*R(:,19));   % ER of the MOICA
T6(:,3) = T6(:,2) + (0.2 + 0.05*R(:,20));       % ER of the MOSA
T6(:,4) = 1 + 9*R(:,21);                        % SM of the MOWFA
T6(:,5) = T6(:,4) + (3 + 5*R(:,22));            % SM of the MOICA
T6(:,6) = T6(:,5) - (2 + 3*R(:,23));            % SM of the MOSA
T6(:,7) = 0.5 + 0.5*R(:,25);                    % MS of the MOWFA
T6(:,8) = T6(:,7) - (0.2 + 0.1*R(:,26));        % MS of the MOICA
T6(:,9) = T6(:,8) - (0.1 + 0.05*R(:,27));       % MS of the MOSA
T6(:,1) = 0.4*R(:,29);                          % ER of the MOWFA (drawn last)

% Table 7 (problems 31-45)
T7(:,1) = 0.45*R(:,32);                         % ER of the MOWFA
T7(:,2) = r2(T7(:,1)) + (0.3 + 0.05*R(:,39));   % ER of the MOICA
T7(:,3) = r2(T7(:,2)) + (0.1 + 0.15*R(:,41));   % ER of the MOSA
T7(:,4) = 2 + 7*R(:,44);                        % SM of the MOWFA
T7(:,6) = T7(:,4) + (2 + 3*R(:,46));            % SM of the MOSA
T7(:,5) = r2(T7(:,6)) + (1 + 2*R(:,48));        % SM of the MOICA
T7(:,7) = 0.65 + 0.35*R(:,51);                  % MS of the MOWFA
T7(:,8) = T7(:,7) - (0.2 + 0.15*R(:,52));       % MS of the MOICA
T7(:,9) = r2(T7(:,8)) - (0.1 + 0.05*R(:,53));   % MS of the MOSA

disp(r2([T5; T6; T7]))            % Tables 5-7, problems 1-45, the nine columns in the order above
```

- **Ranges.** The MOWFA columns are uniform draws: ER on [0, 0.4) (Tables 5–6) or [0, 0.45)
  (Table 7); SM on [1, 10) or [2, 9); MS on [0.6, 1), [0.5, 1) or [0.65, 1). The other two
  algorithms' columns add or subtract a uniform increment, so the MOWFA comes out ahead in
  almost every problem.
- **One stream.** All 28 blocks come from one call to `rand(15,53)`: block *k* is stream positions
  15(*k*−1) to 15*k*−1. The three blocks the screen reported (SM of the MOWFA, positions 90–104,
  300–314 and 645–659) are columns 7, 21 and 44 of that matrix.
- **Derived columns.** 10 derived columns reproduce only when the parent column is taken
  unrounded, and 6 only when it is taken rounded to two decimals, as printed (`replay.py` prints
  the count for both choices). One more, ER of the MOICA in Table 6, is the sum of two rounded
  draws, `r2(0.2 + 0.5*R(:,18)) + r2(0.05*R(:,19))`; ER of the MOSA in Table 6 is built on it.
- **The text.** Section 6.4 describes the values as averages of ten runs per algorithm and
  problem. The article does not say that any value in Tables 5–7 was simulated or illustrative.

`python replay.py` compares all 405 cells and ends with:

```
405 of 405 published cells of Tables 5-7 reproduced to the printed two decimals.
```

`octave --no-gui --quiet replay.m` prints
`405 of 405 published cells of Tables 5-7 reproduced in MATLAB/Octave.`

## Published vs generated values

The first two and last problems of each table, for five of the nine columns ("pub." published,
"gen." generated by the recipe above and rounded to two decimals). `compare.csv` has all 405 cells, with the
unrounded generated value and the difference.

<table>
  <thead>
    <tr>
      <th rowspan="2">Table</th>
      <th rowspan="2">Problem</th>
      <th colspan="2">ER MOWFA</th>
      <th colspan="2">ER MOICA</th>
      <th colspan="2">SM MOWFA</th>
      <th colspan="2">SM MOICA</th>
      <th colspan="2">MS MOWFA</th>
    </tr>
    <tr>
      <th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th>
    </tr>
  </thead>
  <tbody>
    <tr><td>5</td><td align="center">1</td><td align="right">0.33</td><td align="right">0.33</td><td align="right">0.54</td><td align="right">0.54</td><td align="right">1.68</td><td align="right">1.68</td><td align="right">5.49</td><td align="right">5.49</td><td align="right">0.77</td><td align="right">0.77</td></tr>
    <tr><td>5</td><td align="center">2</td><td align="right">0.36</td><td align="right">0.36</td><td align="right">0.50</td><td align="right">0.50</td><td align="right">1.49</td><td align="right">1.49</td><td align="right">4.28</td><td align="right">4.28</td><td align="right">0.62</td><td align="right">0.62</td></tr>
    <tr><td colspan="12" align="center">…</td></tr>
    <tr><td>5</td><td align="center">15</td><td align="right">0.32</td><td align="right">0.32</td><td align="right">0.56</td><td align="right">0.56</td><td align="right">2.49</td><td align="right">2.49</td><td align="right">5.82</td><td align="right">5.82</td><td align="right">0.64</td><td align="right">0.64</td></tr>
    <tr><td>6</td><td align="center">16</td><td align="right">0.31</td><td align="right">0.31</td><td align="right">0.52</td><td align="right">0.52</td><td align="right">1.54</td><td align="right">1.54</td><td align="right">6.81</td><td align="right">6.81</td><td align="right">0.52</td><td align="right">0.52</td></tr>
    <tr><td>6</td><td align="center">17</td><td align="right">0.17</td><td align="right">0.17</td><td align="right">0.57</td><td align="right">0.57</td><td align="right">7.14</td><td align="right">7.14</td><td align="right">12.30</td><td align="right">12.30</td><td align="right">0.78</td><td align="right">0.78</td></tr>
    <tr><td colspan="12" align="center">…</td></tr>
    <tr><td>6</td><td align="center">30</td><td align="right">0.10</td><td align="right">0.10</td><td align="right">0.61</td><td align="right">0.61</td><td align="right">8.20</td><td align="right">8.20</td><td align="right">14.34</td><td align="right">14.34</td><td align="right">0.74</td><td align="right">0.74</td></tr>
    <tr><td>7</td><td align="center">31</td><td align="right">0.27</td><td align="right">0.27</td><td align="right">0.61</td><td align="right">0.61</td><td align="right">2.35</td><td align="right">2.35</td><td align="right">7.56</td><td align="right">7.56</td><td align="right">0.81</td><td align="right">0.81</td></tr>
    <tr><td>7</td><td align="center">32</td><td align="right">0.09</td><td align="right">0.09</td><td align="right">0.44</td><td align="right">0.44</td><td align="right">5.43</td><td align="right">5.43</td><td align="right">11.48</td><td align="right">11.48</td><td align="right">0.69</td><td align="right">0.69</td></tr>
    <tr><td colspan="12" align="center">…</td></tr>
    <tr><td>7</td><td align="center">45</td><td align="right">0.29</td><td align="right">0.29</td><td align="right">0.60</td><td align="right">0.60</td><td align="right">5.12</td><td align="right">5.12</td><td align="right">9.51</td><td align="right">9.51</td><td align="right">0.97</td><td align="right">0.97</td></tr>
  </tbody>
</table>

## Supporting observations (`python checks.py`, `python replay.py`)

1. **The Average rows.** 25 of the 27 printed Average cells equal the rounded mean of the 15
   printed values. The two that do not are MS of the MOWFA in Table 5 (printed 0.78; mean of the
   printed values 0.7860) and ER of the MOWFA in Table 7 (printed 0.22; mean 0.2147). The means of
   the unrounded generated columns give all 27 printed Average cells (`replay.py`).
2. **The *t*-tests of Tables 8 and 9.** For ER, SM and MS, all 18 printed confidence intervals and
   p-values equal an equal-variance 2-sample *t*-test on the 15 printed per-problem values of
   each algorithm (df 28), with the last digit truncated in 17 of the 18 intervals and rounded in
   the other. The tests therefore treat the 15 test problems, not runs, as the sample.
3. **Fixed gaps between algorithms.** Problem by problem, the gaps stay inside narrow bands. In
   Table 5, MS of the MOWFA exceeds MS of the MOICA by 0.18–0.24 and MS of the MOSA by 0.30–0.35
   in all 15 problems; in Table 7, ER of the MOICA exceeds ER of the MOWFA by 0.31–0.35. MS is
   ordered MOWFA > MOICA > MOSA in all 45 problems, and the MOWFA has the lower SM in 89 and the
   lower ER in 88 of the 90 pairwise comparisons.
4. **The ranking.** 25 of the 27 normalized ER, SM and MS entries of Table 11 follow from the
   printed Average rows (26 of 27 from the unrounded generated means), and 7 of the 9 ultimate
   scores follow from them and the Table 10 weights.

## Not explained

- **25 of the 53 stream blocks** (columns 2–4, 9, 12–13, 15–16, 24, 28, 30–31, 33–38, 40, 42–43,
  45, 47, 49–50 of `R`) are drawn but not used in Tables 5–7. The ATO and ATA computational-time
  metrics are reported only as size averages (Figs. 10 and 11, images) and inside Tables 8–11;
  whether these blocks produced them cannot be checked without per-problem values.
- **The rounding of derived columns.** Why some columns are built on the unrounded parent and
  others on the printed one is not known.
- **Other tables.** No indexed generator reproduces the real-life network results (Table 13, and
  the bounds in Table 14), the waste amounts of Table 12, the site choices of Table 16, the
  Table 11 entries or the Table 8–9 bounds (`rngdetect screen`, 48 sequences, no hits:
  `screen/other_tables.csv` and its JSON output).

## Open checks

- Ask the authors for the per-run outputs behind Tables 5–7 and for the per-problem ATO and ATA
  values.
- A web search found no thesis, preprint or conference version of this work, so no earlier
  version of the tables was compared.
- Figs. 10–14 and 19 (computational times, comparisons with the ε-constraint method and the
  classical WFA, Pareto fronts) were not digitised or compared with the stream.

## Technical notes

- `R = rand(15,53)` fills MATLAB's matrix column by column, so `R(:,k)` holds stream positions
  15(*k*−1) … 15*k*−1 (0-based) of `rng('default')`. In NumPy this is
  `RandomState(5489).random_sample(795).reshape(53, 15)`; Octave reproduces it by loading the
  Mersenne Twister state in `mt19937_seed5489_state.txt`.
- The blocks are used in the order Table 5 (columns 1–17), Table 6 (18–29, with ER of the MOWFA
  last), Table 7 (32–53). Within a table, ER, SM and MS come in that order.
- Rounding uses `round(x*100)/100` in both languages (round half away from zero). `replay.py`
  accepts a cell when |published − generated| ≤ 0.005.

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, 2026-11-08).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the
  values entered the paper.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper presents
as data or results exactly from a standard random-number generator with a well-known seed. The
scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the authors probably used
that language), so you do not need to trust any detection tool: run them and compare the output
with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and
this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
cell it reports as reproduced equals the published value, and any published cell that does not
reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's
output. It does not show how they got there. There can be innocent explanations, such as a
placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
anonymisation. The sections above state what the paper says about the values and what is still
unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table 5, column 'SM / MOWFA' | `np.random.seed(5489)`, then `1 + 9 * np.random.random_sample(105)` | `rng('default')`, then `1 + 9 * rand(105, 1)` | 90–104 | 15 of 15 |
| F2B1 | Table 6, column 'SM / MOWFA' | `np.random.seed(5489)`, then `1 + 9 * np.random.random_sample(315)` | `rng('default')`, then `1 + 9 * rand(315, 1)` | 300–314 | 15 of 15 |
| F3B1 | Table 7, column 'SM / MOWFA' | `np.random.seed(5489)`, then `2 + 7 * np.random.random_sample(660)` | `rng('default')`, then `2 + 7 * rand(660, 1)` | 645–659 | 15 of 15 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | the paper, the values, the generating recipe, checks, what is not explained, status |
| `tables5_7.csv` | Tables 5–7 as printed (45 problems and the Average rows; `ER_MOWFA` is "ER / MOWFA") |
| `tables8_9_ttests.csv`, `tables10_11_bwm_saw.csv` | Tables 8–11 as printed |
| `replay.py` | regenerates Tables 5–7 with NumPy and compares every cell; writes `compare.csv`; exits non-zero on any mismatch |
| `replay.m`, `mt19937_seed5489_state.txt` | the same recipe in MATLAB / GNU Octave |
| `checks.py` | consistency checks that need no generator (Average rows, *t*-tests, Table 11) |
| `compare.csv` | per problem: published, generated (exact) and diff for each of the 9 columns |
| `screen/` | the other tables as screened, and the `rngdetect screen` result (no hits) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated.** None in the article.
