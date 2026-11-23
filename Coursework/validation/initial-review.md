# Initial report review — 9 November 2026

**Readiness: incomplete.** This is a source-text and static-code review of the
current draft, with PDF text extraction. It is not a full numerical reproduction,
visual figure review or certification of every sentence. Report answers and
experiment scripts were not modified. No training/test evaluation was run.

## Priority findings

### High: Q2(d) changes the wrong seed

`report/questions/q2.tex`, answer (d), says “This demonstrates that initialisation
can affect model performance”. But `exercise2d.py:19–20` passes `seed=1` to
`fit.split`, and line 29 does not change the training seed. `fit.py:85–86` defaults
training initialisation to 0. The baseline `exercise2.py` uses split seed 0.
The comparison changes training/validation membership, not initial weights.
The claimed causal explanation is unsupported, and the experiment does not meet
Exercise 2(d), brief p.4.

Proposed fix for the experiment: keep the original split (seed 0) and pass
`seed=1` to `fit.train`. Generate the comparison in an authorised rerun, then
replace the Q2(d) numbers, caption and interpretation with those results. Do not
reuse the current 0.600-to-0.250 comparison as evidence about initialisation.
A cautious eventual sentence is: “With the split held fixed, changing the
initialisation seed changed [measured result]; the preferred H [did/did not]
change.” Fill brackets only from the corrected experiment.

### High for submission: Q5–Q8 are unfinished

All Q5–Q7 answers and Q8 sections contain placeholders. Q7's requested optimiser
plot and per-run threshold results are not present. This is a normal draft state,
but the whole report cannot be assessed as complete. See requirements.json for
all lettered questions and deliverables (brief pp.6–9).

### Medium: qualify the capacity argument at H=0

Q1(c) correctly distinguishes minimum achievable loss from the optimiser's
attained loss. Its zero-output-weight construction is valid when adding units
to a positive-width sigmoid network. H=0 is implemented as a separate affine
model (`fit.py`, `make_net`), so the construction does not literally prove the
H=0-to-H=1 case over all real inputs. Keep the good optimisation explanation
and qualify the construction “Among the networks with H >= 1…”.
Source: brief pp.2–3; Week 04 pp.1–7,17–21; Week 01 pp.15–17.
This qualification is reviewer reasoning, not a quoted theorem from the notes.

### Medium: distinguish expected fresh-data loss from selected validation loss

Q2(c) estimates sigma squared as about 0.2 using 0.191 and already mentions
model error and sampling variability. Improve it by mentioning selection effects:
choosing the minimum among candidates favours lucky validation scores (brief p.5).
The noise-floor lower bound concerns expected error on independent new noise;
it does not bound every finite observed validation score, or make the selected
minimum an unbiased noise-variance estimator (brief pp.2,4–5).

Suggested paraphrase: “The minimum validation MSE suggests a rough noise-floor
estimate of about 0.2, but model error, finite-sample variability and selection
of the lowest score make this an imprecise estimate.” The numerical premise
remains unverified without the corresponding saved run values.

### Medium: establish the early-stopping checkpoint and metric timing

Q3(a) says “approximately 10^3 epochs”; `exercise3c.py:30` hardcodes 1000. A rough
plot-based epoch is compatible with the wording of Q3(a), so this is not proof
of an incorrect result. However, no saved history establishes that it is the
minimum-validation checkpoint. For a precise claim, use the history's argmin
plus one, then record the checkpoint and matching MSE values. For an approximate
comparison, keep the wording explicitly approximate.

`fit.py:108–115` records training loss from before the update and validation
loss after it. A training history entry and validation history entry at the same
index therefore describe adjacent parameter states. For a same-checkpoint loss
pair, evaluate `fit.mse` on that model. Do not silently equate the last training
history value with the returned model's final MSE.

## Claim and requirement coverage

Locations below refer to `Coursework/report/questions/qN.tex`, answer labels.
“Present” refers to content coverage, not factual certification.

| Claim/part | Assessment | Evidence / remaining work |
| --- | --- | --- |
| Q1(a): H=0 affine; H=1 limited flexibility; 0.714/0.493 | Theory supported; numbers internally corroborated; shape unverified | Brief p.2, make_net; q1.pdf text labels agree. Curve geometry and reproduction unchecked. |
| Q1(b): 0.097 to 0.075; noise fitting around x=0 to 0.8 | Numbers internally corroborated; causal/visual interpretation unverified | q1.pdf labels agree; inspect actual oscillations and qualify as suggested overfitting rather than known noise labels. |
| Q1(c): zero-weight nesting and H=100 loss 0.091 | Needs H>=1 qualification; optimisation distinction supported | q1.pdf agrees on 0.091 > 0.075; Week 04 pp.17–21 supports local/global distinction. |
| Q1(d): cannot choose generalisation from training MSE alone | Supported conceptual answer | Brief pp.3–4; Week 02 pp.4–5. H=20 lowest among displayed Q1 losses is internally consistent. |
| Q2(a): curve minimum H=3; large-H overfit | Present; observed shape/minimum unverified | Code has required H sweep/log display, but PDF text does not contain curve values. |
| Q2(a): display H=0 at 0.5 because log(0) undefined | Supported | Brief p.4 and exercise2.py plot_sizes/xscale/xticks. |
| Q2(b): 0.191 vs 0.232 and ambiguous H choice | Present; numerical and uncertainty claims unverified | Need saved results; no significance claim should be inferred from small validation size alone. |
| Q2(c): noise floor and approx 0.2 | Needs qualification | Expected-versus-selected distinction above; model/sampling caveats already present. |
| Q2(d): change attributed to initialisation | Incorrect experimental attribution | Script changes split, leaves train seed at default. Correct and rerun before interpreting. |
| Q3(a): best near 1000, train/val near 0.05/0.16, final near 0.011/0.30 | Present; numerical claims unverified | No saved history values; plot text cannot establish coordinates. |
| Q3(b): early stopping limits noise fitting, smaller H changes capacity | Supported conceptual comparison | Brief pp.4–5; the architecture/training-time distinction is appropriately stated. |
| Q3(c): smoother early fit and lower validation error | Present; geometry/numbers unverified | Code uses 1000 versus 20000 epochs; actual selected checkpoint needs evidence. |
| Q4 table and requested curves | Structurally present; run values unverified | Five lambdas and both losses listed; code config and PDF legend cover 0,0.001,0.1. |
| Q4(a): unregularised overfit and strong-decay underfit | Plausible interpretation, empirical support unverified | Table supports reported loss gap internally; inspect curves and reproduce saved values. |
| Q4(b): 0.153 < 0.191 and approx 0.16 | Arithmetic supported; empirical accuracy unverified | Comparison agrees with numbers in Q2–Q4; “best in these experiments” is appropriately scoped. |
| Q5(a–c) | Missing | Placeholders; final frozen choice and three losses required. |
| Q6(a–d) | Missing | Placeholders; fresh-data diagnostic and limits required. |
| Q7(a–c) | Missing | Placeholders; six optimiser curves and threshold epochs required. |
| Q8 question/design/results/conclusion | Missing | Placeholder headings only; originality cannot yet be assessed. |

The approximate final H=20 validation value in Q3 (0.30) and Q4's 0.290 should
be traced to the same configuration before treating the discrepancy as an error.
Approximate plot reading, rounding and metric timing must be distinguished.

## Useful teaching connections

- Q1(c): Week 01 p.16 separates minimum value from argmin; Week 04 pp.17–21
  supports explaining why a training run need not reach the best available fit.
- Q1(d)/Q2: Week 02 pp.4–5 supports the empirical-loss/generalisation distinction.
  Link that principle to the observed curves, rather than repeating a definition.
- Q7: Week 02 pp.22–25 supplies gradient-descent and learning-rate reasoning;
  Week 05 pp.1–11 supplies chain-rule/backpropagation mechanics. Adam's
  introduction is in the brief p.3, not assumed to be in the weekly notes.
- Week 03's classification losses are not a suitable substitute for regression
  MSE. Do not add them solely to make the report cite all five weeks.

See concepts.md for page-grounded proposed wording and assumptions.

## Verification limits and next evidence

Verified: template completeness scan; direct seed-call AST checks; static code
configuration; text extracted from the brief, notes and figures; internal
arithmetic and selected conceptual explanations. The CLI's regression tests
are tests of the validator, not tests that certify the student's experiments.

Unverified: all experimental reproduction, exact plotted optima, curve geometry,
figure readability, complete claim-by-claim mathematical verification, originality,
final single-file code packaging, final compiled report freshness and layout.

The existing report PDF has seven pages in text extraction, with Exercise 8 on
page 7. Thus that snapshot uses six pages for Q1–7 and one for Q8, but later
answers are missing and compilation freshness is unverified. Page compliance
must be reassessed once answers are filled in; there is already little room in
the Q1–7 allocation. This is not a visual layout approval.

Supply saved per-run MSE/history records with split and initialisation seeds,
model settings and metric timing to resolve numerical uncertainty. Keep test
selection frozen; routine validation should not run new model selection.

## Reviewed snapshot hashes

- `Coursework/report/report.tex`: `6dc48d9a4a7a392644dccf4d5fe84cac536eddee8f06f9ed2dc31f79e044fe6a`
- `Coursework/report/questions/q1.tex`: `f7b6d07fd7a70c85a375f8bf8048ab2ff0c5d130e105f4d8e354d50b2e185544`
- `Coursework/report/questions/q2.tex`: `1c9286635b594b28cba42febeac899f9bf3c62daa08857f62be65bc296f2810e`
- `Coursework/report/questions/q3.tex`: `2cb1ba9f9e681af455e2d87050e7e82996dfe5a9e1d1f5fc64ac640fed52c75b`
- `Coursework/report/questions/q4.tex`: `d31ac4c1c3a067c2b2c35bfc15f84b5ab39b9f3bb45471730914ab1dbdfb5dec`
- `Coursework/report/questions/q5.tex`: `e77b051adb081d44f8ca34dbe3bed3cdc4e08f6b203025720062fd9f8f36a739`
- `Coursework/report/questions/q6.tex`: `6c6a23d5adac59f3e95b7de6acf85b6df706e50c25eb2e337b324a9ffd2c0744`
- `Coursework/report/questions/q7.tex`: `4f3e0cc3354f420745c9837cf394c88a38c3d5b6dbce77a40ca049f1d91c1159`
- `Coursework/report/questions/q8.tex`: `6cc8063dc55db1f7fcbd76dc6a353bceaa729bebd701d9770185d11a467a68c8`
- `Coursework/fit.py`: `f14547b6cb4f3fd711c9ab901d4915b57a428768d3fe6db4a18bef7a0504e6fc`
- `Coursework/exercise1.py`: `0737ea6eb4e141832de0b81cc3c95f2402a020a6d7c57f1c45b750a32647c730`
- `Coursework/exercise2.py`: `f4b7856c178959a05bca9abe6e961d5bc7c0ca1e4516ac7c2e4e0341268e29ec`
- `Coursework/exercise2d.py`: `dd25908a472922ea042cacf64a09583d55ed04deefbb142219e0bcc355e2eee8`
- `Coursework/exercise3.py`: `caffec9938c8c84520e3971176bbec7a428c5c8de9a066361b1ca0591fb86409`
- `Coursework/exercise3c.py`: `51569c46ea0cc86f9186745dc358aaec736eceb175b5e20092755f8a89fb8c1f`
- `Coursework/exercise4.py`: `69fbc5fa39888fdd67e0ac364fa30727933355c1f36701d536fa0e9a42edd0de`
- `Coursework/coursework.pdf`: `9d0ad7199bbea930dea86198a61fc6f00aad8ff5bdb7f9e53f6773c534bc5dc9`
- `Coursework/report/report.pdf`: `aab9069e9d0074c8f11d4aa9c343581ce12dc28f10a595c7bf6cd657a9042dc7`
- `Week_01/Notes/Week_01 - Mathematical preliminaries.pdf`: `733ac990ae8a0eca669c2122c286bcf24ee35f9e70479dbbbb17babc4d90faee`
- `Week_02/Notes/Week_02 - Linear Regression.pdf`: `277e574ac40087423bb5cbe2e108d6eca7a184421a66f14bb58aa22225333c61`
- `Week_03/Notes/Week_03 - Linear Classification.pdf`: `8dddb7f089d9b91c4c57a35d27bdfe851184bfd47d66ac15349c780fe69a58d9`
- `Week_04/Notes/Week_04 - Neural Networks.pdf`: `aa92bd89907af8dfd1a197b2de21e7262bd7292c30445185e518135856891d4d`
- `Week_05/Notes/Week_05 - Backpropagation.pdf`: `0648aba5f96354089682609c0803f956315e3727cc8b151ab8946880dc999449`
- `Coursework/report/figures/q1.pdf`: `196480ed021cc1b73ed753990fa60a3aa0d21b44d269e4dedc308426b2197b1a`
- `Coursework/report/figures/q2.pdf`: `cb7de29ecdd9c9590ab360d06f8989cbd54f6e2177311c38fa0e9e849dfba43b`
- `Coursework/report/figures/q2d.pdf`: `ef7c8cb62b29c526e08289b9b0701e8bb6f045e61918bce973c0656d3252d0b0`
- `Coursework/report/figures/q3.pdf`: `8a28edd4b62b6c5dd3c3c016ac2faa2ef3a6374f51d0def13399bad9cd06d303`
- `Coursework/report/figures/q3c.pdf`: `1c10f6a1eae2007e1c27398b0204bbd48bc6335052c84620540fa79db0e3d0bd`
- `Coursework/report/figures/q4.pdf`: `ba8a4709d75137b30a954bcd2da09d32d1706dd0b3491ef3e31be06b03191f33`
