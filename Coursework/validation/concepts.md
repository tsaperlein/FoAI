# Taught concepts and suggested usage

Page numbers below are **PDF pages, starting at 1**, in the five supplied primary
notes. Suggestions are reviewer-written paraphrases, not quotations. A citation
supports the concept, not the student's numerical result. Use only ideas relevant
to the question; the report does not need to mention every week.

| Source and pages | Useful idea | Where it helps | Suggested wording and qualifications |
| --- | --- | --- | --- |
| Week_01/Notes/Week_01 - Mathematical preliminaries.pdf, pp.13–17 (min/argmin p.16) | Gradients, stationary points, minimum value versus minimising parameters | Q1(c), Q3, Q7 | “The minimum achievable loss is a property of the model family; the loss reached by a particular training run also depends on optimisation.” Zero gradient alone does not prove a global minimum. |
| Week_02/Notes/Week_02 - Linear Regression.pdf, pp.1,4–5 | Empirical squared loss and generalisation | Q1(d), Q2, Q5 | “Training MSE measures fit to the observations used for optimisation; it does not directly measure prediction error on new observations.” Support any observed train/validation gap with the actual experiment. |
| Week_02/Notes/Week_02 - Linear Regression.pdf, pp.22–25 | Gradient descent and step size | Q7 | “The learning rate controls the size of gradient updates, affecting progress and stability.” Describe what actually happened; do not assume all large learning rates diverge. |
| Week_03/Notes/Week_03 - Linear Classification.pdf, pp.1–4,11–16 | Classification labels, sigmoid probabilities, decision boundaries and logistic loss | Terminology guard, or a clearly justified Q8 classification extension | This coursework is regression with MSE. A sigmoid hidden unit does not make its final output a class probability. Do not replace MSE with accuracy/logistic loss in baseline answers. |
| Week_04/Notes/Week_04 - Neural Networks.pdf, pp.1–7 | Learned features, affine layers, hidden width and forward pass | Q1(a–c), Q2, Q8 | “Increasing hidden width expands the available learned features.” The zero-output-weight construction for nesting is reviewer reasoning applied to the brief's sigmoid architecture, and applies between positive widths. |
| Week_04/Notes/Week_04 - Neural Networks.pdf, pp.17–21 | Gradient-based fitting, stationary points and local/global minima | Q1(c), Q7 | “A wider model can have a lower achievable objective without this particular optimiser run reaching it.” Do not apply ReLU-specific derivatives to the sigmoid network. |
| Week_05/Notes/Week_05 - Backpropagation.pdf, pp.1–11,20–21 | Chain rule, intermediate derivatives, task loss and dataset gradients | Q7, or Q8 if training mechanics matter | “Backpropagation computes the loss gradients; the optimiser uses those gradients to update the parameters.” This explains mechanics, not convergence or generalisation. |

## Coursework-specific concepts

These come primarily from `Coursework/coursework.pdf`, not necessarily the weekly
notes. Do not pretend that Adam, early stopping or this particular noise-floor
argument were all covered in those notes.

| Brief pages | Concept | Suggested use |
| --- | --- | --- |
| 2–3 | Sigmoid regression, MSE, full-batch Adam/SGD | Distinguish 3H+1 parameters for H>0 from the H=0 affine model's two parameters. Full-batch use of PyTorch SGD is not minibatch stochastic training. |
| 4 | Validation and noise floor | “The lowest observed validation MSE suggests a rough noise-floor estimate, but it includes model error, sampling variability and selection effects.” A fresh-data expectation bound is not a bound on every observed or selected validation score. |
| 5 | Early stopping | “The validation-selected checkpoint limits fitting of training-set noise without changing the architecture.” Keep the minimum-validation weights, or deterministically retrain for that epoch count. |
| 5 | Weight decay | “Penalising weight magnitude favours less extreme fits in this experiment.” Check observed curves; avoid claiming a universal monotonic smoothness guarantee for arbitrary architectures. |
| 5–6 | Selection bias and test data | “Choosing the best of several validation scores can favour a candidate that was lucky on those observations; untouched test data provide a separate estimate.” Test MSE need not exceed validation MSE on every realised split. |
| 6 | Fresh-data diagnostic | “The large fresh sample gives a more precise estimate of error under the same generator, rather than an exact population error.” No inference about all real-world distributions follows. |
| 7 | Optimisation speed versus generalisation | “At the fixed epoch budget, slower optimisation can restrict noise fitting, resembling early stopping.” Apply only if measured curves support it. |

## Assumption checklist for stronger explanations

For each inference, state the relevant condition rather than adding generic caveats:

- Was H changed while split, training budget and initialisation protocol were fixed?
- Were results from separate initialisation seeds confused with separate split seeds?
- Is an optimum theoretical, numerically found, or approximately read from a plot?
- Does “best” mean best validation score among tested candidates, or an unsupported
  claim of best population performance?
- Is a noise-floor statement about a fixed model on independent new observations,
  or about a minimum selected using those same observations?
- Is a small difference practically visible but statistically unquantified?
- Does the explanation connect observed behaviour to fitting signal versus noise,
  instead of merely labelling a curve “overfitting”?

Exact equation transcription requires inspecting the original PDF: extraction can
flatten superscripts, sums and subscripts. None of these suggested sentences
supplies missing measurements.
