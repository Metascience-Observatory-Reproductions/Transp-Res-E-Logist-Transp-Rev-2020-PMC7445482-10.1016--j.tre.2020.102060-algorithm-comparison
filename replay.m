% Regenerate Tables 5, 6 and 7 of Nikzamir & Baradaran (2020) in a fresh MATLAB session.
% Runs in MATLAB and in GNU Octave (Octave loads MATLAB's default Mersenne Twister state,
% seed 5489, from mt19937_seed5489_state.txt). Compares all 405 per-problem cells with
% tables5_7.csv at the printed two decimals.

if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed5489_state.txt'));
else
  rng('default');
end
R = rand(15, 53);                 % 795 draws; R(:,k) = stream positions 15(k-1) .. 15k-1
r2 = @(x) round(x * 100) / 100;

% Columns: ER MOWFA, ER MOICA, ER MOSA, SM MOWFA, SM MOICA, SM MOSA, MS MOWFA, MS MOICA, MS MOSA
T5 = zeros(15, 9); T6 = zeros(15, 9); T7 = zeros(15, 9);

% Table 5: small problems 1-15
T5(:,1) = 0.4 * R(:,1);
T5(:,2) = T5(:,1) + (0.1 + 0.15 * R(:,5));
T5(:,3) = T5(:,2) + (0.1 + 0.15 * R(:,6));
T5(:,4) = 1 + 9 * R(:,7);
T5(:,5) = r2(T5(:,4)) + (2 + 3 * R(:,8));
T5(:,6) = r2(T5(:,4)) + (2 + 3 * R(:,10));
T5(:,7) = 0.6 + 0.4 * R(:,11);
T5(:,8) = T5(:,7) - (0.15 + 0.1 * R(:,14));
T5(:,9) = T5(:,7) - (0.3 + 0.05 * R(:,17));

% Table 6: medium problems 16-30
T6(:,2) = r2(0.2 + 0.5 * R(:,18)) + r2(0.05 * R(:,19));
T6(:,3) = T6(:,2) + (0.2 + 0.05 * R(:,20));
T6(:,4) = 1 + 9 * R(:,21);
T6(:,5) = T6(:,4) + (3 + 5 * R(:,22));
T6(:,6) = T6(:,5) - (2 + 3 * R(:,23));
T6(:,7) = 0.5 + 0.5 * R(:,25);
T6(:,8) = T6(:,7) - (0.2 + 0.1 * R(:,26));
T6(:,9) = T6(:,8) - (0.1 + 0.05 * R(:,27));
T6(:,1) = 0.4 * R(:,29);

% Table 7: large problems 31-45
T7(:,1) = 0.45 * R(:,32);
T7(:,2) = r2(T7(:,1)) + (0.3 + 0.05 * R(:,39));
T7(:,3) = r2(T7(:,2)) + (0.1 + 0.15 * R(:,41));
T7(:,4) = 2 + 7 * R(:,44);
T7(:,6) = T7(:,4) + (2 + 3 * R(:,46));
T7(:,5) = r2(T7(:,6)) + (1 + 2 * R(:,48));
T7(:,7) = 0.65 + 0.35 * R(:,51);
T7(:,8) = T7(:,7) - (0.2 + 0.15 * R(:,52));
T7(:,9) = r2(T7(:,8)) - (0.1 + 0.05 * R(:,53));

% Published values (tables5_7.csv; the 'Average' rows are skipped)
fid = fopen('tables5_7.csv', 'r');
fgetl(fid);
C = textscan(fid, '%s %s %f %f %f %f %f %f %f %f %f', 'Delimiter', ',');
fclose(fid);
P = [C{3:11}];
keep = ~strcmp(C{2}, 'Average');
P = P(keep, :);
G = [T5; T6; T7];

hit = abs(P - G) <= 0.005 + 1e-9;
names = {'Table 5', 'Table 6', 'Table 7'};
for t = 1:3
  rows = (t - 1) * 15 + (1:15);
  fprintf('%s: %d of %d cells reproduced\n', names{t}, nnz(hit(rows, :)), numel(hit(rows, :)));
end
fprintf('\n%d of %d published cells of Tables 5-7 reproduced in MATLAB/Octave.\n', nnz(hit), numel(hit));
if nnz(hit) ~= numel(hit)
  exit(1);
end
