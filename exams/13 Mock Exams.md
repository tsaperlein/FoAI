# SEMTM0051 — All 13 mock examinations: detailed study answers

Unofficial practice papers based on the Foundations of AI study guide. All 13 mock papers include the original model answers and mark schemes, followed by expanded study explanations. The concise model answer shows what earns marks; the study explanation teaches the method, not the amount of writing expected in the exam. Open in a Markdown renderer supporting HTML `<details>` and LaTeX mathematics (e.g. GitHub). Answers are closed by default. The original PDF answer collection retains the five graphical ReLU sketches; this Markdown expresses the same sketches in words.

**Format:** Section A: 25 compulsory questions × 2 marks = 50. Section B: answer two of three 10-mark questions = 20. Maximum 70 marks. Use the shared formula sheet below.

## Contents

- [Mock 01](#mock-01)
- [Mock 02](#mock-02)
- [Mock 03](#mock-03)
- [Mock 04](#mock-04)
- [Mock 05](#mock-05)
- [Mock 06](#mock-06)
- [Mock 07](#mock-07)
- [Mock 08](#mock-08)
- [Mock 09](#mock-09)
- [Mock 10](#mock-10)
- [Mock 11](#mock-11)
- [Mock 12](#mock-12)
- [Mock 13](#mock-13)
- [Shared formula sheet](#shared-formula-sheet)

---

## Mock 01

### Section A — Short questions (50 marks)

Answer all 25 questions. Each question is worth 2 marks.

#### Q01 — 2 marks

A least-squares predictor has no input and always predicts $b$. The targets are $(2, 4, 6, 8)$. Find the optimal $b$.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

The optimal constant is the target mean: $b=5$.

**Marking:** 1 for mean, 1 for value.

**Study guide reference:** W2 §3



**Study explanation:**

The same prediction b is used for every target, so $L(b)=\sum_i(b-y_i)^2$. Differentiating gives $L\prime(b)=2\sum_i(b-y_i)=2(4b-20)$. Setting the derivative to zero gives $b=20/4=5$. The coefficient of $b^2$ is positive, so this stationary point is the global minimum, not a maximum. This explains why the mean is optimal for squared loss.

</details>

#### Q02 — 2 marks

For $F(u,v)=2u^2+3uv+v^2$, evaluate the two partial derivatives at $(u,v)=(2,-1)$.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$\partial_u F=4u+3v=5$; $\partial_v F=3u+2v=4$.

**Marking:** 1 each.

**Study guide reference:** W1 §4



**Study explanation:**

When differentiating with respect to u, treat v as constant; the $v^2$ term contributes zero, so $\partial_u F=4u+3v$. When differentiating with respect to v, the $u^2$ term contributes zero, giving $\partial_v F=3u+2v$. Substitute $u=2,v=-1$: the two values are $4(2)+3(-1)=5$ and $3(2)+2(-1)=4$. Collect these in the gradient column in the order u, v.

</details>

#### Q03 — 2 marks

A binary classifier uses score $s=2x-2$ and the course rule $h=1$ only when $s>0$. Find the boundary and the label at $x=0$.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Solve $s=0$, giving $x=1$. The score at the test point is $-2$, so the label is 0.

**Marking:** 1 each.

**Study guide reference:** W3 §1



**Study explanation:**

The boundary occurs when the score changes sign, i.e. $2x-2=0$, giving $x=1$. At the test point substitute $x=0$ to obtain $s=2(0)-2=-2$. The rule is strict: class 1 requires a positive score; negative or zero scores give class 0. Equivalently a zero score has sigmoid probability 0.5 and is assigned class 0 by the course convention.

</details>

#### Q04 — 2 marks

A three-class classifier has logits $(0, 1, 1)$. Find the softmax probabilities to three decimal places.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Exponentiate and normalise by $\sum_j e^{a_j}=6.437$, giving $(0.155,0.422,0.422)$.

**Marking:** 1 for method, 1 for probabilities.

**Study guide reference:** W3 §4



**Study explanation:**

Softmax converts logits into positive probabilities by exponentiating and dividing by the common sum: $p_i=e^{a_i}/\sum_j e^{a_j}$. The three exponentials are approximately 1.000000, 2.718282, 2.718282. Their sum is 6.436564. Divide each exponential separately by this sum, yielding 0.155362, 0.422319, 0.422319 before final rounding. Their unrounded sum is 1. Equal logits produce equal probabilities; the largest logit has the largest probability.

</details>

#### Q05 — 2 marks

Why is matrix multiplication not the same as elementwise multiplication?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Matrix multiplication sums products of rows and columns; elementwise multiplication multiplies corresponding entries without that sum.

**Marking:** 1 each.

**Study guide reference:** W1 §2



**Study explanation:**

For matrices A and B, the entry of their matrix product is $C_{ik}=\sum_j A_{ij}B_{jk}$. Each result combines an entire row with an entire column. Elementwise multiplication instead gives $C_{ij}=A_{ij}B_{ij}$ for matching shapes; there is no summation. The inner dimensions, not necessarily the full shapes, must match for matrix multiplication.

</details>

#### Q06 — 2 marks

When does a square matrix have an inverse? What is the product of that matrix and its inverse?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

It must be nonsingular. The product in either order is the identity matrix.

**Marking:** 1 each.

**Study guide reference:** W1 §2



**Study explanation:**

For a square matrix, nonsingular means that its columns are independent and the linear mapping can be undone. For a $2\times2$ matrix this is equivalent to $ad-bc\ne0$. Multiplying by the inverse gives $I$, the matrix with ones on the diagonal and zeros elsewhere. It acts like multiplication by 1 for matrices.

</details>

#### Q07 — 2 marks

Give an example of a differentiable function with a stationary point at $x=0$ that is not a local minimum. Explain why.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$-x^2$ has derivative zero at 0 but is larger at 0 than at nearby nonzero points; it is a maximum.

**Marking:** 1 for example, 1 for explanation.

**Study guide reference:** W1 §5



**Study explanation:**

Differentiate $F(x)=-x^2$: $F'(x)=-2x$, so $F'(0)=0$. But $F(0)=0$ whereas $F(x)<0$ whenever $x\ne0$. Every nearby nonzero point is lower. A zero derivative only tells us the first-order change vanishes, not that the point minimises the function.

</details>

#### Q08 — 2 marks

A fully connected network has widths $5\to 3\to 2$. How many trainable parameters, including biases, does each layer have?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

First: $5\times 3+3=18$. Second: $3\times 2+2=8$.

**Marking:** 1 each.

**Study guide reference:** W4 §2; FORMULAS Layer parameters



**Study explanation:**

Each output unit has one weight for every incoming coordinate plus its own bias. Layer 1 has weight matrix $5\times3$, giving $15$ weights, and 3 biases. Layer 2 has weight matrix $3\times2$, giving $6$ weights and 2 biases. In general the affine parameter count is $(d_{in}+1)d_{out}$. The input units themselves do not introduce a separate trainable layer.

</details>

#### Q09 — 2 marks

A ReLU unit has preactivation $a(x)=2x+2$. Give its activation as a piecewise function and sketch it.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$\phi(x)=0$ for $x\le -1$ and $2x+2$ for $x>-1$. The breakpoint is $(-1,0)$.

Sketch: draw the horizontal zero branch on the stated inactive side and the straight-line active branch, joining at the given breakpoint. The slope is the coefficient of $x$ in the active expression.

**Marking:** 1 for piecewise rule, 1 for correct sketch (breakpoint and slope).

**Study guide reference:** W4 §4



**Study explanation:**

ReLU is $\max(0,a(x))$. Solve $2x+2=0$ to obtain the breakpoint $x=-1$. The affine argument is positive to the right of this breakpoint because its slope is 2; on that side the output equals the affine function, while on the other side it is zero. At the breakpoint both expressions give zero. Draw a horizontal zero branch and an active straight branch with slope 2, meeting continuously at $(-1,0)$.

</details>

#### Q10 — 2 marks

Contrast fixed features in polynomial regression with the features of a neural network.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Polynomial features are specified in advance; neural-network hidden features depend on trainable parameters and are learned.

**Marking:** 1 each.

**Study guide reference:** W4 §1



**Study explanation:**

Polynomial regression supplies a feature row such as $(1,x,x^2)$ before fitting any weights. Only its final linear coefficients change. In a neural network the features themselves are $\phi_r=\mathrm{ReLU}(\phi_{r-1}W_r+b_r)$, so fitting weights and biases changes the representation as well as the prediction rule.

</details>

#### Q11 — 2 marks

Why can a single affine decision boundary not solve XOR? How can a hidden ReLU layer help?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

The two classes in XOR are not linearly separable; hidden nonlinear features allow a non-affine decision boundary.

**Marking:** 1 each.

**Study guide reference:** W4 §4



**Study explanation:**

The equal-coordinate XOR points lie on one diagonal and the unequal-coordinate points on the other. Their classes cannot be split by one straight line. Two ReLUs form $\mathrm{ReLU}(x_1-x_2)+\mathrm{ReLU}(x_2-x_1)=|x_1-x_2|$, which is 0 for equal coordinates and 1 for unequal ones. A threshold between 0 and 1 then separates them. This demonstrates expressivity, not guaranteed training success.

</details>

#### Q12 — 2 marks

A PCA covariance matrix has eigenvalues $(7, 2, 1)$. What fraction of the total variance is explained by the first component and by the first two together? Give fractions or three decimal places.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

First: $7/10=0.700$. First two: $9/10=0.900$.

**Marking:** 1 each.

**Study guide reference:** W7 §4



**Study explanation:**

For a covariance matrix, a principal direction has projected variance equal to its eigenvalue. All eigenvalues together give total variance, here $7+2+1=10$. Divide the largest eigenvalue by this total for PC1; for the first two, add their eigenvalues before dividing. This measures retained variance, not a fraction of the number of features or prediction accuracy.

</details>

#### Q13 — 2 marks

Why is covariance not the same as correlation?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Covariance measures signed linear co-variation in original units; correlation divides by the product of standard deviations.

**Marking:** 1 each.

**Study guide reference:** W7 §3



**Study explanation:**

Covariance is calculated from products of deviations from the means. Rescaling a feature changes these products, even if the relationship remains the same. Correlation $\rho_{ij}=C_{ij}/\sqrt{C_{ii}C_{jj}}$ removes the scale (assuming nonzero variances), so it is dimensionless. Its sign still indicates the direction of linear co-variation.

</details>

#### Q14 — 2 marks

For $q(z|x)=\mathcal N(-1,0.5^2)$ and $p(z)=\mathcal N(0,1)$, calculate their KL divergence to three decimal places.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$\tfrac12((-1)^2+0.5^2-1-\ln(0.5^2))=0.818$. (The first square is of the mean, including its sign.)

**Marking:** 1 for substitution, 1 for value.

**Study guide reference:** W8 §5



**Study explanation:**

The Gaussian KL formula is $\frac12(\mu^2+\sigma^2-1-\ln\sigma^2)$. The second quantity inside the distribution is variance, so here $\sigma^2=0.25$ and $\mu^2=1$. The log term is $\ln(0.25)=-1.386294$. Substitute all four terms into the bracket and multiply by one half: the result is 0.818147, then round to three decimals. KL compares the whole posterior distribution with the prior, not a single sampled latent.

</details>

#### Q15 — 2 marks

What are the encoder and decoder of an autoencoder trained to do?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

The encoder maps $x$ to a latent code $z$; the decoder maps $z$ back to an approximation of $x$.

**Marking:** 1 each.

**Study guide reference:** W8 §1



**Study explanation:**

Write $z=E(x)$ and $\hat x=D(z)$. The training target is the input itself, so the reconstruction loss compares $\hat x$ with $x$, not an external label. If the code is narrow, the network must retain information that is useful to the decoder rather than carrying every coordinate independently.

</details>

#### Q16 — 2 marks

Why might an autoencoder with no bottleneck learn an unhelpful representation?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

With enough capacity it may simply copy the input; there is no compression pressure to capture useful structure.

**Marking:** 1 each.

**Study guide reference:** W8 §1



**Study explanation:**

Reconstruction alone rewards agreement between input and output. If both networks have sufficient capacity and the code is not constrained, an identity mapping can achieve excellent reconstruction without extracting a compressed description. A bottleneck restricts the information carried through the code; other constraints such as sparsity can also discourage copying.

</details>

#### Q17 — 2 marks

A $24\times 24$ image undergoes a $3\times 3$ convolution with stride 2 and padding 1 on each side, then $2\times 2$ max pooling with stride 2 and no padding. Give the spatial dimensions after each operation.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Convolution: $\lfloor(24+2(1)-3)/2\rfloor+1=12$, so $12\times 12$. Pooling: $6\times 6$.

**Marking:** 1 each.

**Study guide reference:** W9 §2



**Study explanation:**

Use $N_{out}=\lfloor(N+2P-K)/S\rfloor+1$ for each spatial dimension. Padding adds 1 on each side, so the numerator is $24+2(1)-3=23$. Divide by stride 2, floor, and add one, giving 12. The image and kernel are square so both dimensions agree. Pooling now acts on that output, using $\lfloor(12-2)/2\rfloor+1=6$, with no padding. Do not apply the pooling calculation directly to the original image.

</details>

#### Q18 — 2 marks

An ordinary convolution has 3 input channels, 6 output channels and a $5\times 5$ kernel. How many trainable weights and biases are there in total?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Weights: $3\times 6\times 5^2=450$. Including $6$ biases: $456$.

**Marking:** 1 for weights, 1 for total.

**Study guide reference:** W9 §2



**Study explanation:**

Each output channel uses a spatial kernel for every input channel, so one filter has $3\cdot5^2=75$ weights. There are 6 such filters, giving $6\cdot75=450$ weights. Add exactly one bias per output channel, i.e. 6. Spatial reuse means there is not a different parameter for every output pixel. The calculation assumes an ordinary (not depthwise) convolution.

</details>

#### Q19 — 2 marks

Why does a convolutional network use fewer weights than an all-to-all layer on an image?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Local connectivity restricts each output to a patch; the same kernel weights are reused across positions.

**Marking:** 1 each.

**Study guide reference:** W9 §2



**Study explanation:**

A dense neuron connected to all pixels has a separate weight for each pixel. A convolution uses a small local kernel, and reuses those same weights at each spatial position. Thus the weight count depends on kernel dimensions and channel counts, rather than the number of spatial positions. Both locality and reuse matter.

</details>

#### Q20 — 2 marks

What is the difference between stride and padding in a convolution?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Stride determines the distance between successive kernel positions; padding adds entries at the image boundary.

**Marking:** 1 each.

**Study guide reference:** W9 §2



**Study explanation:**

A stride of 2 means shifting the kernel two entries before computing the next response; fewer positions are evaluated. Padding supplies additional border entries, often zeros, so a kernel can be centred closer to the edge. The spatial formula includes both quantities: $\lfloor(N+2P-K)/S\rfloor+1$.

</details>

#### Q21 — 2 marks

For self-attention on 4 tokens, $Q$ and $K$ have 2 columns and $V$ has 3 columns. State the shapes of the score matrix and the final attention output.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$QK^T$ has shape $4\times 4$; multiplying attention weights by $V$ gives $4\times 3$.

**Marking:** 1 each.

**Study guide reference:** W11 §4; FORMULAS Dimensions



**Study explanation:**

Rows represent tokens, so Q and K are both $4\times2$ while V is $4\times3$. Multiplying Q by $K^T$ contracts the key dimension: $(4\times2)(2\times4)$ gives $4\times4$. Row-wise softmax keeps this shape. Multiply the resulting attention weights by V, $(4\times4)(4\times3)$, giving $4\times3$. Each token obtains a weighted mixture of value vectors, whose width is the value dimension.

</details>

#### Q22 — 2 marks

What is the limitation of a fixed n-gram context for language modelling?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Predictions use a fixed limited preceding context; dependencies outside that window are not represented directly.

**Marking:** 1 each.

**Study guide reference:** W9 §4



**Study explanation:**

An n-gram estimates the next token using only a fixed number of previous tokens. Two histories that share the final context window are treated alike even if earlier words differ in meaning. Increasing the window increases the number of possible contexts; it does not remove the fixed-window assumption.

</details>

#### Q23 — 2 marks

How does an RNN process a sequence? Why can it use the same parameters at different positions?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

It updates a recurrent hidden state using the current input and preceding state; the recurrent transition is shared across time.

**Marking:** 1 each.

**Study guide reference:** W9 §5



**Study explanation:**

At each time step a recurrent transition takes the current input and the preceding state and forms a new state. The hidden state carries information across positions. Unrolling the network copies the same transition into each step conceptually, not a different set of trainable weights for each token.

</details>

#### Q24 — 2 marks

Explain vanishing and exploding gradients in a recurrent network.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Repeated backward multiplications can shrink gradients towards zero or grow them to very large values; this makes learning long dependencies difficult or unstable.

**Marking:** 1 for each mechanism.

**Study guide reference:** W9 §5



**Study explanation:**

Backpropagation through an unrolled RNN multiplies derivatives through successive time steps. Products of small factors become very small, making early inputs receive little training signal. Products of large factors can grow rapidly, making updates unstable. The problem becomes more severe over long chains.

</details>

#### Q25 — 2 marks

What is gradient clipping intended to address? Does it solve vanishing gradients?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

It limits an excessively large gradient norm to control exploding gradients; it does not restore vanished gradients.

**Marking:** 1 each.

**Study guide reference:** W9 §5



**Study explanation:**

Clipping reduces the magnitude of a gradient when it is above a chosen bound, limiting unstable steps. A small or zero gradient is not made informative by limiting large gradients. It addresses exploding gradients, not the loss of long-range learning signal from vanishing ones.

</details>

### Section B — Long questions (20 marks)

Answer two of the following three questions. All three model solutions are included.

#### Q1 — linear regression (10 marks)

Fit the affine model $f(x)=b+ax$ by minimising summed squared error. The training inputs are $x=(-1, 0, 1)$ and the corresponding targets are $y=(0, -1, 4)$. Use $\theta=(b,a)^T$.

**(a) [2 marks]** Write the design matrix $X$ and target column $y$.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$X=\begin{pmatrix}1 & -1\\1 & 0\\1 & 1\end{pmatrix}$, $y=\begin{pmatrix}0\\-1\\4\end{pmatrix}$.

**Marking:** 1 each.

**Study guide reference:** W2 §§2–6



**Study explanation:**

The affine model has two parameters in the specified order, so each row of X is $(1,x_i)$. The first column multiplies the intercept and the second the slope. Keep target values in a separate column in the same observation order; this makes $X\theta$ the column of predictions.

</details>

**(b) [3 marks]** Compute $X^TX$ and $X^Ty$, and solve the normal equations for $\theta$.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

$X^TX=\begin{pmatrix}3 & 0\\0 & 2\end{pmatrix}$, $X^Ty=\begin{pmatrix}3\\4\end{pmatrix}$. Solving gives $\theta=\begin{pmatrix}1\\2\end{pmatrix}$.

**Marking:** 1 each matrix/product, 1 solution.

**Study guide reference:** W2 §§2–6



**Study explanation:**

The objective is $L=(X\theta-y)^T(X\theta-y)$, so $\nabla L=2X^T(X\theta-y)$. At a minimiser this is zero. The Gram matrix has entries $N,\sum x_i,\sum x_i,\sum x_i^2$ in row order, and the right side is $(\sum y_i,\sum x_iy_i)^T$. Here the inputs are centred, so $\sum x_i=0$ and the equations separate: divide the first right-hand entry by 3 for b and the second by 2 for a. The positive diagonal entries also establish invertibility. Here the right-hand entries are $(0)+(-1)+(4)=3$ and $(-1)(0)+0(-1)+1(4)=4$. Thus $b=3/3=1$ and $a=4/2=2$.

</details>

**(c) [2 marks]** Compute the residuals and summed loss at the optimum.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$r=X\theta-y=(-1, 2, -1)$ (as a column); $L=6$.

**Marking:** 1 each.

**Study guide reference:** W2 §§2–6



**Study explanation:**

Evaluate the fitted line at each of the three inputs: the predictions are $(b-a,b,b+a)^T$. Subtract the matching targets, using the tutor's prediction-minus-target convention. Square each resulting residual, then add them; there is no division by 3 for the specified summed loss. Opposite residual signs do not cancel after squaring. The prediction column is $(-1, 1, 3)^T$. Subtract $(0, -1, 4)^T$ entry by entry to obtain the residuals in the model answer; their squares sum to 6.

</details>

**(d) [3 marks]** From $\theta=(0,0)^T$, compute the summed loss gradient and one gradient descent update with $\eta=0.1$.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

$\nabla L=2X^T(X\theta-y)=-2X^Ty=\begin{pmatrix}-6\\-8\end{pmatrix}$. The update is $\theta_{new}=\begin{pmatrix}0.6\\0.8\end{pmatrix}$.

**Marking:** 1 formula, 1 gradient, 1 update.

**Study guide reference:** W2 §§2–6



**Study explanation:**

At the zero parameter vector, all predictions are zero, so $r=-y$. The gradient therefore equals $-2X^Ty$ from part (b). Multiply both gradient entries by the learning rate and subtract from the original zero vector. This is one simultaneous step, not the analytic optimum; its result need not equal the normal-equation solution. Specifically, $\theta_{new}=(0,0)^T-0.1(-6, -8)^T=(0.6, 0.8)^T$.

</details>

#### Q2 — backpropagation (10 marks)

Consider $a=xW_1$, $h=\mathrm{ReLU}(a)$, $f=hW_2$ and $L=(f-y)^2$. All biases are fixed at zero. Use the row convention, with $x=(2, 1)$, $W_1=\begin{pmatrix}1 & -1\\-1 & 1\end{pmatrix}$, $W_2=\begin{pmatrix}1\\2\end{pmatrix}$ and $y=0$.

**(a) [3 marks]** Compute the preactivation, activation, prediction and loss.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

$a=(1, -1)$, $h=(1, 0)$, $f=1$ and $L=1$.

**Marking:** 1 preactivation, 1 activation, 1 prediction and loss.

**Study guide reference:** W5 §§1–4



**Study explanation:**

Multiply the row input by each column of $W_1$ to get the two preactivations. The first column is $(1,-1)^T$ and the second its negative, so the two entries are $x_1-x_2$ and $-x_1+x_2$. ReLU keeps the positive entry and zeros the negative one. Dot that activation row with $W_2$ to obtain the scalar f, subtract y, and square the residual. Save a and h for the backward pass. Numerically, $a_1=2-1=1$, $a_2=-1$, and $f=1(1)+0(2)=1$. The residual is 1.

</details>

**(b) [3 marks]** Compute $\partial L/\partial f$ and the weight gradient $\partial L/\partial W_2$.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

$\partial_f L=2(f-y)=2$. By the chain rule $\partial_{W_2}L=h^T\partial_f L=\begin{pmatrix}2\\0\end{pmatrix}$.

**Marking:** 1 output derivative, 1 chain rule, 1 vector.

**Study guide reference:** W5 §§1–4



**Study explanation:**

For squared loss, the outer derivative with respect to the scalar f is twice its residual. Each output weight multiplies one hidden activation, so $\partial f/\partial W_{2,i}=h_i$. Multiply by $2(f-y)$ using the chain rule. In row notation the complete weight gradient is the column $h^T\partial_f L$; an inactive hidden output also gives zero derivative for its outgoing weight. Here $2(1-0)=2$ and the two output-weight derivatives are $1(2)=2$ and $0(2)=0$.

</details>

**(c) [2 marks]** Compute the row gradients $\partial L/\partial h$ and $\partial L/\partial a$.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$\partial_h L=(2, 4)$; apply the ReLU mask $(1,0)$ to obtain $\partial_a L=(2, 0)$.

**Marking:** 1 each.

**Study guide reference:** W5 §§1–4



**Study explanation:**

Each hidden activation affects f through its corresponding entry of $W_2$, so the activation derivative row is $\partial_f L\,W_2^T$. To pass from h to a, multiply componentwise by the ReLU step mask: 1 at positive a and 0 at negative a. This may block a gradient even when the derivative with respect to the activation itself is nonzero. The two hidden activation derivatives are $2(1)=2$ and $2(2)=4$. After the mask only the first remains.

</details>

**(d) [2 marks]** Compute $\partial L/\partial W_1$ and identify the column that remains unchanged by gradient descent.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$x^T\partial_a L=\begin{pmatrix}4 & 0\\2 & 0\end{pmatrix}$. Column 2 is zero because its hidden ReLU is inactive.

**Marking:** 1 matrix, 1 column and reason.

**Study guide reference:** W5 §§1–4



**Study explanation:**

For each weight $W_{1,ij}$, $\partial a_j/\partial W_{1,ij}=x_i$. The chain rule gives $\partial L/\partial W_{1,ij}=x_i(\partial L/\partial a_j)$, so take the outer product, not a dot product. The inactive hidden unit's shared derivative is zero, making its whole incoming column zero. Subtracting any learning rate times a zero gradient leaves those weights unchanged for this observation. The first column is $2(2, 1)^T$ and the second is $0(2, 1)^T$, giving the matrix shown.

</details>

#### Q3 — causal self-attention (10 marks)

Three token embeddings are $x_1=(1, 0)$, $x_2=(1, 1)$ and $x_3=(0, 1)$. Use a single attention head, identity query, key and value maps, and ignore the $1/\sqrt d$ scaling. Rows are queries; columns are keys.

**(a) [3 marks]** Calculate the $3\times3$ raw score matrix $S=QK^T$.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

$S=\begin{pmatrix}1 & 1 & 0\\1 & 2 & 1\\0 & 1 & 1\end{pmatrix}$.

**Marking:** 3 for correct matrix; deduct 1 per incorrect entry, minimum 0.

**Study guide reference:** W9 §6; W10 §6; W11 §4



**Study explanation:**

Because all three projection matrices are identity, Q, K and V are just the supplied embeddings in rows. The entry $S_{ij}$ is the dot product of embedding i with embedding j. Diagonal entries are squared lengths and off-diagonal entries are pairwise inner products; S is symmetric in this special identity-map example. There is no scaling in this question. For example, the first row consists of $x_1\cdot x_1=1$, $x_1\cdot x_2=1$ and $x_1\cdot x_3=0$. Compute the remaining rows by the same rule.

</details>

**(b) [2 marks]** State which entries the causal mask removes and explain why.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$S_{12},S_{13},S_{23}$ become $-\infty$ so their weights are zero. Later tokens must not leak into earlier next-token predictions.

**Marking:** 1 entries, 1 explanation.

**Study guide reference:** W9 §6; W10 §6; W11 §4



**Study explanation:**

Rows index the querying position and columns index the attended position. Position 1 cannot see 2 or 3, and position 2 cannot see 3; position 3 can see all three. Replace forbidden entries with negative infinity before row-wise softmax. Their exponentials become zero, preventing future-token information from entering an earlier prediction.

</details>

**(c) [3 marks]** Calculate the attention output at positions 1 and 2, to three decimal places.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

Position 1 attends only to itself: $(1, 0)$. Position 2 weights $(0.269,0.731)$ on tokens 1 and 2, giving $(1.000,0.731)$.

**Marking:** 1 position 1, 1 weights, 1 position 2.

**Study guide reference:** W9 §6; W10 §6; W11 §4



**Study explanation:**

For the first row only one score survives, so its exponential divided by itself equals 1 and the output is $v_1=x_1$. For the second row, use $D=e^{S_{21}}+e^{S_{22}}$ and weights $e^{S_{21}}/D$ and $e^{S_{22}}/D$. Multiply each weight by its whole value vector and add componentwise. The third weight is zero. Keep full precision until rounding the final coordinates. The allowed scores are $(1, 2)$, so the denominator is $e^{1}+e^{2}$. The unrounded output is approximately $(1, 0.731059)$. This explains the rounded values in the answer.

</details>

**(d) [2 marks]** Explain how the score-matrix size grows with sequence length and why earlier keys and values can be cached at generation time.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

For $n$ tokens there are $n^2$ entries. Causal masking makes earlier representations independent of appended future tokens, so earlier keys and values can be reused.

**Marking:** 1 each.

**Study guide reference:** W9 §6; W10 §6; W11 §4



**Study explanation:**

The score matrix has one entry for every ordered query-key pair, so with n positions it has $n^2$ entries. Doubling n quadruples this count. During autoregressive generation, earlier causal representations cannot depend on tokens appended later, so store their projected keys and values. The new query still attends to the history, and the cache requires growing memory.

</details>

---

## Mock 02

### Section A — Short questions (50 marks)

Answer all 25 questions. Each question is worth 2 marks.

#### Q01 — 2 marks

A regression model $f(x)=ax$ is fitted by summed squared loss to inputs $(1, 2, 3)$ and targets $(2, 5, 5)$. Find $a$ (give an exact fraction or round to three decimal places).

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$a=\sum x_i y_i/\sum x_i^2=27/14=1.929$.

**Marking:** 1 for method, 1 for value.

**Study guide reference:** W2 §3



**Study explanation:**

With no intercept, minimise $L(a)=\sum_i(ax_i-y_i)^2$. Its derivative is $2\sum_i x_i(ax_i-y_i)$ by the chain rule. Set it to zero to obtain $a\sum_i x_i^2=\sum_i x_i y_i$. Here the denominator is $1^2+2^2+3^2=14$, and the numerator is $1(2)+2(5)+3(5)=27$. Dividing gives $27/14\approx1.929$. The quadratic coefficient is positive, so this is a minimum. Do not introduce an intercept when the model is explicitly $ax$.

</details>

#### Q02 — 2 marks

For $L(w)=3w^2$, take one gradient descent step from $w=2$ using $\eta=0.1$. Give the derivative and the new $w$.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$L\prime(w)=6w$, giving $12$ at the old point. $w_{new}=2-0.1(12)=0.8$.

**Marking:** 1 each.

**Study guide reference:** W2 §6



**Study explanation:**

Use the power rule to differentiate $L(w)=3w^2$, giving $L\prime(w)=6w$. The derivative must be evaluated at the old weight 2, giving $6(2)=12$. Gradient descent subtracts the derivative times the learning rate: $2-0.1(12)=0.8$. The sign matters: do not add the gradient. A single finite step is not necessarily the minimum or even a reduction in loss if the learning rate is large.

</details>

#### Q03 — 2 marks

A binary classifier assigns probability $0.56$ to class 1. Compute its cross-entropy loss for true labels 1 and 0, to three decimal places.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

For 1: $-\ln(0.56)=0.580$. For 0: $-\ln(0.44)=0.821$.

**Marking:** 1 each.

**Study guide reference:** W3 §2



**Study explanation:**

The binary loss is $-y\ln p-(1-y)\ln(1-p)$. When y=1 the second term is zero, so the true-class probability is 0.56 and the loss is $-\ln(0.56)=0.579818$. When y=0 the first term vanishes; the true-class probability is $1-0.56=0.44$ and the loss is $-\ln(0.44)=0.820981$. The incorrect high-confidence prediction is penalised more strongly. Use natural logarithms.

</details>

#### Q04 — 2 marks

A three-class classifier has logits $(1, 2, 2)$. Find the softmax probabilities to three decimal places.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Exponentiate and normalise by $\sum_j e^{a_j}=17.496$, giving $(0.155,0.422,0.422)$.

**Marking:** 1 for method, 1 for probabilities.

**Study guide reference:** W3 §4



**Study explanation:**

Softmax converts logits into positive probabilities by exponentiating and dividing by the common sum: $p_i=e^{a_i}/\sum_j e^{a_j}$. The three exponentials are approximately 2.718282, 7.389056, 7.389056. Their sum is 17.496394. Divide each exponential separately by this sum, yielding 0.155362, 0.422319, 0.422319 before final rounding. Their unrounded sum is 1. Equal logits produce equal probabilities; the largest logit has the largest probability.

</details>

#### Q05 — 2 marks

What does a partial derivative measure? What information is contained in the gradient?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

A partial derivative varies one argument holding the others fixed; the gradient collects all partial derivatives.

**Marking:** 1 each.

**Study guide reference:** W1 §4



**Study explanation:**

A partial derivative such as $\partial F/\partial u$ changes u while treating v as constant. The gradient places these rates together in a vector, here $(\partial_u F,\partial_v F)^T$. Their dot product with a small parameter displacement approximates the change in the scalar function.

</details>

#### Q06 — 2 marks

What changes if the sum of squared residuals is divided by the number of training observations? What stays unchanged?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

The gradient is divided by the number of observations; the minimisers are unchanged for a fixed dataset.

**Marking:** 1 each.

**Study guide reference:** W2 §2



**Study explanation:**

For $N$ fixed observations, $L_{mean}=L_{sum}/N$ and $\nabla L_{mean}=\nabla L_{sum}/N$. Multiplication by a positive constant preserves the ordering of all loss values, so the best parameters do not change. However, with the same learning rate the mean-loss update is smaller by a factor of N.

</details>

#### Q07 — 2 marks

Why are slope and intercept not uniquely identifiable if every training input is the same constant?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

All predictions are $b+ac$ for constant input $c$; different pairs $(a,b)$ can give the same optimal constant.

**Marking:** 1 for shared prediction, 1 for nonuniqueness.

**Study guide reference:** W2 §3



**Study explanation:**

If every input is c, each row of the design matrix is $(1,c)$. The prediction depends only on the combination $b+ac$. For any a, choosing $b=\bar y-ac$ gives the same optimal predictions. The columns are dependent and the Gram matrix is singular, so there is no unique pair.

</details>

#### Q08 — 2 marks

A fully connected network has widths $6\to 4\to 3$. How many trainable parameters, including biases, does each layer have?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

First: $6\times 4+4=28$. Second: $4\times 3+3=15$.

**Marking:** 1 each.

**Study guide reference:** W4 §2; FORMULAS Layer parameters



**Study explanation:**

Each output unit has one weight for every incoming coordinate plus its own bias. Layer 1 has weight matrix $6\times4$, giving $24$ weights, and 4 biases. Layer 2 has weight matrix $4\times3$, giving $12$ weights and 3 biases. In general the affine parameter count is $(d_{in}+1)d_{out}$. The input units themselves do not introduce a separate trainable layer.

</details>

#### Q09 — 2 marks

A hidden layer takes row $x=(2, -1)$, $W=\begin{pmatrix}1 & -1\\2 & 1\end{pmatrix}$ and $b=(-1, 2)$. Compute $a=xW+b$ and $\phi=\mathrm{ReLU}(a)$.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$a=(-1, -1)$ and $\phi=(0, 0)$.

**Marking:** 1 each.

**Study guide reference:** W4 §2



**Study explanation:**

Use row-column multiplication: the first preactivation is $2(1)+(-1)(2)-1=-1$, and the second is $2(-1)+(-1)(1)+2=-1$. Add each bias only once. Apply ReLU to each coordinate separately: $\max(0,-1)=0$ and $\max(0,-1)=0$. Preactivation and activation are distinct arrays of the same shape.

</details>

#### Q10 — 2 marks

What is an inactive or dead ReLU unit? Why may it fail to learn?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Its preactivation is negative (or zero under the convention) for all training points; its local backward multiplier is zero, blocking its gradient.

**Marking:** 1 each.

**Study guide reference:** W4 §5



**Study explanation:**

The ReLU outputs 0 when its preactivation is nonpositive (with the tutor's zero convention for backpropagation). Its backward multiplier is then zero. If this is true for every training input, the shared derivative and incoming weight/bias gradients vanish, so ordinary gradient descent cannot change those parameters using those examples.

</details>

#### Q11 — 2 marks

Distinguish backpropagation from gradient descent.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Backpropagation computes derivatives efficiently by the chain rule; gradient descent uses those derivatives to update parameters.

**Marking:** 1 each.

**Study guide reference:** W5 §1



**Study explanation:**

First perform a forward pass and evaluate the loss; backpropagation uses the chain rule to compute the derivatives from that pass. Gradient descent is the subsequent operation $\theta\leftarrow\theta-\eta\nabla L$. Computing a gradient does not by itself change a parameter.

</details>

#### Q12 — 2 marks

A PCA covariance matrix has eigenvalues $(8, 3, 1)$. What fraction of the total variance is explained by the first component and by the first two together? Give fractions or three decimal places.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

First: $8/12=0.667$. First two: $11/12=0.917$.

**Marking:** 1 each.

**Study guide reference:** W7 §4



**Study explanation:**

For a covariance matrix, a principal direction has projected variance equal to its eigenvalue. All eigenvalues together give total variance, here $8+3+1=12$. Divide the largest eigenvalue by this total for PC1; for the first two, add their eigenvalues before dividing. This measures retained variance, not a fraction of the number of features or prediction accuracy.

</details>

#### Q13 — 2 marks

Does zero covariance imply independence? Explain the relationship.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Not in general. Independence implies zero covariance when moments exist, but dependence can remain even when linear covariance is zero.

**Marking:** 1 each.

**Study guide reference:** W7 §3



**Study explanation:**

Covariance measures only linear association. Independence implies that the expectation of a product factors into the product of expectations (when the relevant moments exist), giving zero covariance. The converse need not hold: variables may depend nonlinearly even when the signed products of centred deviations cancel.

</details>

#### Q14 — 2 marks

A VAE uses $\mu=0$ and $\sigma=1$. For a sampled $\epsilon=-0.5$, compute $z$ and state which distribution $\epsilon$ is sampled from.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$z=\mu+\sigma\epsilon=-0.5$. $\epsilon\sim\mathcal N(0,1)$.

**Marking:** 1 each.

**Study guide reference:** W8 §4



**Study explanation:**

The encoder gives mean mu and standard deviation sigma. Reparameterisation separates the randomness into a standard-normal draw epsilon, independent of these encoder outputs. Substitute in $z=\mu+\sigma\epsilon$: $0+1(-0.5)=-0.5$. Epsilon has mean zero and variance one; multiplying it by sigma scales the noise and adding mu shifts the resulting latent. Sigma is not squared in this sampling formula.

</details>

#### Q15 — 2 marks

Compare the representation learned by PCA with that learned by a nonlinear autoencoder.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

PCA is a linear projection; nonlinear autoencoders can represent curved/nonlinear low-dimensional structure.

**Marking:** 1 each.

**Study guide reference:** W8 §1



**Study explanation:**

PCA represents a centred observation by its projections onto a fixed linear subspace. A nonlinear encoder and decoder can instead learn functions that map a curved structure into a short code and reconstruct it. The benefit is a richer representation, not a guarantee of better reconstruction for every fitted model.

</details>

#### Q16 — 2 marks

Why is a small autoencoder reconstruction loss insufficient evidence of good random generation?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

The codes of training examples may occupy only irregular regions of latent space. Randomly drawn codes can fall in holes that the decoder has not learned to handle.

**Marking:** 1 each.

**Study guide reference:** W8 §3



**Study explanation:**

The AE is trained on the codes of observed inputs, not every possible point in its latent space. It may assign the observations to separated regions, with no loss penalty for poor decoding between them. Random generation needs a distribution from which useful latent points can be sampled, which motivates the prior-matching term of a VAE.

</details>

#### Q17 — 2 marks

A $28\times 28$ image undergoes a $5\times 5$ convolution with stride 1 and padding 2 on each side, then $2\times 2$ max pooling with stride 2 and no padding. Give the spatial dimensions after each operation.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Convolution: $\lfloor(28+2(2)-5)/1\rfloor+1=28$, so $28\times 28$. Pooling: $14\times 14$.

**Marking:** 1 each.

**Study guide reference:** W9 §2



**Study explanation:**

Use $N_{out}=\lfloor(N+2P-K)/S\rfloor+1$ for each spatial dimension. Padding adds 2 on each side, so the numerator is $28+2(2)-5=27$. Divide by stride 1, floor, and add one, giving 28. The image and kernel are square so both dimensions agree. Pooling now acts on that output, using $\lfloor(28-2)/2\rfloor+1=14$, with no padding. Do not apply the pooling calculation directly to the original image.

</details>

#### Q18 — 2 marks

An ordinary convolution has 4 input channels, 8 output channels and a $3\times 3$ kernel. How many trainable weights and biases are there in total?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Weights: $4\times 8\times 3^2=288$. Including $8$ biases: $296$.

**Marking:** 1 for weights, 1 for total.

**Study guide reference:** W9 §2



**Study explanation:**

Each output channel uses a spatial kernel for every input channel, so one filter has $4\cdot3^2=36$ weights. There are 8 such filters, giving $8\cdot36=288$ weights. Add exactly one bias per output channel, i.e. 8. Spatial reuse means there is not a different parameter for every output pixel. The calculation assumes an ordinary (not depthwise) convolution.

</details>

#### Q19 — 2 marks

What does max pooling do? Why can it help with small shifts?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

It keeps the maximum within each local region; small shifts of a strong feature within that region may preserve the pooled response.

**Marking:** 1 each.

**Study guide reference:** W9 §2



**Study explanation:**

For a pooling window, select the largest activation, not their sum or average. If a strong response moves slightly within that window and remains its maximum, the pooled value is unchanged. This gives some local tolerance to translations, not exact invariance to arbitrary shifts or crossing window boundaries.

</details>

#### Q20 — 2 marks

Distinguish translation equivariance from translation invariance.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Equivariance means translating input translates a feature map (subject to boundary/stride effects); invariance means the output is unchanged by translation.

**Marking:** 1 each.

**Study guide reference:** W9 §2



**Study explanation:**

For an equivariant map F, translating the input produces a corresponding translation of F's output; its spatial arrangement moves. For an invariant map, the final output stays the same. Convolution with shared kernels gives the former subject to stride and boundary effects; pooling can help approximate the latter.

</details>

#### Q21 — 2 marks

An autoregressive language model assigns the three successive observed tokens conditional probabilities $(0.5, 0.22, 0.8)$. Calculate the joint probability and its negative natural logarithm (give the latter to three decimal places).

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Joint probability $=0.5\times 0.22\times 0.8=0.0880$. Negative log $=2.430$.

**Marking:** 1 each.

**Study guide reference:** W11 §5; FORMULAS Autoregressive factorisation



**Study explanation:**

Autoregressive modelling factorises the probability into conditional probabilities: $p(w_1,w_2,w_3)=p(w_1)p(w_2|w_1)p(w_3|w_1,w_2)$. Multiply the given numbers, $0.5\times0.22\times0.8=0.088000$. Negative natural logarithm gives $-\ln(0.088000)=2.430418$. Equivalently, add the three individual negative log probabilities. These are observed-token probabilities at successive positions, not three alternative classes to sum.

</details>

#### Q22 — 2 marks

Why are LSTMs introduced when discussing recurrent networks?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Their gated state mechanisms provide a route for retaining information over longer periods and mitigate vanishing-gradient difficulties.

**Marking:** 1 each.

**Study guide reference:** W9 §5



**Study explanation:**

The ordinary RNN repeatedly applies its transition, so information and gradients can decay across many positions. An LSTM has gated state mechanisms that can retain or update information selectively. This creates a more direct route for long-lived information; it mitigates rather than guarantees elimination of the gradient problem.

</details>

#### Q23 — 2 marks

What is the purpose of query-key comparisons in attention? What are the values used for?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Query-key scores determine the attention weights; the output is a weighted sum of the value vectors.

**Marking:** 1 each.

**Study guide reference:** W11 §4



**Study explanation:**

For query i, the dot product $q_i^Tk_j$ measures compatibility with key j. Softmax converts scores into weights. These weights multiply the corresponding values: $o_i=\sum_j\alpha_{ij}v_j$. Keys decide the weighting; values carry the content being mixed.

</details>

#### Q24 — 2 marks

Why is softmax applied row by row to an attention score matrix?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Each row corresponds to one query; normalising across its keys creates weights summing to one for that query.

**Marking:** 1 each.

**Study guide reference:** W11 §4



**Study explanation:**

A row contains the scores of one query against every allowed key. Normalising within that row makes its weights sum to 1, giving one weighted value mixture for each query. Normalising across columns would answer a different question about multiple queries competing for a key.

</details>

#### Q25 — 2 marks

Why is the scaling factor in scaled dot-product attention based on the key dimension rather than the sequence length?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

It scales the dot products according to the dimension of the query/key vectors; sequence length instead determines how many scores are normalised.

**Marking:** 1 each.

**Study guide reference:** W11 §4



**Study explanation:**

A dot product is a sum over the key/query coordinates, so its typical magnitude grows with their dimension d, not the number of sequence positions. Dividing by $\sqrt d$ controls the size of scores and helps avoid an excessively saturated softmax. Sequence length determines how many scores occur in each row.

</details>

### Section B — Long questions (20 marks)

Answer two of the following three questions. All three model solutions are included.

#### Q1 — binary logistic classification (10 marks)

An affine classifier has score $s=b+ax$, probability $p=\sigma(s)$ and class rule $h=1$ if $s>0$, otherwise 0. The training inputs are $(-1, 0, 1)$, with labels $(0, 1, 1)$. Initially $b=0$, $a=1$. Use summed logistic loss.

**(a) [3 marks]** Give the decision boundary, the three predicted labels and the mistake count.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

Boundary $x=0$; labels $(0, 0, 1)$; mistakes $=1$.

**Marking:** 1 each.

**Study guide reference:** W3 §§1–3



**Study explanation:**

Solve $b+ax=0$ for the boundary. Substitute each listed input into the old affine score and apply the strict-positive rule separately: class 1 only when $s>0$, so a score of zero gives class 0. Compare each prediction with its corresponding target and count unequal entries; do not count probability differences as fractional mistakes. The initial scores are $(-1, 0, 1)$ since b=0 and a=1. Compare the resulting labels directly against $(0, 1, 1)$.

</details>

**(b) [3 marks]** Compute the three probabilities and the total logistic loss to three decimal places.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

$p=(0.269,0.500,0.731)$. Per-example losses $(0.313,0.693,0.313)$; total $L=1.320$.

**Marking:** 1 probabilities, 1 correct loss method, 1 total.

**Study guide reference:** W3 §§1–3



**Study explanation:**

For each score evaluate $p=1/(1+e^{-s})$. The true label determines its negative log-likelihood: $-\ln p$ if y=1 and $-\ln(1-p)$ if y=0. Sum the three terms rather than averaging. Use natural logarithms and keep unrounded probabilities through the total to avoid accumulated rounding errors. In input order the true-class probabilities are 0.731059, 0.500000, 0.731059. Their negative logs are 0.313262, 0.693147, 0.313262. Add before rounding.

</details>

**(c) [2 marks]** Using $\partial L/\partial s_i=p_i-y_i$, calculate the gradient with respect to $(b,a)$ and take a step with $\eta=0.2$. Use unrounded probabilities.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Gradient $X^T(p-y)=(-0.500,-0.538)^T$. New $(b,a)=(0.100,1.108)$.

**Marking:** 1 each.

**Study guide reference:** W3 §§1–3



**Study explanation:**

For one observation $\partial_s L=p-y$. Since $\partial_b s=1$ and $\partial_a s=x$, the intercept gradient is $\sum_i(p_i-y_i)$ and the slope gradient is $\sum_i x_i(p_i-y_i)$. Equivalently form $X^T(p-y)$ using rows $(1,x_i)$. Subtract 0.2 times each gradient from the corresponding old parameter simultaneously; the probabilities must all come from the original forward pass. The score derivatives are $(0.268941, -0.500000, -0.268941)$. Their sum is -0.500000; the slope gradient is the sum of $(-0.268941, -0.000000, -0.268941)$, giving -0.537883. The step then gives the new values in the answer.

</details>

**(d) [2 marks]** Why does a reduction in logistic loss not guarantee a reduction in mistake count?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Loss depends on confidence as well as class decisions. Probabilities can improve without crossing the decision threshold (and improvements on some observations may offset new mistakes).

**Marking:** 1 confidence, 1 threshold explanation.

**Study guide reference:** W3 §§1–3



**Study explanation:**

The hard decision changes only when a score crosses zero. Logistic loss also depends on confidence, so making an already-correct example more confidently correct lowers loss while its class remains unchanged. Since total loss sums contributions, improvements on several examples can outweigh deterioration on another. It is a differentiable surrogate, not the mistake count itself.

</details>

#### Q2 — variational autoencoders (10 marks)

A VAE has Gaussian approximate posterior $q_\phi(z|x)$ and prior $p(z)=\mathcal N(0,1)$. Its objective is the evidence lower bound (ELBO) on the formula sheet.

**(a) [3 marks]** Explain the two ELBO terms and why reconstruction alone may not give a useful latent space for generation.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

Expected decoder log-likelihood rewards accurate reconstruction. KL discourages divergence from the prior. With only reconstruction, latent codes may occupy irregular regions or leave holes, so random prior samples may decode poorly.

**Marking:** 1 each point.

**Study guide reference:** W8 §§3–7



**Study explanation:**

The ELBO is maximised, so higher expected log-likelihood is desirable and larger KL divergence is penalised. The first term trains the decoder to reproduce observed data from encoder-sampled latents. The second encourages each conditional latent distribution to resemble the prior. Without this constraint, accurate reconstruction of training inputs does not require useful decoding at arbitrary prior samples; there can be holes between occupied latent regions.

</details>

**(b) [2 marks]** For one latent coordinate, take $\mu=-1$, $\sigma=0.5$. Compute the KL divergence to three decimal places and state when it is zero.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$\frac12((-1)^2+0.5^2-1-\ln(0.5^2))=0.818$. Zero at $\mu=0$, $\sigma=1$.

**Marking:** 1 each.

**Study guide reference:** W8 §§3–7



**Study explanation:**

Use $\frac12(\mu^2+\sigma^2-1-\ln\sigma^2)$ for the one-dimensional Gaussian against the standard normal. The supplied sigma is a standard deviation: square it inside both the variance term and the logarithm, and square the signed mean. The factor one half multiplies the entire bracket. KL is zero precisely when the two distributions agree, so mu is zero and sigma is one. Here $\mu^2=1$, $\sigma^2=0.25$, and $\ln\sigma^2=-1.386294$, giving 0.818147 before rounding.

</details>

**(c) [3 marks]** Use reparameterisation with $\epsilon=1$. Compute $z$, give its two partial derivatives with respect to $\mu$ and $\sigma$, and explain why this helps backpropagation.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

$z=\mu+\sigma\epsilon=-0.5$. Holding the sampled noise fixed, $\partial z/\partial\mu=1$, $\partial z/\partial\sigma=\epsilon=1$. Noise is independent of encoder parameters; the deterministic map is differentiable.

**Marking:** 1 sample, 1 derivatives, 1 explanation.

**Study guide reference:** W8 §§3–7



**Study explanation:**

The encoder parameters control mu and sigma but not the standard-normal draw epsilon. Substitute the stated values into $z=\mu+\sigma\epsilon$. With the draw fixed, this is an ordinary affine function of mu and sigma; its derivatives are 1 and epsilon respectively. The reconstruction gradient can thus propagate through z to the encoder outputs, despite the random draw.

</details>

**(d) [2 marks]** How would you generate an unseen example from the trained VAE?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Sample from the latent prior, rather than encoding a known input. Pass that latent through the trained decoder to produce the new example.

**Marking:** 1 each.

**Study guide reference:** W8 §§3–7



**Study explanation:**

Generation differs from reconstruction: no observed x is required to compute an encoder mean or variance. Instead draw a fresh z from the prior, standard normal in this question, and pass it to the trained decoder. Its output represents a newly generated observation (or parameters of its output distribution). The KL term during training helps make prior samples meaningful.

</details>

#### Q3 — language modelling and transformer architectures (10 marks)

Consider GPT-style, BERT-style and T5-style models. For a three-token target sequence, a causal model assigns the observed tokens conditional probabilities $(0.4, 0.5, 0.25)$.

**(a) [2 marks]** Write the autoregressive factorisation of the three-token probability and compute its value.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$p(w_1)p(w_2|w_1)p(w_3|w_1,w_2)=0.4\times0.5\times0.25=0.0500$.

**Marking:** 1 formula, 1 value.

**Study guide reference:** W11 §§3–5; W10 §6



**Study explanation:**

Use the chain factorisation $p(w_1,w_2,w_3)=p(w_1)p(w_2|w_1)p(w_3|w_1,w_2)$. These are the probabilities assigned to the actual observed tokens given their preceding context. Multiply, not add them; taking negative logs would instead convert their product into a sum of token losses.

</details>

**(b) [3 marks]** For each of GPT, BERT and T5, state the architecture and one characteristic pretraining objective.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

GPT: decoder-only, causal next-token prediction. BERT: encoder-only, masked token prediction using bidirectional context. T5: encoder-decoder, text-to-text denoising/corruption objective.

**Marking:** 1 per correct architecture/objective pair.

**Study guide reference:** W11 §§3–5; W10 §6



**Study explanation:**

Architecture describes the flow of representations and training objective describes the prediction target. GPT uses causal decoder self-attention and next-token targets. BERT uses a bidirectional encoder and predicts withheld token identities. T5 encodes an input and autoregressively decodes a text target, with text-to-text denoising/corruption pretraining in the lecture. Do not equate masked-token prediction with ordinary next-token generation.

</details>

**(c) [3 marks]** Which architecture is a natural choice for English-to-German translation, and which for assigning a class to an input document? Explain both choices.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

T5 is a natural choice for conditional sequence-to-sequence generation because its encoder represents the source and its decoder generates a target. BERT is a natural choice for input classification using a contextual representation and classifier head. Other well-justified choices consistent with the guide can receive credit.

**Marking:** 1 each choice, 1 for appropriate reasoning for both.

**Study guide reference:** W11 §§3–5; W10 §6



**Study explanation:**

A source-to-target text transformation benefits from an encoder representation of the supplied input and a decoder that can generate a sequence while cross-attending to it. For input classification, a bidirectional encoder can represent the entire input and supply features to a classifier. These are natural architecture choices, not claims that other architectures cannot be adapted to the same tasks.

</details>

**(d) [2 marks]** Explain why the causal model can train on many positions in parallel but generates the sequence one token at a time.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Training has the full observed sequence with shifted labels and a causal mask. At inference each new token must be generated before it becomes context for the next.

**Marking:** 1 each.

**Study guide reference:** W11 §§3–5; W10 §6



**Study explanation:**

Training already has every observed token in the sequence. Shift the targets by one position, then use a causal mask so each position sees only the permitted prefix; compute many position losses in parallel. At inference, the next token is not known until the model selects it, so later contexts must wait for generated earlier tokens.

</details>

---

## Mock 03

### Section A — Short questions (50 marks)

Answer all 25 questions. Each question is worth 2 marks.

#### Q01 — 2 marks

A least-squares predictor has no input and always predicts $b$. The targets are $(4, 6, 8, 10)$. Find the optimal $b$.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

The optimal constant is the target mean: $b=7$.

**Marking:** 1 for mean, 1 for value.

**Study guide reference:** W2 §3



**Study explanation:**

The same prediction b is used for every target, so $L(b)=\sum_i(b-y_i)^2$. Differentiating gives $L\prime(b)=2\sum_i(b-y_i)=2(4b-28)$. Setting the derivative to zero gives $b=28/4=7$. The coefficient of $b^2$ is positive, so this stationary point is the global minimum, not a maximum. This explains why the mean is optimal for squared loss.

</details>

#### Q02 — 2 marks

Compute the matrix product $\begin{pmatrix}3 & 1\\2 & 1\end{pmatrix}\begin{pmatrix}1 & 2\\3 & 1\end{pmatrix}$.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Row-column multiplication gives $\begin{pmatrix}6 & 7\\5 & 5\end{pmatrix}$.

**Marking:** 1 for correct method, 1 for all entries.

**Study guide reference:** W1 §2



**Study explanation:**

Multiply each row of the first matrix by each column of the second. The four entries, in row order, are $3(1)+1(3)=6$, $3(2)+1(1)=7$, $2(1)+1(3)=5$, and $2(2)+1(1)=5$. Assemble them as a $2\times2$ matrix. The inner dimension 2 is summed over; elementwise multiplication would not give this result.

</details>

#### Q03 — 2 marks

A binary classifier uses score $s=4x-8$ and the course rule $h=1$ only when $s>0$. Find the boundary and the label at $x=2$.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Solve $s=0$, giving $x=2$. The score at the test point is $0$, so the label is 0.

**Marking:** 1 each.

**Study guide reference:** W3 §1



**Study explanation:**

The boundary occurs when the score changes sign, i.e. $4x-8=0$, giving $x=2$. At the test point substitute $x=2$ to obtain $s=4(2)-8=0$. The rule is strict: class 1 requires a positive score; negative or zero scores give class 0. Equivalently a zero score has sigmoid probability 0.5 and is assigned class 0 by the course convention.

</details>

#### Q04 — 2 marks

A three-class classifier has logits $(2, 3, 3)$. Find the softmax probabilities to three decimal places.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Exponentiate and normalise by $\sum_j e^{a_j}=47.560$, giving $(0.155,0.422,0.422)$.

**Marking:** 1 for method, 1 for probabilities.

**Study guide reference:** W3 §4



**Study explanation:**

Softmax converts logits into positive probabilities by exponentiating and dividing by the common sum: $p_i=e^{a_i}/\sum_j e^{a_j}$. The three exponentials are approximately 7.389056, 20.085537, 20.085537. Their sum is 47.560130. Divide each exponential separately by this sum, yielding 0.155362, 0.422319, 0.422319 before final rounding. Their unrounded sum is 1. Equal logits produce equal probabilities; the largest logit has the largest probability.

</details>

#### Q05 — 2 marks

Why does a singular design-matrix Gram matrix prevent use of the inverse normal-equation formula? Does that imply there is no least-squares minimiser?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$(X^TX)^{-1}$ does not exist; a least-squares minimiser may still exist, and coefficients may be nonunique.

**Marking:** 1 each.

**Study guide reference:** W2 §4



**Study explanation:**

The inverse solution needs a nonsingular $X^TX$. If columns are dependent, some nonzero v satisfies $Xv=0$, and then $X^TXv=0$. The inverse does not exist, but least squares still has minimisers; adding v to a minimising parameter vector does not alter predictions or the loss.

</details>

#### Q06 — 2 marks

Explain why $b+w_1x+w_2x^2$ can be trained by ordinary linear least squares.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Use fixed features $(1,x,x^2)$. The model is linear in the adjustable coefficients.

**Marking:** 1 each.

**Study guide reference:** W2 §5



**Study explanation:**

For each input use the row $(1,x,x^2)$. Multiplication by $(b,w_1,w_2)^T$ gives the stated polynomial. Although x enters nonlinearly, the unknown coefficients occur only linearly, so the same design-matrix squared-loss equations apply.

</details>

#### Q07 — 2 marks

Why must all parameters in one gradient descent update use derivatives evaluated at the same old parameter values?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

The gradient is defined at a single parameter vector. Recomputing some derivatives after changing other parameters no longer implements that simultaneous gradient step.

**Marking:** 1 each.

**Study guide reference:** W2 §6



**Study explanation:**

The gradient represents the slope of the entire objective at one point in parameter space. Changing one weight before calculating another derivative changes that point and can change the derivative. Compute every component using the saved old forward pass, then update together to implement the stated gradient descent rule.

</details>

#### Q08 — 2 marks

A fully connected network has widths $7\to 5\to 4$. How many trainable parameters, including biases, does each layer have?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

First: $7\times 5+5=40$. Second: $5\times 4+4=24$.

**Marking:** 1 each.

**Study guide reference:** W4 §2; FORMULAS Layer parameters



**Study explanation:**

Each output unit has one weight for every incoming coordinate plus its own bias. Layer 1 has weight matrix $7\times5$, giving $35$ weights, and 5 biases. Layer 2 has weight matrix $5\times4$, giving $20$ weights and 4 biases. In general the affine parameter count is $(d_{in}+1)d_{out}$. The input units themselves do not introduce a separate trainable layer.

</details>

#### Q09 — 2 marks

A ReLU unit has preactivation $a(x)=-4x+0$. Give its activation as a piecewise function and sketch it.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$\phi(x)=0$ for $x\ge 0$ and $-4x+0$ for $x<0$. The breakpoint is $(0,0)$.

Sketch: draw the horizontal zero branch on the stated inactive side and the straight-line active branch, joining at the given breakpoint. The slope is the coefficient of $x$ in the active expression.

**Marking:** 1 for piecewise rule, 1 for correct sketch (breakpoint and slope).

**Study guide reference:** W4 §4



**Study explanation:**

ReLU is $\max(0,a(x))$. Solve $-4x+0=0$ to obtain the breakpoint $x=-0$. The affine argument is positive to the left of this breakpoint because its slope is -4; on that side the output equals the affine function, while on the other side it is zero. At the breakpoint both expressions give zero. Draw a horizontal zero branch and an active straight branch with slope -4, meeting continuously at $(-0,0)$.

</details>

#### Q10 — 2 marks

Why is backpropagation more efficient than independently deriving each parameter derivative?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Many derivatives share intermediate chain-rule factors. Backpropagation calculates and reuses these factors.

**Marking:** 1 each.

**Study guide reference:** W5 §1



**Study explanation:**

Many derivatives involve the same downstream chain-rule factors. Backpropagation starts at the loss and reuses each layer's shared preactivation derivative for its bias, incoming weights and the preceding layer. Deriving each weight's entire path independently repeats that computation unnecessarily.

</details>

#### Q11 — 2 marks

What is saved during a forward pass that is needed during backpropagation through a ReLU layer? Why?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Save preactivations (or their positive/negative mask) and incoming activations; the mask gives local derivatives and incoming activations form weight gradients.

**Marking:** 1 each.

**Study guide reference:** W5 §2



**Study explanation:**

Save the preactivation a (or its positive/nonpositive mask) and the preceding layer's activation. For ReLU the local backward multiplier is 1 for positive a and 0 otherwise under the course convention. This mask gates the incoming derivative; the preceding activations then form the weight-gradient outer product.

</details>

#### Q12 — 2 marks

A PCA covariance matrix has eigenvalues $(9, 4, 1)$. What fraction of the total variance is explained by the first component and by the first two together? Give fractions or three decimal places.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

First: $9/14=0.643$. First two: $13/14=0.929$.

**Marking:** 1 each.

**Study guide reference:** W7 §4



**Study explanation:**

For a covariance matrix, a principal direction has projected variance equal to its eigenvalue. All eigenvalues together give total variance, here $9+4+1=14$. Divide the largest eigenvalue by this total for PC1; for the first two, add their eigenvalues before dividing. This measures retained variance, not a fraction of the number of features or prediction accuracy.

</details>

#### Q13 — 2 marks

Distinguish PCA loadings from PCA scores.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Loadings are the eigenvector weights of original features; scores are observation coordinates in those directions.

**Marking:** 1 each.

**Study guide reference:** W7 §4



**Study explanation:**

A loading or principal direction is an eigenvector in feature space. Its entries specify how original features are combined. A score is the coordinate of a particular centred observation along that direction, $z=x_cp$. Many observations therefore share one loading but have different scores.

</details>

#### Q14 — 2 marks

For $q(z|x)=\mathcal N(1,2^2)$ and $p(z)=\mathcal N(0,1)$, calculate their KL divergence to three decimal places.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$\tfrac12(1^2+2^2-1-\ln(2^2))=1.307$. (The first square is of the mean, including its sign.)

**Marking:** 1 for substitution, 1 for value.

**Study guide reference:** W8 §5



**Study explanation:**

The Gaussian KL formula is $\frac12(\mu^2+\sigma^2-1-\ln\sigma^2)$. The second quantity inside the distribution is variance, so here $\sigma^2=4$ and $\mu^2=1$. The log term is $\ln(4)=1.386294$. Substitute all four terms into the bracket and multiply by one half: the result is 1.306853, then round to three decimals. KL compares the whole posterior distribution with the prior, not a single sampled latent.

</details>

#### Q15 — 2 marks

What two quantities parameterise each Gaussian latent coordinate in a VAE? How does this differ from a deterministic autoencoder?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Mean and variance (or standard deviation); a VAE samples a latent from this distribution rather than outputting one fixed code.

**Marking:** 1 each.

**Study guide reference:** W8 §4



**Study explanation:**

A deterministic AE gives a single code $E(x)$. A Gaussian VAE encoder supplies a mean and a standard deviation (or an equivalent variance/log-variance representation) for each coordinate. A latent is sampled using these quantities, so different samples may be decoded for the same input.

</details>

#### Q16 — 2 marks

Why is the reparameterisation $z=\mu+\sigma\epsilon$ useful in VAE training?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Randomness is isolated in a standard-normal sample independent of the encoder parameters. Gradients through the deterministic transformation can reach the mean and scale.

**Marking:** 1 each.

**Study guide reference:** W8 §4



**Study explanation:**

Write $z=\mu+\sigma\epsilon$ with $\epsilon\sim\mathcal N(0,1)$. For a fixed draw, the path from the encoder outputs to z is differentiable: $\partial z/\partial\mu=1$, $\partial z/\partial\sigma=\epsilon$. The reconstruction-loss signal can therefore reach the encoder without differentiating an opaque random draw.

</details>

#### Q17 — 2 marks

A $32\times 32$ image undergoes a $3\times 3$ convolution with stride 1 and padding 1 on each side, then $2\times 2$ max pooling with stride 2 and no padding. Give the spatial dimensions after each operation.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Convolution: $\lfloor(32+2(1)-3)/1\rfloor+1=32$, so $32\times 32$. Pooling: $16\times 16$.

**Marking:** 1 each.

**Study guide reference:** W9 §2



**Study explanation:**

Use $N_{out}=\lfloor(N+2P-K)/S\rfloor+1$ for each spatial dimension. Padding adds 1 on each side, so the numerator is $32+2(1)-3=31$. Divide by stride 1, floor, and add one, giving 32. The image and kernel are square so both dimensions agree. Pooling now acts on that output, using $\lfloor(32-2)/2\rfloor+1=16$, with no padding. Do not apply the pooling calculation directly to the original image.

</details>

#### Q18 — 2 marks

An ordinary convolution has 5 input channels, 10 output channels and a $5\times 5$ kernel. How many trainable weights and biases are there in total?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Weights: $5\times 10\times 5^2=1250$. Including $10$ biases: $1260$.

**Marking:** 1 for weights, 1 for total.

**Study guide reference:** W9 §2



**Study explanation:**

Each output channel uses a spatial kernel for every input channel, so one filter has $5\cdot5^2=125$ weights. There are 10 such filters, giving $10\cdot125=1250$ weights. Add exactly one bias per output channel, i.e. 10. Spatial reuse means there is not a different parameter for every output pixel. The calculation assumes an ordinary (not depthwise) convolution.

</details>

#### Q19 — 2 marks

Why can a global average pooling layer replace a large flatten-and-dense classifier input?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

It averages each feature map over spatial positions, leaving one value per channel; this greatly reduces the number of inputs to the classifier.

**Marking:** 1 each.

**Study guide reference:** W9 §2



**Study explanation:**

Flattening a $C\times H\times W$ map gives CHW inputs to the classifier. Global average pooling instead averages each channel's H by W entries, producing C inputs. For K outputs the weights decrease from CHWK to CK, with K biases in both cases. This discards detailed spatial arrangement while retaining channel summaries.

</details>

#### Q20 — 2 marks

Why can scrambling all image pixels in a fixed random order damage the inductive bias of a CNN?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Nearby pixels in the scrambled image are no longer necessarily nearby in the original; local shared kernels no longer exploit the original spatial structure.

**Marking:** 1 each.

**Study guide reference:** W9 §3



**Study explanation:**

Small shared kernels assume nearby coordinates form meaningful local patterns, such as edges. A fixed random pixel permutation separates formerly neighbouring pixels and brings unrelated pixels together. The same images may contain the same values, but the CNN's spatial inductive bias no longer fits the arrangement.

</details>

#### Q21 — 2 marks

For self-attention on 6 tokens, $Q$ and $K$ have 4 columns and $V$ has 5 columns. State the shapes of the score matrix and the final attention output.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$QK^T$ has shape $6\times 6$; multiplying attention weights by $V$ gives $6\times 5$.

**Marking:** 1 each.

**Study guide reference:** W11 §4; FORMULAS Dimensions



**Study explanation:**

Rows represent tokens, so Q and K are both $6\times4$ while V is $6\times5$. Multiplying Q by $K^T$ contracts the key dimension: $(6\times4)(4\times6)$ gives $6\times6$. Row-wise softmax keeps this shape. Multiply the resulting attention weights by V, $(6\times6)(6\times5)$, giving $6\times5$. Each token obtains a weighted mixture of value vectors, whose width is the value dimension.

</details>

#### Q22 — 2 marks

What does the attention mask do to forbidden scores? What happens to their softmax weights?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

It sets forbidden scores to $-\infty$; their softmax weights become zero.

**Marking:** 1 each.

**Study guide reference:** W11 §4



**Study explanation:**

Forbidden positions are assigned score $-\infty$ before softmax (or its implementation equivalent). Their exponentials are zero, so no corresponding value contributes to the output. The remaining allowed positions are renormalised to have total weight 1.

</details>

#### Q23 — 2 marks

What is the difference between self-attention and encoder-decoder cross-attention?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Self-attention gets queries, keys and values from the same sequence; cross-attention uses decoder queries and encoder keys/values.

**Marking:** 1 each.

**Study guide reference:** W11 §4



**Study explanation:**

Self-attention uses one sequence to produce Q, K and V. Cross-attention uses queries from one sequence and keys/values from another, as when a decoder retrieves source information from an encoder. The number of query rows and source key rows can differ.

</details>

#### Q24 — 2 marks

Why use multiple attention heads rather than one?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Each head learns different query/key/value maps; multiple patterns can be represented in parallel and combined.

**Marking:** 1 each.

**Study guide reference:** W11 §4



**Study explanation:**

Each head has its own learned projections and calculates a separate weighted value mixture. Different heads can focus on different relationships at once. Concatenating and projecting the outputs lets the next layer combine those distinct mixtures instead of relying on only one set of attention weights.

</details>

#### Q25 — 2 marks

Why are positional embeddings or encodings needed in a transformer?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Attention based only on token content does not inherently describe ordering; positional information lets the model distinguish arrangements.

**Marking:** 1 each.

**Study guide reference:** W11 §4



**Study explanation:**

Dot-product attention itself compares token representations without intrinsically knowing their original order. Positional information distinguishes different arrangements of identical tokens and lets the network learn relationships involving position. A causal mask controls visibility but is not a full replacement for positional information.

</details>

### Section B — Long questions (20 marks)

Answer two of the following three questions. All three model solutions are included.

#### Q1 — principal component analysis (10 marks)

A centred two-feature dataset has sample covariance $C=\begin{pmatrix}4 & 1\\1 & 4\end{pmatrix}$. You may use candidate eigenvectors $(1,1)^T$ and $(1,-1)^T$. The original feature mean is $\mu=(1,1)$ and one original row observation is $x=(3, 1)$.

**(a) [3 marks]** Verify that both candidate vectors are eigenvectors, find their eigenvalues, and normalise the vectors.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

Multiplication gives $C(1,1)^T=5(1,1)^T$ and $C(1,-1)^T=3(1,-1)^T$. Divide each vector by $\sqrt2$.

**Marking:** 1 per eigenpair, 1 normalisation.

**Study guide reference:** W7 §§2–4



**Study explanation:**

For each candidate, compute both coordinates of $Cp$ by row-column multiplication. It is an eigenvector if the result is a scalar multiple of p; that scalar is its eigenvalue. Both candidates have squared norm 2, so divide their entries by $\sqrt2$ for unit vectors. Their dot product is zero, giving orthogonal directions. Here the products are $(5,5)^T$ and $(3,-3)^T$, giving eigenvalues 5 and 3.

</details>

**(b) [2 marks]** Which is the first principal component? Calculate its explained variance fraction.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$p_1=(1,1)^T/\sqrt2$ has the larger eigenvalue. Fraction $=5/8=0.625$.

**Marking:** 1 each.

**Study guide reference:** W7 §§2–4



**Study explanation:**

For a unit eigenvector p, projected variance is $p^TCp=\lambda$. PCA chooses the eigenvector with the greater eigenvalue first. Total variance is the sum of the two eigenvalues, so divide the larger one by that total. The fraction is a measure of variance captured, not classification accuracy.

</details>

**(c) [3 marks]** Centre the given observation, compute its score on PC1, then reconstruct it using PC1 only. Give numerical results to three decimal places.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

$x_c=(2, 0)$. Score $x_cp_1=1.414$. Reconstruction $\hat x=\mu+(x_cp_1)p_1^T=(2, 2)$.

**Marking:** 1 each.

**Study guide reference:** W7 §§2–4



**Study explanation:**

Subtract the supplied feature mean componentwise from x. Compute the scalar score $z=x_cp_1$. Recover the centred approximation $zp_1^T$ by multiplying the score by the unit direction; add the mean to return to original coordinates. Do not add the mean before projecting, and keep the square-root factors exact until the final rounding. The score is $(2+0)/\sqrt2$ and the centred reconstruction has both entries equal to $(2+0)/2=1$. Add 1 to both entries.

</details>

**(d) [2 marks]** Are PCA scores necessarily statistically independent? Explain how ICA differs in its objective.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

No; PCA produces uncorrelated scores, which need not be independent. ICA seeks statistically independent components.

**Marking:** 1 each.

**Study guide reference:** W7 §§2–4



**Study explanation:**

PCA diagonalises covariance, so its scores have zero pairwise covariance. This removes linear association but does not prove statistical independence. ICA instead attempts to recover independent components using information beyond covariance, including non-Gaussianity in the guide's source-separation example.

</details>

#### Q2 — convolutional networks (10 marks)

A CNN receives an image with 2 channels and spatial size $32\times 32$. The first ordinary convolution has 4 output channels, a $3\times3$ kernel, stride 1, padding 1 and biases. It is followed by ReLU, $2\times2$ max pooling (stride 2, no padding), then a three-output affine classifier.

**(a) [2 marks]** Give the channel count and spatial size after convolution and after pooling.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Convolution: $(4,32,32)$; pooling: $(4,16,16)$ (channels, height, width).

**Marking:** 1 each.

**Study guide reference:** W9 §§1–3; W10 §2



**Study explanation:**

For each spatial axis use $N_{out}=\lfloor(N+2P-K)/S\rfloor+1$. Substitute the supplied image width, kernel, stride and padding; the output channel count is set by the number of filters. ReLU changes values, not shape. Apply the pooling size formula to the resulting spatial dimensions with kernel and stride 2 and no padding. Pooling acts within channels, so it preserves their number.

</details>

**(b) [3 marks]** Calculate the number of trainable parameters of the convolution, including biases. Explain why this number does not depend on image width or height.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

Weights $=4\times2\times9=72$; biases $=4$; total $=76$. Local kernels are shared across spatial locations.

**Marking:** 1 weights, 1 total, 1 explanation.

**Study guide reference:** W9 §§1–3; W10 §2



**Study explanation:**

An ordinary output filter has $C_{in}K^2$ weights, because it combines every input channel over a K by K spatial patch. Multiply by the number of output channels and add one bias per output filter. The same weights are reused at every spatial location, so changing image width or height does not create extra learned convolution weights.

</details>

**(c) [3 marks]** Calculate the classifier parameter count if its input is flattened, and if global average pooling is used instead. Include biases in both counts.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

Flatten: input width $16^2\times4=1024$, parameters $=3075$. GAP: 4 inputs, parameters $=15$.

**Marking:** 1 flattened width, 1 flattened total, 1 GAP total.

**Study guide reference:** W9 §§1–3; W10 §2



**Study explanation:**

Flattening combines all C channels and H by W spatial entries into a feature row of length CHW. For three outputs the affine classifier needs $3CHW+3$ parameters. Global average pooling produces one mean per channel, so its input width is C and the classifier needs $3C+3$. The three biases remain in either design.

</details>

**(d) [2 marks]** Explain why an ordinary CNN can exploit spatially local image structure and why scrambling pixels can remove this advantage.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Nearby image pixels contain meaningful local patterns that small shared kernels can detect. Scrambling destroys this local arrangement, so the architecture no longer matches the structure as well.

**Marking:** 1 each.

**Study guide reference:** W9 §§1–3; W10 §2



**Study explanation:**

Natural images have meaningful patterns among neighbouring pixels. A shared local kernel can detect a pattern wherever it occurs rather than learning a different set of weights at each position. A fixed random permutation of pixels destroys much of this spatial arrangement, so the local CNN assumption no longer matches the input as well. The guide's experiments illustrate that architectural fit matters.

</details>

#### Q3 — sparse autoencoders (10 marks)

A sparse autoencoder has four nonnegative hidden activations $h=(1, 0, 2, 0)^T$ and decoder matrix $W_d=\begin{pmatrix}1 & 0 & 0 & 1\\0 & 1 & 1 & -1\end{pmatrix}$. Bias is zero and the input is $x=(2, 1)^T$. The objective is $\|x-W_dh\|_2^2+\lambda\|h\|_1$ with $\lambda=0.5$.

**(a) [3 marks]** Calculate the reconstruction and its summed squared error.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

$\hat x=W_dh=(1, 2)^T$; residual $\hat x-x=(-1, 1)^T$; error $=2$.

**Marking:** 1 reconstruction method, 1 reconstruction, 1 error.

**Study guide reference:** W9 §7; FORMULAS SAE L1 and TopK



**Study explanation:**

The decoder multiplication $W_dh$ is a weighted sum of its columns, with coefficients given by the hidden activations. Zero activations contribute nothing. Form the two-coordinate reconstruction, then subtract x and square and sum the coordinate errors. The reconstruction term ignores residual sign but penalises its magnitude.

</details>

**(b) [3 marks]** Calculate the L1 norm of the hidden code, the total objective and the number of nonzero activations.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

$\|h\|_1=3$. Total $=2+0.5(3)=3.5$. Nonzero count = 2.

**Marking:** 1 each.

**Study guide reference:** W9 §7; FORMULAS SAE L1 and TopK



**Study explanation:**

For a nonnegative code the L1 norm equals the sum of its entries, without cancellation. Multiply it by lambda and add the squared reconstruction error from (a). L0 is a different quantity: count nonzero entries, not their magnitudes. The objective balances reconstruction against activation magnitude; L0 describes how many dictionary features are used.

</details>

**(c) [2 marks]** Why use a wide hidden layer and a sparsity penalty together?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Width gives a large dictionary of candidate feature directions; sparsity encourages each observation to use only a small subset.

**Marking:** 1 each.

**Study guide reference:** W9 §7; FORMULAS SAE L1 and TopK



**Study explanation:**

Overcompleteness supplies many candidate decoder directions even when the input dimension is small. A sparsity penalty discourages using all of them for every example, favouring a small set of active directions. Width and sparsity therefore play complementary roles, unlike an unconstrained wide autoencoder that might copy its inputs.

</details>

**(d) [2 marks]** Describe one way to investigate whether an individual feature is interpretable, and why reconstruction quality must also be monitored.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Inspect the inputs with the strongest activation for common properties. Sparse but inaccurate codes may fail to capture the input, so monitor reconstruction as well.

**Marking:** 1 each.

**Study guide reference:** W9 §7; FORMULAS SAE L1 and TopK



**Study explanation:**

Inspect inputs producing a large activation for a given unit and look for a shared characteristic. Alternatively intervene on its decoder direction and inspect resulting model behaviour. A sparse but badly reconstructing code may discard substantial information, so interpretability/sparsity should be assessed alongside reconstruction quality rather than by active counts alone.

</details>

---

## Mock 04

### Section A — Short questions (50 marks)

Answer all 25 questions. Each question is worth 2 marks.

#### Q01 — 2 marks

A regression model $f(x)=ax$ is fitted by summed squared loss to inputs $(1, 2, 3)$ and targets $(4, 9, 11)$. Find $a$ (give an exact fraction or round to three decimal places).

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$a=\sum x_i y_i/\sum x_i^2=55/14=3.929$.

**Marking:** 1 for method, 1 for value.

**Study guide reference:** W2 §3



**Study explanation:**

With no intercept, minimise $L(a)=\sum_i(ax_i-y_i)^2$. Its derivative is $2\sum_i x_i(ax_i-y_i)$ by the chain rule. Set it to zero to obtain $a\sum_i x_i^2=\sum_i x_i y_i$. Here the denominator is $1^2+2^2+3^2=14$, and the numerator is $1(4)+2(9)+3(11)=55$. Dividing gives $55/14\approx3.929$. The quadratic coefficient is positive, so this is a minimum. Do not introduce an intercept when the model is explicitly $ax$.

</details>

#### Q02 — 2 marks

For $F(u,v)=5u^2+9uv+v^2$, evaluate the two partial derivatives at $(u,v)=(2,-1)$.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$\partial_u F=10u+9v=11$; $\partial_v F=9u+2v=16$.

**Marking:** 1 each.

**Study guide reference:** W1 §4



**Study explanation:**

When differentiating with respect to u, treat v as constant; the $v^2$ term contributes zero, so $\partial_u F=10u+9v$. When differentiating with respect to v, the $u^2$ term contributes zero, giving $\partial_v F=9u+2v$. Substitute $u=2,v=-1$: the two values are $10(2)+9(-1)=11$ and $9(2)+2(-1)=16$. Collect these in the gradient column in the order u, v.

</details>

#### Q03 — 2 marks

A binary classifier assigns probability $0.64$ to class 1. Compute its cross-entropy loss for true labels 1 and 0, to three decimal places.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

For 1: $-\ln(0.64)=0.446$. For 0: $-\ln(0.36)=1.022$.

**Marking:** 1 each.

**Study guide reference:** W3 §2



**Study explanation:**

The binary loss is $-y\ln p-(1-y)\ln(1-p)$. When y=1 the second term is zero, so the true-class probability is 0.64 and the loss is $-\ln(0.64)=0.446287$. When y=0 the first term vanishes; the true-class probability is $1-0.64=0.36$ and the loss is $-\ln(0.36)=1.021651$. The incorrect high-confidence prediction is penalised more strongly. Use natural logarithms.

</details>

#### Q04 — 2 marks

A three-class classifier has logits $(0, 0, -1)$. Find the softmax probabilities to three decimal places.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Exponentiate and normalise by $\sum_j e^{a_j}=2.368$, giving $(0.422,0.422,0.155)$.

**Marking:** 1 for method, 1 for probabilities.

**Study guide reference:** W3 §4



**Study explanation:**

Softmax converts logits into positive probabilities by exponentiating and dividing by the common sum: $p_i=e^{a_i}/\sum_j e^{a_j}$. The three exponentials are approximately 1.000000, 1.000000, 0.367879. Their sum is 2.367879. Divide each exponential separately by this sum, yielding 0.422319, 0.422319, 0.155362 before final rounding. Their unrounded sum is 1. Equal logits produce equal probabilities; the largest logit has the largest probability.

</details>

#### Q05 — 2 marks

Why can a gradient descent iteration increase the loss even though it moves opposite to the gradient?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

The negative gradient is a local downhill direction; a large finite step may overshoot the minimum or enter a region with larger loss.

**Marking:** 1 each.

**Study guide reference:** W2 §6



**Study explanation:**

The negative gradient predicts a decrease locally: for a sufficiently small step, the linear approximation gives change $-\eta\|\nabla L\|^2$. With a large finite step the higher-order change can dominate; the update may overshoot the minimum and end at a higher loss. The learning rate matters.

</details>

#### Q06 — 2 marks

In PyTorch, why can subtracting a target tensor of shape $(N,)$ from predictions of shape $(N,1)$ produce a wrong loss?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Broadcasting aligns trailing axes and produces shape $(N,N)$, rather than one residual per observation. Make the two shapes agree.

**Marking:** 1 for shape, 1 for explanation/fix.

**Study guide reference:** W2 §7



**Study explanation:**

Broadcasting aligns dimensions from the right. $(N,1)-(N,)$ is treated like $(N,1)-(1,N)$, producing an $N\times N$ array of pairwise differences, rather than N matched residuals. Reshape the labels to $(N,1)$ or both to $(N,)$ before subtracting.

</details>

#### Q07 — 2 marks

Explain the difference between stack and cat when combining tensors.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Stack inserts a new axis; cat concatenates along an existing axis.

**Marking:** 1 each.

**Study guide reference:** W2 §7



**Study explanation:**

Concatenation joins tensors along an axis that already exists, increasing that axis's length. Stacking creates a new axis indexing the input tensors. For two $(2,3)$ arrays, concatenating along 0 gives $(4,3)$ while stacking along 0 gives $(2,2,3)$.

</details>

#### Q08 — 2 marks

A fully connected network has widths $8\to 6\to 2$. How many trainable parameters, including biases, does each layer have?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

First: $8\times 6+6=54$. Second: $6\times 2+2=14$.

**Marking:** 1 each.

**Study guide reference:** W4 §2; FORMULAS Layer parameters



**Study explanation:**

Each output unit has one weight for every incoming coordinate plus its own bias. Layer 1 has weight matrix $8\times6$, giving $48$ weights, and 6 biases. Layer 2 has weight matrix $6\times2$, giving $12$ weights and 2 biases. In general the affine parameter count is $(d_{in}+1)d_{out}$. The input units themselves do not introduce a separate trainable layer.

</details>

#### Q09 — 2 marks

A hidden layer takes row $x=(4, -1)$, $W=\begin{pmatrix}1 & -1\\2 & 1\end{pmatrix}$ and $b=(-1, 2)$. Compute $a=xW+b$ and $\phi=\mathrm{ReLU}(a)$.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$a=(1, -3)$ and $\phi=(1, 0)$.

**Marking:** 1 each.

**Study guide reference:** W4 §2



**Study explanation:**

Use row-column multiplication: the first preactivation is $4(1)+(-1)(2)-1=1$, and the second is $4(-1)+(-1)(1)+2=-3$. Add each bias only once. Apply ReLU to each coordinate separately: $\max(0,1)=1$ and $\max(0,-3)=0$. Preactivation and activation are distinct arrays of the same shape.

</details>

#### Q10 — 2 marks

For one observation, why does a zero input coordinate cause an entire row of a layer weight gradient to vanish?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

The weight gradient is the outer product of the layer input transpose and the preactivation derivative. A zero input coordinate multiplies every entry of that row by zero.

**Marking:** 1 each.

**Study guide reference:** W5 §2



**Study explanation:**

In row notation the weight gradient is $x^Tg$ and entry ij is $x_i g_j$. When one input coordinate is zero, every product in its row is zero even if all the output derivatives are nonzero. This is different from an inactive output ReLU, which blocks a column.

</details>

#### Q11 — 2 marks

For one observation, why does an inactive hidden ReLU cause a column of the incoming weight gradient to vanish?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Its preactivation derivative is zero; the corresponding column of the outer product with the input is therefore zero.

**Marking:** 1 each.

**Study guide reference:** W5 §2



**Study explanation:**

For incoming weights, $\partial L/\partial W_{ij}=x_i g_j$. The local derivative for hidden unit j is multiplied by its ReLU step, which is zero when inactive. Thus $g_j=0$ and every incoming weight in column j receives zero derivative for that observation.

</details>

#### Q12 — 2 marks

A PCA covariance matrix has eigenvalues $(10, 5, 1)$. What fraction of the total variance is explained by the first component and by the first two together? Give fractions or three decimal places.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

First: $10/16=0.625$. First two: $15/16=0.938$.

**Marking:** 1 each.

**Study guide reference:** W7 §4



**Study explanation:**

For a covariance matrix, a principal direction has projected variance equal to its eigenvalue. All eigenvalues together give total variance, here $10+5+1=16$. Divide the largest eigenvalue by this total for PC1; for the first two, add their eigenvalues before dividing. This measures retained variance, not a fraction of the number of features or prediction accuracy.

</details>

#### Q13 — 2 marks

Why are principal components ordered by eigenvalue? What does the first component maximise?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Eigenvalues give component variances; the first component maximises variance among unit directions.

**Marking:** 1 each.

**Study guide reference:** W7 §4



**Study explanation:**

For a unit direction p the variance of its projected centred data is $p^TCp$. The largest eigenvalue gives the maximum of this quantity, with its eigenvector as a maximising direction. Ordering by decreasing eigenvalues ranks components by the variance they explain.

</details>

#### Q14 — 2 marks

A VAE uses $\mu=2$ and $\sigma=1.5$. For a sampled $\epsilon=1.5$, compute $z$ and state which distribution $\epsilon$ is sampled from.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$z=\mu+\sigma\epsilon=4.25$. $\epsilon\sim\mathcal N(0,1)$.

**Marking:** 1 each.

**Study guide reference:** W8 §4



**Study explanation:**

The encoder gives mean mu and standard deviation sigma. Reparameterisation separates the randomness into a standard-normal draw epsilon, independent of these encoder outputs. Substitute in $z=\mu+\sigma\epsilon$: $2+1.5(1.5)=4.25$. Epsilon has mean zero and variance one; multiplying it by sigma scales the noise and adding mu shifts the resulting latent. Sigma is not squared in this sampling formula.

</details>

#### Q15 — 2 marks

What distribution does the VAE KL regulariser compare with the encoder distribution? Why is this useful?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

It compares with the latent prior, usually standard normal. It encourages a latent distribution that can be sampled for generation.

**Marking:** 1 each.

**Study guide reference:** W8 §5



**Study explanation:**

For each x the encoder gives $q_\phi(z|x)$, while the prior is normally $p(z)=\mathcal N(0,I)$. The KL term penalises differences between these distributions. Encouraging overlap with the prior makes random prior samples more likely to fall in regions the decoder has encountered during training.

</details>

#### Q16 — 2 marks

What does the reconstruction term of the ELBO reward, and what does the KL term penalise?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Expected decoder log-likelihood rewards reconstructing the input from the latent. KL penalises divergence of the approximate posterior from the prior.

**Marking:** 1 each.

**Study guide reference:** W8 §6



**Study explanation:**

The ELBO is maximised: its expected log-likelihood term rewards the decoder assigning high probability to the observed x, while the subtracted KL penalises approximate posteriors that deviate from the prior. Maximising reconstruction alone could leave irregular, separated latent codes unsuitable for prior sampling.

</details>

#### Q17 — 2 marks

A $36\times 36$ image undergoes a $5\times 5$ convolution with stride 2 and padding 2 on each side, then $2\times 2$ max pooling with stride 2 and no padding. Give the spatial dimensions after each operation.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Convolution: $\lfloor(36+2(2)-5)/2\rfloor+1=18$, so $18\times 18$. Pooling: $9\times 9$.

**Marking:** 1 each.

**Study guide reference:** W9 §2



**Study explanation:**

Use $N_{out}=\lfloor(N+2P-K)/S\rfloor+1$ for each spatial dimension. Padding adds 2 on each side, so the numerator is $36+2(2)-5=35$. Divide by stride 2, floor, and add one, giving 18. The image and kernel are square so both dimensions agree. Pooling now acts on that output, using $\lfloor(18-2)/2\rfloor+1=9$, with no padding. Do not apply the pooling calculation directly to the original image.

</details>

#### Q18 — 2 marks

An ordinary convolution has 6 input channels, 12 output channels and a $3\times 3$ kernel. How many trainable weights and biases are there in total?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Weights: $6\times 12\times 3^2=648$. Including $12$ biases: $660$.

**Marking:** 1 for weights, 1 for total.

**Study guide reference:** W9 §2



**Study explanation:**

Each output channel uses a spatial kernel for every input channel, so one filter has $6\cdot3^2=54$ weights. There are 12 such filters, giving $12\cdot54=648$ weights. Add exactly one bias per output channel, i.e. 12. Spatial reuse means there is not a different parameter for every output pixel. The calculation assumes an ordinary (not depthwise) convolution.

</details>

#### Q19 — 2 marks

What is the purpose of the addition $x+F(x)$ in a residual block? When is this addition valid?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

It lets the block learn a residual change while retaining an identity path; the two tensors must have compatible matching shapes (or a projection is needed).

**Marking:** 1 each.

**Study guide reference:** W10 §2



**Study explanation:**

The identity skip provides a direct path for the input, so the learned branch can focus on a residual transformation and gradients can propagate along the skip. Elementwise addition requires x and F(x) to have compatible shapes (or an appropriate projection to align them).

</details>

#### Q20 — 2 marks

What are the two operations in a depthwise separable convolution?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Depthwise spatial filtering acts separately on each input channel; pointwise 1 by 1 convolution mixes channels.

**Marking:** 1 each.

**Study guide reference:** W10 §2



**Study explanation:**

Depthwise convolution applies a spatial kernel separately to each input channel, without mixing channels. Pointwise convolution uses $1\times1$ kernels to combine the channels at each position. Factoring these operations reduces weights compared with a full spatial kernel for every input-output channel pair.

</details>

#### Q21 — 2 marks

An autoregressive language model assigns the three successive observed tokens conditional probabilities $(0.5, 0.26, 0.8)$. Calculate the joint probability and its negative natural logarithm (give the latter to three decimal places).

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Joint probability $=0.5\times 0.26\times 0.8=0.1040$. Negative log $=2.263$.

**Marking:** 1 each.

**Study guide reference:** W11 §5; FORMULAS Autoregressive factorisation



**Study explanation:**

Autoregressive modelling factorises the probability into conditional probabilities: $p(w_1,w_2,w_3)=p(w_1)p(w_2|w_1)p(w_3|w_1,w_2)$. Multiply the given numbers, $0.5\times0.26\times0.8=0.104000$. Negative natural logarithm gives $-\ln(0.104000)=2.263364$. Equivalently, add the three individual negative log probabilities. These are observed-token probabilities at successive positions, not three alternative classes to sum.

</details>

#### Q22 — 2 marks

Why can keys and values at earlier positions be cached in a causal transformer?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Earlier positions cannot attend to newly appended tokens, so their computed keys/values remain unchanged; reuse avoids recomputing them.

**Marking:** 1 each.

**Study guide reference:** W10 §6



**Study explanation:**

At earlier position i, the causal mask forbids every position j greater than i. Appending a token cannot affect its already computed representation, so earlier projected keys and values remain valid. Only the new token's representations and its attention to the stored history need be computed.

</details>

#### Q23 — 2 marks

What is the computational benefit and cost of a KV cache?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

It avoids recomputing previous keys/values during generation; storing them consumes memory.

**Marking:** 1 each.

**Study guide reference:** W10 §6



**Study explanation:**

The cache stores previously computed K and V tensors so they do not have to be recomputed for every generated token. A new query still compares with the stored keys and mixes stored values; memory usage grows with sequence length. Caching saves computation but not all attention work.

</details>

#### Q24 — 2 marks

Distinguish tokenisation and embedding.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Tokenisation converts text into discrete token IDs; embedding maps these IDs to learned numeric vectors.

**Marking:** 1 each.

**Study guide reference:** W11 §1



**Study explanation:**

Tokenisation maps a text string into a sequence of discrete vocabulary IDs. Embedding then maps each ID to a learned continuous vector. The first determines sequence length and vocabulary representation; the second supplies the numerical features that the model can process.

</details>

#### Q25 — 2 marks

What does a single merge step of byte-pair encoding do? Why use subword tokens?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

It merges a frequent adjacent token pair; subwords balance vocabulary size and representation of rare words.

**Marking:** 1 each.

**Study guide reference:** W11 §1



**Study explanation:**

BPE counts adjacent token pairs in the training corpus, merges the most frequent pair into one new token, and records the merge. Repeating the process builds subword units. Compared with only characters, these can shorten sequences while avoiding the need for a separate vocabulary entry for every possible word.

</details>

### Section B — Long questions (20 marks)

Answer two of the following three questions. All three model solutions are included.

#### Q1 — linear regression (10 marks)

Fit the affine model $f(x)=b+ax$ by minimising summed squared error. The training inputs are $x=(-1, 0, 1)$ and the corresponding targets are $y=(0, 0, 6)$. Use $\theta=(b,a)^T$.

**(a) [2 marks]** Write the design matrix $X$ and target column $y$.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$X=\begin{pmatrix}1 & -1\\1 & 0\\1 & 1\end{pmatrix}$, $y=\begin{pmatrix}0\\0\\6\end{pmatrix}$.

**Marking:** 1 each.

**Study guide reference:** W2 §§2–6



**Study explanation:**

The affine model has two parameters in the specified order, so each row of X is $(1,x_i)$. The first column multiplies the intercept and the second the slope. Keep target values in a separate column in the same observation order; this makes $X\theta$ the column of predictions.

</details>

**(b) [3 marks]** Compute $X^TX$ and $X^Ty$, and solve the normal equations for $\theta$.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

$X^TX=\begin{pmatrix}3 & 0\\0 & 2\end{pmatrix}$, $X^Ty=\begin{pmatrix}6\\6\end{pmatrix}$. Solving gives $\theta=\begin{pmatrix}2\\3\end{pmatrix}$.

**Marking:** 1 each matrix/product, 1 solution.

**Study guide reference:** W2 §§2–6



**Study explanation:**

The objective is $L=(X\theta-y)^T(X\theta-y)$, so $\nabla L=2X^T(X\theta-y)$. At a minimiser this is zero. The Gram matrix has entries $N,\sum x_i,\sum x_i,\sum x_i^2$ in row order, and the right side is $(\sum y_i,\sum x_iy_i)^T$. Here the inputs are centred, so $\sum x_i=0$ and the equations separate: divide the first right-hand entry by 3 for b and the second by 2 for a. The positive diagonal entries also establish invertibility. Here the right-hand entries are $(0)+(0)+(6)=6$ and $(-1)(0)+0(0)+1(6)=6$. Thus $b=6/3=2$ and $a=6/2=3$.

</details>

**(c) [2 marks]** Compute the residuals and summed loss at the optimum.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$r=X\theta-y=(-1, 2, -1)$ (as a column); $L=6$.

**Marking:** 1 each.

**Study guide reference:** W2 §§2–6



**Study explanation:**

Evaluate the fitted line at each of the three inputs: the predictions are $(b-a,b,b+a)^T$. Subtract the matching targets, using the tutor's prediction-minus-target convention. Square each resulting residual, then add them; there is no division by 3 for the specified summed loss. Opposite residual signs do not cancel after squaring. The prediction column is $(-1, 2, 5)^T$. Subtract $(0, 0, 6)^T$ entry by entry to obtain the residuals in the model answer; their squares sum to 6.

</details>

**(d) [3 marks]** From $\theta=(0,0)^T$, compute the summed loss gradient and one gradient descent update with $\eta=0.1$.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

$\nabla L=2X^T(X\theta-y)=-2X^Ty=\begin{pmatrix}-12\\-12\end{pmatrix}$. The update is $\theta_{new}=\begin{pmatrix}1.2\\1.2\end{pmatrix}$.

**Marking:** 1 formula, 1 gradient, 1 update.

**Study guide reference:** W2 §§2–6



**Study explanation:**

At the zero parameter vector, all predictions are zero, so $r=-y$. The gradient therefore equals $-2X^Ty$ from part (b). Multiply both gradient entries by the learning rate and subtract from the original zero vector. This is one simultaneous step, not the analytic optimum; its result need not equal the normal-equation solution. Specifically, $\theta_{new}=(0,0)^T-0.1(-12, -12)^T=(1.2, 1.2)^T$.

</details>

#### Q2 — causal self-attention (10 marks)

Three token embeddings are $x_1=(1, 1)$, $x_2=(2, 1)$ and $x_3=(0, 1)$. Use a single attention head, identity query, key and value maps, and ignore the $1/\sqrt d$ scaling. Rows are queries; columns are keys.

**(a) [3 marks]** Calculate the $3\times3$ raw score matrix $S=QK^T$.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

$S=\begin{pmatrix}2 & 3 & 1\\3 & 5 & 1\\1 & 1 & 1\end{pmatrix}$.

**Marking:** 3 for correct matrix; deduct 1 per incorrect entry, minimum 0.

**Study guide reference:** W9 §6; W10 §6; W11 §4



**Study explanation:**

Because all three projection matrices are identity, Q, K and V are just the supplied embeddings in rows. The entry $S_{ij}$ is the dot product of embedding i with embedding j. Diagonal entries are squared lengths and off-diagonal entries are pairwise inner products; S is symmetric in this special identity-map example. There is no scaling in this question. For example, the first row consists of $x_1\cdot x_1=2$, $x_1\cdot x_2=3$ and $x_1\cdot x_3=1$. Compute the remaining rows by the same rule.

</details>

**(b) [2 marks]** State which entries the causal mask removes and explain why.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$S_{12},S_{13},S_{23}$ become $-\infty$ so their weights are zero. Later tokens must not leak into earlier next-token predictions.

**Marking:** 1 entries, 1 explanation.

**Study guide reference:** W9 §6; W10 §6; W11 §4



**Study explanation:**

Rows index the querying position and columns index the attended position. Position 1 cannot see 2 or 3, and position 2 cannot see 3; position 3 can see all three. Replace forbidden entries with negative infinity before row-wise softmax. Their exponentials become zero, preventing future-token information from entering an earlier prediction.

</details>

**(c) [3 marks]** Calculate the attention output at positions 1 and 2, to three decimal places.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

Position 1 attends only to itself: $(1, 1)$. Position 2 weights $(0.119,0.881)$ on tokens 1 and 2, giving $(1.881,1.000)$.

**Marking:** 1 position 1, 1 weights, 1 position 2.

**Study guide reference:** W9 §6; W10 §6; W11 §4



**Study explanation:**

For the first row only one score survives, so its exponential divided by itself equals 1 and the output is $v_1=x_1$. For the second row, use $D=e^{S_{21}}+e^{S_{22}}$ and weights $e^{S_{21}}/D$ and $e^{S_{22}}/D$. Multiply each weight by its whole value vector and add componentwise. The third weight is zero. Keep full precision until rounding the final coordinates. The allowed scores are $(3, 5)$, so the denominator is $e^{3}+e^{5}$. The unrounded output is approximately $(1.8808, 1)$. This explains the rounded values in the answer.

</details>

**(d) [2 marks]** Explain how the score-matrix size grows with sequence length and why earlier keys and values can be cached at generation time.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

For $n$ tokens there are $n^2$ entries. Causal masking makes earlier representations independent of appended future tokens, so earlier keys and values can be reused.

**Marking:** 1 each.

**Study guide reference:** W9 §6; W10 §6; W11 §4



**Study explanation:**

The score matrix has one entry for every ordered query-key pair, so with n positions it has $n^2$ entries. Doubling n quadruples this count. During autoregressive generation, earlier causal representations cannot depend on tokens appended later, so store their projected keys and values. The new query still attends to the history, and the cache requires growing memory.

</details>

#### Q3 — vision architectures (10 marks)

A vision system uses an ordinary $3\times 3$ convolution with 4 input channels and 8 output channels. Compare it to a depthwise spatial convolution (one filter per input channel) followed by a pointwise convolution with 8 outputs. Ignore biases.

**(a) [3 marks]** Calculate the weight counts for the ordinary and depthwise-separable alternatives.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

Ordinary: $3^2\times 4\times 8=288$. Depthwise: $3^2\times 4=36$; pointwise: $4\times 8=32$; total $68$.

**Marking:** 1 ordinary, 1 depthwise and pointwise counts, 1 total.

**Study guide reference:** W10 §§2–4



**Study explanation:**

For ordinary convolution, every output channel has a spatial kernel for every input channel, giving $K^2C_{in}C_{out}$ weights. For depthwise-separable convolution, depthwise filtering uses $K^2C_{in}$ weights and pointwise channel mixing uses $C_{in}C_{out}$. Add these latter terms. The question asks for weights, not biases; keep the two conventions distinct.

</details>

**(b) [2 marks]** Explain the purpose of a residual connection $y=x+F(x)$ and the shape requirement.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

It allows learning a residual transformation while preserving an identity path. The shapes must match for addition (or a projection must make them compatible).

**Marking:** 1 each.

**Study guide reference:** W10 §§2–4



**Study explanation:**

A residual block adds an identity path to a learned transformation: $y=x+F(x)$. It can retain the input while learning an adjustment, and the backward chain includes a direct gradient contribution from the identity path. Addition is coordinatewise, so the shapes must match or be made compatible by a projection.

</details>

**(c) [3 marks]** The system must find multiple objects and return a separate pixel mask for each. Name the task, identify a suitable architecture from the lectures and explain its additional prediction.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

Instance segmentation. Mask R-CNN is suitable; in addition to boxes and classes it predicts a mask for each instance.

**Marking:** 1 task, 1 architecture, 1 explanation.

**Study guide reference:** W10 §§2–4



**Study explanation:**

Multiple objects with individual pixel masks require instance segmentation, not image classification or semantic segmentation alone. Mask R-CNN extends a two-stage detector with a mask prediction branch for each detected instance. It therefore returns more than a class and a bounding rectangle: it estimates the object's pixel-level extent.

</details>

**(d) [2 marks]** Contrast GAN generation with a denoising autoencoder training objective.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

A GAN learns a generator from random latents through competition with a discriminator. A denoising AE reconstructs clean inputs from corrupted versions.

**Marking:** 1 each.

**Study guide reference:** W10 §§2–4



**Study explanation:**

GAN training is adversarial: random latents enter a generator and the discriminator distinguishes real and generated examples, supplying a learning signal. A denoising AE instead takes a corrupted observed input and predicts its clean counterpart using a reconstruction objective. The two objectives differ in both the source of input and the criterion for training.

</details>

---

## Mock 05

### Section A — Short questions (50 marks)

Answer all 25 questions. Each question is worth 2 marks.

#### Q01 — 2 marks

A least-squares predictor has no input and always predicts $b$. The targets are $(6, 8, 10, 12)$. Find the optimal $b$.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

The optimal constant is the target mean: $b=9$.

**Marking:** 1 for mean, 1 for value.

**Study guide reference:** W2 §3



**Study explanation:**

The same prediction b is used for every target, so $L(b)=\sum_i(b-y_i)^2$. Differentiating gives $L\prime(b)=2\sum_i(b-y_i)=2(4b-36)$. Setting the derivative to zero gives $b=36/4=9$. The coefficient of $b^2$ is positive, so this stationary point is the global minimum, not a maximum. This explains why the mean is optimal for squared loss.

</details>

#### Q02 — 2 marks

For $L(w)=6w^2$, take one gradient descent step from $w=5$ using $\eta=0.1$. Give the derivative and the new $w$.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$L\prime(w)=12w$, giving $60$ at the old point. $w_{new}=5-0.1(60)=-1$.

**Marking:** 1 each.

**Study guide reference:** W2 §6



**Study explanation:**

Use the power rule to differentiate $L(w)=6w^2$, giving $L\prime(w)=12w$. The derivative must be evaluated at the old weight 5, giving $12(5)=60$. Gradient descent subtracts the derivative times the learning rate: $5-0.1(60)=-1$. The sign matters: do not add the gradient. A single finite step is not necessarily the minimum or even a reduction in loss if the learning rate is large.

</details>

#### Q03 — 2 marks

A binary classifier uses score $s=6x-18$ and the course rule $h=1$ only when $s>0$. Find the boundary and the label at $x=4$.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Solve $s=0$, giving $x=3$. The score at the test point is $6$, so the label is 1.

**Marking:** 1 each.

**Study guide reference:** W3 §1



**Study explanation:**

The boundary occurs when the score changes sign, i.e. $6x-18=0$, giving $x=3$. At the test point substitute $x=4$ to obtain $s=6(4)-18=6$. The rule is strict: class 1 requires a positive score; negative or zero scores give class 0. Equivalently a zero score has sigmoid probability 0.5 and is assigned class 0 by the course convention.

</details>

#### Q04 — 2 marks

A three-class classifier has logits $(1, 1, 0)$. Find the softmax probabilities to three decimal places.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Exponentiate and normalise by $\sum_j e^{a_j}=6.437$, giving $(0.422,0.422,0.155)$.

**Marking:** 1 for method, 1 for probabilities.

**Study guide reference:** W3 §4



**Study explanation:**

Softmax converts logits into positive probabilities by exponentiating and dividing by the common sum: $p_i=e^{a_i}/\sum_j e^{a_j}$. The three exponentials are approximately 2.718282, 2.718282, 1.000000. Their sum is 6.436564. Divide each exponential separately by this sum, yielding 0.422319, 0.422319, 0.155362 before final rounding. Their unrounded sum is 1. Equal logits produce equal probabilities; the largest logit has the largest probability.

</details>

#### Q05 — 2 marks

Why might moving many small tensor operations to a GPU fail to make a program faster?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Transfers and kernel dispatch have overhead; small operations may not exploit enough parallel computation to offset it.

**Marking:** 1 each.

**Study guide reference:** W2 §8



**Study explanation:**

GPU execution can be asynchronous and launching operations or moving data incurs overhead. Tiny operations may do too little arithmetic to offset that overhead and may not use much of the available parallel hardware. Timing must synchronise when needed to measure actual completion rather than just dispatch.

</details>

#### Q06 — 2 marks

How does the intercept affect the decision boundary of an affine binary classifier? How do the weights affect it?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

The intercept shifts the boundary; the weights determine its orientation (assuming nonzero weights).

**Marking:** 1 each.

**Study guide reference:** W3 §1



**Study explanation:**

The boundary is $b+xw=0$. With fixed w, varying b shifts the boundary along its normal direction. The weight vector gives the direction perpendicular to the boundary and the relative influence of features on the score; its magnitude affects the score scale. Classification uses the sign, not the raw distance alone.

</details>

#### Q07 — 2 marks

Why is the mistake count unsuitable as a gradient descent objective? Why use logistic loss instead?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Mistake count is piecewise constant with jumps, giving no useful local gradient. Logistic loss is a smooth surrogate.

**Marking:** 1 each.

**Study guide reference:** W3 §2



**Study explanation:**

Mistake count changes only when a score crosses a decision threshold; within a region of fixed predictions its derivative gives no useful descent direction. Logistic loss is a smooth confidence-dependent surrogate with computable derivatives. It gives a training signal even when the predicted labels stay the same.

</details>

#### Q08 — 2 marks

A fully connected network has widths $9\to 3\to 3$. How many trainable parameters, including biases, does each layer have?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

First: $9\times 3+3=30$. Second: $3\times 3+3=12$.

**Marking:** 1 each.

**Study guide reference:** W4 §2; FORMULAS Layer parameters



**Study explanation:**

Each output unit has one weight for every incoming coordinate plus its own bias. Layer 1 has weight matrix $9\times3$, giving $27$ weights, and 3 biases. Layer 2 has weight matrix $3\times3$, giving $9$ weights and 3 biases. In general the affine parameter count is $(d_{in}+1)d_{out}$. The input units themselves do not introduce a separate trainable layer.

</details>

#### Q09 — 2 marks

A ReLU unit has preactivation $a(x)=6x-6$. Give its activation as a piecewise function and sketch it.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$\phi(x)=0$ for $x\le 1$ and $6x-6$ for $x>1$. The breakpoint is $(1,0)$.

Sketch: draw the horizontal zero branch on the stated inactive side and the straight-line active branch, joining at the given breakpoint. The slope is the coefficient of $x$ in the active expression.

**Marking:** 1 for piecewise rule, 1 for correct sketch (breakpoint and slope).

**Study guide reference:** W4 §4



**Study explanation:**

ReLU is $\max(0,a(x))$. Solve $6x-6=0$ to obtain the breakpoint $x=1$. The affine argument is positive to the right of this breakpoint because its slope is 6; on that side the output equals the affine function, while on the other side it is zero. At the breakpoint both expressions give zero. Draw a horizontal zero branch and an active straight branch with slope 6, meeting continuously at $(1,0)$.

</details>

#### Q10 — 2 marks

What is the effect of calling `loss.backward()` twice without clearing gradients in PyTorch? Does it update the parameters?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Leaf gradient buffers accumulate contributions from both calls (assuming each backward can be executed). Backward does not itself update parameters.

**Marking:** 1 each.

**Study guide reference:** W5 §5



**Study explanation:**

Calling backward accumulates derivatives into the existing gradient buffers. If a second call is valid and contributes the same derivative, the stored gradient doubles. It does not itself perform gradient descent; the parameter update is a separate operation.

</details>

#### Q11 — 2 marks

Why put a manual weight update inside `torch.no_grad()`? Why must gradients be cleared before the next backward pass?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

The update should not become part of the differentiation graph; otherwise accumulated old gradients would contaminate the next gradient.

**Marking:** 1 each.

**Study guide reference:** W5 §5



**Study explanation:**

The update is an optimisation operation, not part of the loss's forward computational graph. Disabling gradient recording prevents tracking it as part of that graph. Gradients accumulate by default, so clearing them before the next independent backward calculation prevents old gradients from contaminating the new step.

</details>

#### Q12 — 2 marks

A PCA covariance matrix has eigenvalues $(11, 6, 1)$. What fraction of the total variance is explained by the first component and by the first two together? Give fractions or three decimal places.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

First: $11/18=0.611$. First two: $17/18=0.944$.

**Marking:** 1 each.

**Study guide reference:** W7 §4



**Study explanation:**

For a covariance matrix, a principal direction has projected variance equal to its eigenvalue. All eigenvalues together give total variance, here $11+6+1=18$. Divide the largest eigenvalue by this total for PC1; for the first two, add their eigenvalues before dividing. This measures retained variance, not a fraction of the number of features or prediction accuracy.

</details>

#### Q13 — 2 marks

Why may two PCA programs return eigenvectors with opposite signs but equivalent results?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Both signs satisfy the same eigenvector equation; the corresponding scores flip sign while the direction and explained variance stay unchanged.

**Marking:** 1 each.

**Study guide reference:** W7 §4



**Study explanation:**

If $Cp=\lambda p$, then $C(-p)=\lambda(-p)$. Changing the sign reverses the score coordinate $x_cp$, but reconstruction multiplies that score by the same reversed direction, leaving their product unchanged. Eigenvectors are directions, not uniquely signed vectors.

</details>

#### Q14 — 2 marks

For $q(z|x)=\mathcal N(-1,2.5^2)$ and $p(z)=\mathcal N(0,1)$, calculate their KL divergence to three decimal places.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$\tfrac12((-1)^2+2.5^2-1-\ln(2.5^2))=2.209$. (The first square is of the mean, including its sign.)

**Marking:** 1 for substitution, 1 for value.

**Study guide reference:** W8 §5



**Study explanation:**

The Gaussian KL formula is $\frac12(\mu^2+\sigma^2-1-\ln\sigma^2)$. The second quantity inside the distribution is variance, so here $\sigma^2=6.25$ and $\mu^2=1$. The log term is $\ln(6.25)=1.832581$. Substitute all four terms into the bracket and multiply by one half: the result is 2.208709, then round to three decimals. KL compares the whole posterior distribution with the prior, not a single sampled latent.

</details>

#### Q15 — 2 marks

Why can the reconstructions of a VAE be less sharp than those of a deterministic autoencoder?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

The VAE must accommodate stochastic latent samples and the prior regulariser, not only reconstruction fidelity; this can trade sharpness for a more usable generative latent space.

**Marking:** 1 each.

**Study guide reference:** W8 §7



**Study explanation:**

The VAE optimises both reconstruction and KL regularisation. Random variation in the latent code and pressure to match the prior can limit the amount of precise input detail retained, whereas an ordinary AE can optimise reconstruction alone. The guide's reconstruction/generation comparison illustrates this trade-off; blur is not a mathematical necessity for every VAE.

</details>

#### Q16 — 2 marks

Distinguish the latent prior from the approximate posterior in a VAE.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

The prior is the latent distribution before observing an input; the approximate posterior is the encoder distribution conditioned on that input.

**Marking:** 1 each.

**Study guide reference:** W8 §5



**Study explanation:**

The prior $p(z)$ is specified independently of a particular observation, typically standard normal. The approximate posterior $q_\phi(z|x)$ is the encoder's distribution conditioned on x. During training the latter supplies latent samples; for new generation a sample is drawn from the former and decoded.

</details>

#### Q17 — 2 marks

A $40\times 40$ image undergoes a $3\times 3$ convolution with stride 1 and padding 1 on each side, then $2\times 2$ max pooling with stride 2 and no padding. Give the spatial dimensions after each operation.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Convolution: $\lfloor(40+2(1)-3)/1\rfloor+1=40$, so $40\times 40$. Pooling: $20\times 20$.

**Marking:** 1 each.

**Study guide reference:** W9 §2



**Study explanation:**

Use $N_{out}=\lfloor(N+2P-K)/S\rfloor+1$ for each spatial dimension. Padding adds 1 on each side, so the numerator is $40+2(1)-3=39$. Divide by stride 1, floor, and add one, giving 40. The image and kernel are square so both dimensions agree. Pooling now acts on that output, using $\lfloor(40-2)/2\rfloor+1=20$, with no padding. Do not apply the pooling calculation directly to the original image.

</details>

#### Q18 — 2 marks

An ordinary convolution has 7 input channels, 14 output channels and a $5\times 5$ kernel. How many trainable weights and biases are there in total?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Weights: $7\times 14\times 5^2=2450$. Including $14$ biases: $2464$.

**Marking:** 1 for weights, 1 for total.

**Study guide reference:** W9 §2



**Study explanation:**

Each output channel uses a spatial kernel for every input channel, so one filter has $7\cdot5^2=175$ weights. There are 14 such filters, giving $14\cdot175=2450$ weights. Add exactly one bias per output channel, i.e. 14. Spatial reuse means there is not a different parameter for every output pixel. The calculation assumes an ordinary (not depthwise) convolution.

</details>

#### Q19 — 2 marks

How does a vision transformer turn an image into a sequence for attention?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Split the image into patches and embed them as tokens; positional information describes their arrangement.

**Marking:** 1 each.

**Study guide reference:** W10 §2



**Study explanation:**

A ViT splits the image into patches, flattens/projects each patch to an embedding, and treats the resulting embeddings as tokens. Positional information indicates where patches came from. Transformer attention then combines information across patches, rather than relying exclusively on local spatial kernels.

</details>

#### Q20 — 2 marks

What is the learning task of a masked autoencoder (MAE) for images?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Mask image patches and learn to reconstruct missing content from visible patches.

**Marking:** 1 for masking, 1 for reconstruction.

**Study guide reference:** W10 §2



**Study explanation:**

An MAE hides a subset of image patches, encodes visible patches and learns to reconstruct missing image content. The target is the original image information, not a class label. The task encourages representations that use visible context to predict withheld content.

</details>

#### Q21 — 2 marks

For self-attention on 8 tokens, $Q$ and $K$ have 2 columns and $V$ has 4 columns. State the shapes of the score matrix and the final attention output.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$QK^T$ has shape $8\times 8$; multiplying attention weights by $V$ gives $8\times 4$.

**Marking:** 1 each.

**Study guide reference:** W11 §4; FORMULAS Dimensions



**Study explanation:**

Rows represent tokens, so Q and K are both $8\times2$ while V is $8\times4$. Multiplying Q by $K^T$ contracts the key dimension: $(8\times2)(2\times8)$ gives $8\times8$. Row-wise softmax keeps this shape. Multiply the resulting attention weights by V, $(8\times8)(8\times4)$, giving $8\times4$. Each token obtains a weighted mixture of value vectors, whose width is the value dimension.

</details>

#### Q22 — 2 marks

Why do one-hot vectors provide poor semantic geometry for words?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Different word vectors are orthogonal irrespective of meaning; similar words are not represented as closer to one another.

**Marking:** 1 each.

**Study guide reference:** W11 §2



**Study explanation:**

Distinct one-hot words have dot product zero and equal pairwise distances regardless of meaning. This representation identifies words but does not encode similarity between them. Learned dense embeddings can use contextual co-occurrence to give related words more similar representations.

</details>

#### Q23 — 2 marks

How does a co-occurrence matrix represent word context? Why can it become impractical?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

It counts nearby words in a context window; a large vocabulary yields a huge, sparse matrix.

**Marking:** 1 each.

**Study guide reference:** W11 §2



**Study explanation:**

A co-occurrence matrix counts how often each vocabulary item occurs near another within a context definition. A row describes its contextual frequency profile. For a large vocabulary the matrix has many possible word pairs and can become large and sparse, motivating learned compact vectors.

</details>

#### Q24 — 2 marks

Compare skip-gram and continuous bag of words (CBOW).

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Skip-gram predicts surrounding words from a centre word; CBOW predicts the centre from surrounding context.

**Marking:** 1 each.

**Study guide reference:** W11 §3



**Study explanation:**

Skip-gram uses a centre word to predict words in its surrounding context. CBOW reverses the direction: surrounding context is used to predict the centre. Both learn embeddings through a prediction task based on observed word contexts rather than external semantic labels.

</details>

#### Q25 — 2 marks

Why does full-softmax skip-gram become costly for a large vocabulary? Name one method from the lecture to reduce work.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

The denominator sums over the vocabulary; negative sampling or hierarchical softmax reduces work.

**Marking:** 1 each.

**Study guide reference:** W11 §3



**Study explanation:**

Full softmax needs a score and exponential for every vocabulary item to compute the normalising denominator for a prediction. This work grows with vocabulary size. The lecture discusses approximations such as negative sampling or hierarchical softmax; they avoid evaluating the entire flat softmax for every training pair.

</details>

### Section B — Long questions (20 marks)

Answer two of the following three questions. All three model solutions are included.

#### Q1 — binary logistic classification (10 marks)

An affine classifier has score $s=b+ax$, probability $p=\sigma(s)$ and class rule $h=1$ if $s>0$, otherwise 0. The training inputs are $(-2, 0, 2)$, with labels $(1, 0, 1)$. Initially $b=0$, $a=1$. Use summed logistic loss.

**(a) [3 marks]** Give the decision boundary, the three predicted labels and the mistake count.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

Boundary $x=0$; labels $(0, 0, 1)$; mistakes $=1$.

**Marking:** 1 each.

**Study guide reference:** W3 §§1–3



**Study explanation:**

Solve $b+ax=0$ for the boundary. Substitute each listed input into the old affine score and apply the strict-positive rule separately: class 1 only when $s>0$, so a score of zero gives class 0. Compare each prediction with its corresponding target and count unequal entries; do not count probability differences as fractional mistakes. The initial scores are $(-2, 0, 2)$ since b=0 and a=1. Compare the resulting labels directly against $(1, 0, 1)$.

</details>

**(b) [3 marks]** Compute the three probabilities and the total logistic loss to three decimal places.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

$p=(0.119,0.500,0.881)$. Per-example losses $(2.127,0.693,0.127)$; total $L=2.947$.

**Marking:** 1 probabilities, 1 correct loss method, 1 total.

**Study guide reference:** W3 §§1–3



**Study explanation:**

For each score evaluate $p=1/(1+e^{-s})$. The true label determines its negative log-likelihood: $-\ln p$ if y=1 and $-\ln(1-p)$ if y=0. Sum the three terms rather than averaging. Use natural logarithms and keep unrounded probabilities through the total to avoid accumulated rounding errors. In input order the true-class probabilities are 0.119203, 0.500000, 0.880797. Their negative logs are 2.126928, 0.693147, 0.126928. Add before rounding.

</details>

**(c) [2 marks]** Using $\partial L/\partial s_i=p_i-y_i$, calculate the gradient with respect to $(b,a)$ and take a step with $\eta=0.2$. Use unrounded probabilities.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Gradient $X^T(p-y)=(-0.500,1.523)^T$. New $(b,a)=(0.100,0.695)$.

**Marking:** 1 each.

**Study guide reference:** W3 §§1–3



**Study explanation:**

For one observation $\partial_s L=p-y$. Since $\partial_b s=1$ and $\partial_a s=x$, the intercept gradient is $\sum_i(p_i-y_i)$ and the slope gradient is $\sum_i x_i(p_i-y_i)$. Equivalently form $X^T(p-y)$ using rows $(1,x_i)$. Subtract 0.2 times each gradient from the corresponding old parameter simultaneously; the probabilities must all come from the original forward pass. The score derivatives are $(-0.880797, 0.500000, -0.119203)$. Their sum is -0.500000; the slope gradient is the sum of $(1.761594, 0.000000, -0.238406)$, giving 1.523188. The step then gives the new values in the answer.

</details>

**(d) [2 marks]** Why does a reduction in logistic loss not guarantee a reduction in mistake count?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Loss depends on confidence as well as class decisions. Probabilities can improve without crossing the decision threshold (and improvements on some observations may offset new mistakes).

**Marking:** 1 confidence, 1 threshold explanation.

**Study guide reference:** W3 §§1–3



**Study explanation:**

The hard decision changes only when a score crosses zero. Logistic loss also depends on confidence, so making an already-correct example more confidently correct lowers loss while its class remains unchanged. Since total loss sums contributions, improvements on several examples can outweigh deterioration on another. It is a differentiable surrogate, not the mistake count itself.

</details>

#### Q2 — backpropagation (10 marks)

Consider $a=xW_1$, $h=\mathrm{ReLU}(a)$, $f=hW_2$ and $L=(f-y)^2$. All biases are fixed at zero. Use the row convention, with $x=(3, 1)$, $W_1=\begin{pmatrix}1 & -1\\-1 & 1\end{pmatrix}$, $W_2=\begin{pmatrix}2\\2\end{pmatrix}$ and $y=1$.

**(a) [3 marks]** Compute the preactivation, activation, prediction and loss.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

$a=(2, -2)$, $h=(2, 0)$, $f=4$ and $L=9$.

**Marking:** 1 preactivation, 1 activation, 1 prediction and loss.

**Study guide reference:** W5 §§1–4



**Study explanation:**

Multiply the row input by each column of $W_1$ to get the two preactivations. The first column is $(1,-1)^T$ and the second its negative, so the two entries are $x_1-x_2$ and $-x_1+x_2$. ReLU keeps the positive entry and zeros the negative one. Dot that activation row with $W_2$ to obtain the scalar f, subtract y, and square the residual. Save a and h for the backward pass. Numerically, $a_1=3-1=2$, $a_2=-2$, and $f=2(2)+0(2)=4$. The residual is 3.

</details>

**(b) [3 marks]** Compute $\partial L/\partial f$ and the weight gradient $\partial L/\partial W_2$.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

$\partial_f L=2(f-y)=6$. By the chain rule $\partial_{W_2}L=h^T\partial_f L=\begin{pmatrix}12\\0\end{pmatrix}$.

**Marking:** 1 output derivative, 1 chain rule, 1 vector.

**Study guide reference:** W5 §§1–4



**Study explanation:**

For squared loss, the outer derivative with respect to the scalar f is twice its residual. Each output weight multiplies one hidden activation, so $\partial f/\partial W_{2,i}=h_i$. Multiply by $2(f-y)$ using the chain rule. In row notation the complete weight gradient is the column $h^T\partial_f L$; an inactive hidden output also gives zero derivative for its outgoing weight. Here $2(4-1)=6$ and the two output-weight derivatives are $2(6)=12$ and $0(6)=0$.

</details>

**(c) [2 marks]** Compute the row gradients $\partial L/\partial h$ and $\partial L/\partial a$.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$\partial_h L=(12, 12)$; apply the ReLU mask $(1,0)$ to obtain $\partial_a L=(12, 0)$.

**Marking:** 1 each.

**Study guide reference:** W5 §§1–4



**Study explanation:**

Each hidden activation affects f through its corresponding entry of $W_2$, so the activation derivative row is $\partial_f L\,W_2^T$. To pass from h to a, multiply componentwise by the ReLU step mask: 1 at positive a and 0 at negative a. This may block a gradient even when the derivative with respect to the activation itself is nonzero. The two hidden activation derivatives are $6(2)=12$ and $6(2)=12$. After the mask only the first remains.

</details>

**(d) [2 marks]** Compute $\partial L/\partial W_1$ and identify the column that remains unchanged by gradient descent.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$x^T\partial_a L=\begin{pmatrix}36 & 0\\12 & 0\end{pmatrix}$. Column 2 is zero because its hidden ReLU is inactive.

**Marking:** 1 matrix, 1 column and reason.

**Study guide reference:** W5 §§1–4



**Study explanation:**

For each weight $W_{1,ij}$, $\partial a_j/\partial W_{1,ij}=x_i$. The chain rule gives $\partial L/\partial W_{1,ij}=x_i(\partial L/\partial a_j)$, so take the outer product, not a dot product. The inactive hidden unit's shared derivative is zero, making its whole incoming column zero. Subtracting any learning rate times a zero gradient leaves those weights unchanged for this observation. The first column is $12(3, 1)^T$ and the second is $0(3, 1)^T$, giving the matrix shown.

</details>

#### Q3 — variational autoencoders (10 marks)

A VAE has Gaussian approximate posterior $q_\phi(z|x)$ and prior $p(z)=\mathcal N(0,1)$. Its objective is the evidence lower bound (ELBO) on the formula sheet.

**(a) [3 marks]** Explain the two ELBO terms and why reconstruction alone may not give a useful latent space for generation.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

Expected decoder log-likelihood rewards accurate reconstruction. KL discourages divergence from the prior. With only reconstruction, latent codes may occupy irregular regions or leave holes, so random prior samples may decode poorly.

**Marking:** 1 each point.

**Study guide reference:** W8 §§3–7



**Study explanation:**

The ELBO is maximised, so higher expected log-likelihood is desirable and larger KL divergence is penalised. The first term trains the decoder to reproduce observed data from encoder-sampled latents. The second encourages each conditional latent distribution to resemble the prior. Without this constraint, accurate reconstruction of training inputs does not require useful decoding at arbitrary prior samples; there can be holes between occupied latent regions.

</details>

**(b) [2 marks]** For one latent coordinate, take $\mu=0$, $\sigma=1.5$. Compute the KL divergence to three decimal places and state when it is zero.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$\frac12((0)^2+1.5^2-1-\ln(1.5^2))=0.220$. Zero at $\mu=0$, $\sigma=1$.

**Marking:** 1 each.

**Study guide reference:** W8 §§3–7



**Study explanation:**

Use $\frac12(\mu^2+\sigma^2-1-\ln\sigma^2)$ for the one-dimensional Gaussian against the standard normal. The supplied sigma is a standard deviation: square it inside both the variance term and the logarithm, and square the signed mean. The factor one half multiplies the entire bracket. KL is zero precisely when the two distributions agree, so mu is zero and sigma is one. Here $\mu^2=0$, $\sigma^2=2.25$, and $\ln\sigma^2=0.810930$, giving 0.219535 before rounding.

</details>

**(c) [3 marks]** Use reparameterisation with $\epsilon=-1$. Compute $z$, give its two partial derivatives with respect to $\mu$ and $\sigma$, and explain why this helps backpropagation.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

$z=\mu+\sigma\epsilon=-1.5$. Holding the sampled noise fixed, $\partial z/\partial\mu=1$, $\partial z/\partial\sigma=\epsilon=-1$. Noise is independent of encoder parameters; the deterministic map is differentiable.

**Marking:** 1 sample, 1 derivatives, 1 explanation.

**Study guide reference:** W8 §§3–7



**Study explanation:**

The encoder parameters control mu and sigma but not the standard-normal draw epsilon. Substitute the stated values into $z=\mu+\sigma\epsilon$. With the draw fixed, this is an ordinary affine function of mu and sigma; its derivatives are 1 and epsilon respectively. The reconstruction gradient can thus propagate through z to the encoder outputs, despite the random draw.

</details>

**(d) [2 marks]** How would you generate an unseen example from the trained VAE?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Sample from the latent prior, rather than encoding a known input. Pass that latent through the trained decoder to produce the new example.

**Marking:** 1 each.

**Study guide reference:** W8 §§3–7



**Study explanation:**

Generation differs from reconstruction: no observed x is required to compute an encoder mean or variance. Instead draw a fresh z from the prior, standard normal in this question, and pass it to the trained decoder. Its output represents a newly generated observation (or parameters of its output distribution). The KL term during training helps make prior samples meaningful.

</details>

---

## Mock 06

### Section A — Short questions (50 marks)

Answer all 25 questions. Each question is worth 2 marks.

#### Q01 — 2 marks

A regression model $f(x)=ax$ is fitted by summed squared loss to inputs $(1, 2, 3)$ and targets $(6, 13, 17)$. Find $a$ (give an exact fraction or round to three decimal places).

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$a=\sum x_i y_i/\sum x_i^2=83/14=5.929$.

**Marking:** 1 for method, 1 for value.

**Study guide reference:** W2 §3



**Study explanation:**

With no intercept, minimise $L(a)=\sum_i(ax_i-y_i)^2$. Its derivative is $2\sum_i x_i(ax_i-y_i)$ by the chain rule. Set it to zero to obtain $a\sum_i x_i^2=\sum_i x_i y_i$. Here the denominator is $1^2+2^2+3^2=14$, and the numerator is $1(6)+2(13)+3(17)=83$. Dividing gives $83/14\approx5.929$. The quadratic coefficient is positive, so this is a minimum. Do not introduce an intercept when the model is explicitly $ax$.

</details>

#### Q02 — 2 marks

Compute the matrix product $\begin{pmatrix}6 & 1\\2 & 1\end{pmatrix}\begin{pmatrix}1 & 2\\3 & 1\end{pmatrix}$.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Row-column multiplication gives $\begin{pmatrix}9 & 13\\5 & 5\end{pmatrix}$.

**Marking:** 1 for correct method, 1 for all entries.

**Study guide reference:** W1 §2



**Study explanation:**

Multiply each row of the first matrix by each column of the second. The four entries, in row order, are $6(1)+1(3)=9$, $6(2)+1(1)=13$, $2(1)+1(3)=5$, and $2(2)+1(1)=5$. Assemble them as a $2\times2$ matrix. The inner dimension 2 is summed over; elementwise multiplication would not give this result.

</details>

#### Q03 — 2 marks

A binary classifier assigns probability $0.72$ to class 1. Compute its cross-entropy loss for true labels 1 and 0, to three decimal places.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

For 1: $-\ln(0.72)=0.329$. For 0: $-\ln(0.28)=1.273$.

**Marking:** 1 each.

**Study guide reference:** W3 §2



**Study explanation:**

The binary loss is $-y\ln p-(1-y)\ln(1-p)$. When y=1 the second term is zero, so the true-class probability is 0.72 and the loss is $-\ln(0.72)=0.328504$. When y=0 the first term vanishes; the true-class probability is $1-0.72=0.28$ and the loss is $-\ln(0.28)=1.272966$. The incorrect high-confidence prediction is penalised more strongly. Use natural logarithms.

</details>

#### Q04 — 2 marks

A three-class classifier has logits $(2, 2, 1)$. Find the softmax probabilities to three decimal places.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Exponentiate and normalise by $\sum_j e^{a_j}=17.496$, giving $(0.422,0.422,0.155)$.

**Marking:** 1 for method, 1 for probabilities.

**Study guide reference:** W3 §4



**Study explanation:**

Softmax converts logits into positive probabilities by exponentiating and dividing by the common sum: $p_i=e^{a_i}/\sum_j e^{a_j}$. The three exponentials are approximately 7.389056, 7.389056, 2.718282. Their sum is 17.496394. Divide each exponential separately by this sum, yielding 0.422319, 0.422319, 0.155362 before final rounding. Their unrounded sum is 1. Equal logits produce equal probabilities; the largest logit has the largest probability.

</details>

#### Q05 — 2 marks

Can logistic loss decrease while the number of training mistakes stays unchanged? Explain.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Yes. The model may increase the probability of true labels without changing predicted classes.

**Marking:** 1 each.

**Study guide reference:** W3 §2



**Study explanation:**

Logistic loss depends on probability assigned to the correct class, not just whether the score has the correct sign. Moving an already-correct positive score farther above zero increases its predicted probability and reduces its loss without changing the predicted label. The same distinction applies to total loss versus total mistakes.

</details>

#### Q06 — 2 marks

Why does a binary classification mistake contribute at least $\log 2$ to logistic loss?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

The probability assigned to the true label is at most $1/2$; its negative log is at least $-\log(1/2)=\log 2$.

**Marking:** 1 each.

**Study guide reference:** W3 §2



**Study explanation:**

On a misclassified positive, the predicted probability of the true class is at most one half; the same is true of a misclassified negative. Its loss is $-\ln p_{true}\ge-\ln(1/2)=\ln2$. All other losses are nonnegative, hence $E\ln2\le L$ for the summed loss.

</details>

#### Q07 — 2 marks

Why is zero training error on separable data not proof that logistic loss has attained a finite minimum?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Increasing the margins can continue to increase true-label probabilities; the loss can approach zero without reaching it at finite coefficients.

**Marking:** 1 each.

**Study guide reference:** W3 §3



**Study explanation:**

If every training score has the correct strict sign, multiplying all affine parameters by a growing positive constant keeps every label fixed while making the true-class probabilities approach 1. The logistic loss tends to zero but finite scores produce probabilities strictly between 0 and 1. Zero mistakes is therefore not a certificate of a finite loss minimiser.

</details>

#### Q08 — 2 marks

A fully connected network has widths $10\to 4\to 4$. How many trainable parameters, including biases, does each layer have?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

First: $10\times 4+4=44$. Second: $4\times 4+4=20$.

**Marking:** 1 each.

**Study guide reference:** W4 §2; FORMULAS Layer parameters



**Study explanation:**

Each output unit has one weight for every incoming coordinate plus its own bias. Layer 1 has weight matrix $10\times4$, giving $40$ weights, and 4 biases. Layer 2 has weight matrix $4\times4$, giving $16$ weights and 4 biases. In general the affine parameter count is $(d_{in}+1)d_{out}$. The input units themselves do not introduce a separate trainable layer.

</details>

#### Q09 — 2 marks

A hidden layer takes row $x=(6, -1)$, $W=\begin{pmatrix}1 & -1\\2 & 1\end{pmatrix}$ and $b=(-1, 2)$. Compute $a=xW+b$ and $\phi=\mathrm{ReLU}(a)$.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$a=(3, -5)$ and $\phi=(3, 0)$.

**Marking:** 1 each.

**Study guide reference:** W4 §2



**Study explanation:**

Use row-column multiplication: the first preactivation is $6(1)+(-1)(2)-1=3$, and the second is $6(-1)+(-1)(1)+2=-5$. Add each bias only once. Apply ReLU to each coordinate separately: $\max(0,3)=3$ and $\max(0,-5)=0$. Preactivation and activation are distinct arrays of the same shape.

</details>

#### Q10 — 2 marks

How does a batch weight gradient relate to the individual observation gradients when the loss is summed? What if the loss is averaged?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Sum all per-observation gradients; for the mean divide the sum by the batch size.

**Marking:** 1 each.

**Study guide reference:** W5 §4



**Study explanation:**

Differentiation is linear: if $L=\sum_i L_i$, then $\nabla L=\sum_i\nabla L_i$. If the loss averages N examples, divide the same sum by N. The per-example outer products may be collected as a matrix product, but the normalisation must match the specified loss.

</details>

#### Q11 — 2 marks

Why might two training runs of the same neural network reach different losses? Does increasing width guarantee better generalisation?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Different initialisations can lead to different optimisation paths in a nonconvex objective. Greater width does not guarantee generalisation.

**Marking:** 1 each.

**Study guide reference:** W4 §5



**Study explanation:**

Different random initialisations or minibatch histories can reach different regions of a nonconvex objective. Greater width increases representational capacity but does not guarantee a better fit on unseen data or even that training finds the best parameters. Generalisation must be assessed separately using held-out examples.

</details>

#### Q12 — 2 marks

A PCA covariance matrix has eigenvalues $(12, 7, 1)$. What fraction of the total variance is explained by the first component and by the first two together? Give fractions or three decimal places.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

First: $12/20=0.600$. First two: $19/20=0.950$.

**Marking:** 1 each.

**Study guide reference:** W7 §4



**Study explanation:**

For a covariance matrix, a principal direction has projected variance equal to its eigenvalue. All eigenvalues together give total variance, here $12+7+1=20$. Divide the largest eigenvalue by this total for PC1; for the first two, add their eigenvalues before dividing. This measures retained variance, not a fraction of the number of features or prediction accuracy.

</details>

#### Q13 — 2 marks

Why might retaining the largest-variance principal components not guarantee the best representation for a supervised task?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

PCA uses variance without labels; low-variance directions can still contain predictive information.

**Marking:** 1 each.

**Study guide reference:** W7 §4



**Study explanation:**

PCA does not use class labels or the downstream target. A low-variance direction can contain the information needed to distinguish classes, while a high-variance direction can reflect irrelevant variation. Maximising retained variance is therefore not identical to maximising predictive usefulness.

</details>

#### Q14 — 2 marks

A VAE uses $\mu=0$ and $\sigma=0.5$. For a sampled $\epsilon=-0.5$, compute $z$ and state which distribution $\epsilon$ is sampled from.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$z=\mu+\sigma\epsilon=-0.25$. $\epsilon\sim\mathcal N(0,1)$.

**Marking:** 1 each.

**Study guide reference:** W8 §4



**Study explanation:**

The encoder gives mean mu and standard deviation sigma. Reparameterisation separates the randomness into a standard-normal draw epsilon, independent of these encoder outputs. Substitute in $z=\mu+\sigma\epsilon$: $0+0.5(-0.5)=-0.25$. Epsilon has mean zero and variance one; multiplying it by sigma scales the noise and adding mu shifts the resulting latent. Sigma is not squared in this sampling formula.

</details>

#### Q15 — 2 marks

Why is a sparse autoencoder often overcomplete rather than narrow?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

It has a large dictionary of possible features; a sparsity constraint ensures only a small subset is active for a given input.

**Marking:** 1 each.

**Study guide reference:** W9 §7



**Study explanation:**

A wide code provides more candidate decoder directions than input dimensions. Sparsity limits how many of these directions are active on a given example, avoiding the unconstrained-copying issue of a wide ordinary AE. This allows many potential features while describing each example with only a few.

</details>

#### Q16 — 2 marks

What is the difference between an L1 sparse-autoencoder penalty and TopK sparsification?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

L1 penalises the sum of activation magnitudes; TopK retains only the largest k activations and sets the others to zero.

**Marking:** 1 each.

**Study guide reference:** W9 §7



**Study explanation:**

An L1 penalty adds $\lambda\sum_j|h_j|$ to the reconstruction objective, encouraging smaller and often zero activations. TopK explicitly retains only the k largest selected activations and sets the others to zero. L1 trades off via a penalty; TopK imposes a fixed maximum number of active features.

</details>

#### Q17 — 2 marks

A $44\times 44$ image undergoes a $5\times 5$ convolution with stride 1 and padding 2 on each side, then $2\times 2$ max pooling with stride 2 and no padding. Give the spatial dimensions after each operation.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Convolution: $\lfloor(44+2(2)-5)/1\rfloor+1=44$, so $44\times 44$. Pooling: $22\times 22$.

**Marking:** 1 each.

**Study guide reference:** W9 §2



**Study explanation:**

Use $N_{out}=\lfloor(N+2P-K)/S\rfloor+1$ for each spatial dimension. Padding adds 2 on each side, so the numerator is $44+2(2)-5=43$. Divide by stride 1, floor, and add one, giving 44. The image and kernel are square so both dimensions agree. Pooling now acts on that output, using $\lfloor(44-2)/2\rfloor+1=22$, with no padding. Do not apply the pooling calculation directly to the original image.

</details>

#### Q18 — 2 marks

An ordinary convolution has 8 input channels, 16 output channels and a $3\times 3$ kernel. How many trainable weights and biases are there in total?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Weights: $8\times 16\times 3^2=1152$. Including $16$ biases: $1168$.

**Marking:** 1 for weights, 1 for total.

**Study guide reference:** W9 §2



**Study explanation:**

Each output channel uses a spatial kernel for every input channel, so one filter has $8\cdot3^2=72$ weights. There are 16 such filters, giving $16\cdot72=1152$ weights. Add exactly one bias per output channel, i.e. 16. Spatial reuse means there is not a different parameter for every output pixel. The calculation assumes an ordinary (not depthwise) convolution.

</details>

#### Q19 — 2 marks

Distinguish image classification from object detection.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Classification predicts image-level classes; detection predicts labels and bounding boxes for objects.

**Marking:** 1 each.

**Study guide reference:** W10 §3



**Study explanation:**

Classification assigns labels to the image as a whole. Detection must additionally locate objects, typically with bounding boxes and class predictions for multiple instances. Correct image-level classification does not specify where the objects are located.

</details>

#### Q20 — 2 marks

Distinguish semantic segmentation from instance segmentation.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Semantic segmentation assigns a class to each pixel; instance segmentation also distinguishes separate objects of the same class.

**Marking:** 1 each.

**Study guide reference:** W10 §3



**Study explanation:**

Semantic segmentation assigns a class to every pixel. Instance segmentation additionally separates individual objects belonging to the same class. Two nearby cars can share a semantic class mask but should receive separate instance masks.

</details>

#### Q21 — 2 marks

An autoregressive language model assigns the three successive observed tokens conditional probabilities $(0.5, 0.3, 0.8)$. Calculate the joint probability and its negative natural logarithm (give the latter to three decimal places).

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Joint probability $=0.5\times 0.3\times 0.8=0.1200$. Negative log $=2.120$.

**Marking:** 1 each.

**Study guide reference:** W11 §5; FORMULAS Autoregressive factorisation



**Study explanation:**

Autoregressive modelling factorises the probability into conditional probabilities: $p(w_1,w_2,w_3)=p(w_1)p(w_2|w_1)p(w_3|w_1,w_2)$. Multiply the given numbers, $0.5\times0.3\times0.8=0.120000$. Negative natural logarithm gives $-\ln(0.120000)=2.120264$. Equivalently, add the three individual negative log probabilities. These are observed-token probabilities at successive positions, not three alternative classes to sum.

</details>

#### Q22 — 2 marks

Why is an embedding lookup cheaper than explicitly multiplying by a one-hot vector?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Only one entry of the one-hot vector is nonzero; lookup selects the corresponding embedding without performing multiplications by zeros.

**Marking:** 1 each.

**Study guide reference:** W11 §3



**Study explanation:**

Multiplying a one-hot vector by an embedding matrix selects just the row (or column under the chosen convention) corresponding to its single 1. A lookup retrieves that vector directly without forming the large sparse vector or performing all the zero multiplications.

</details>

#### Q23 — 2 marks

How does GPT-style pretraining differ from BERT-style masked language modelling?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

GPT predicts the next token using preceding context; BERT predicts hidden/corrupted tokens using bidirectional context.

**Marking:** 1 each.

**Study guide reference:** W11 §5



**Study explanation:**

GPT's decoder-only causal objective predicts the next observed token from previous tokens. BERT masks or corrupts selected input tokens and predicts their identities using bidirectional context. The objectives differ in which information is visible and what output is predicted.

</details>

#### Q24 — 2 marks

Why is bidirectional attention suitable for BERT masked-token prediction but not ordinary autoregressive next-token training?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

BERT can use surrounding observed context to recover hidden tokens; future-token visibility would leak the target in next-token prediction.

**Marking:** 1 each.

**Study guide reference:** W11 §5



**Study explanation:**

BERT removes the target token from ordinary visibility, so left and right surrounding context is useful for reconstructing it. In next-token prediction, letting a position see the next token would expose the target directly. The causal mask enforces the same information constraint that applies at generation time.

</details>

#### Q25 — 2 marks

How does the T5 text-to-text approach express a classification task?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

The input is text, potentially with a task prefix; the decoder generates the class label as text.

**Marking:** 1 each.

**Study guide reference:** W11 §5



**Study explanation:**

T5 represents the input as text, often with a task prefix, and the output as text. For classification the target may be a class-name string instead of a dedicated numeric classifier output. Its decoder generates that label conditioned on the encoded input.

</details>

### Section B — Long questions (20 marks)

Answer two of the following three questions. All three model solutions are included.

#### Q1 — principal component analysis (10 marks)

A centred two-feature dataset has sample covariance $C=\begin{pmatrix}5 & 2\\2 & 5\end{pmatrix}$. You may use candidate eigenvectors $(1,1)^T$ and $(1,-1)^T$. The original feature mean is $\mu=(1,1)$ and one original row observation is $x=(4, 2)$.

**(a) [3 marks]** Verify that both candidate vectors are eigenvectors, find their eigenvalues, and normalise the vectors.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

Multiplication gives $C(1,1)^T=7(1,1)^T$ and $C(1,-1)^T=3(1,-1)^T$. Divide each vector by $\sqrt2$.

**Marking:** 1 per eigenpair, 1 normalisation.

**Study guide reference:** W7 §§2–4



**Study explanation:**

For each candidate, compute both coordinates of $Cp$ by row-column multiplication. It is an eigenvector if the result is a scalar multiple of p; that scalar is its eigenvalue. Both candidates have squared norm 2, so divide their entries by $\sqrt2$ for unit vectors. Their dot product is zero, giving orthogonal directions. Here the products are $(7,7)^T$ and $(3,-3)^T$, giving eigenvalues 7 and 3.

</details>

**(b) [2 marks]** Which is the first principal component? Calculate its explained variance fraction.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$p_1=(1,1)^T/\sqrt2$ has the larger eigenvalue. Fraction $=7/10=0.700$.

**Marking:** 1 each.

**Study guide reference:** W7 §§2–4



**Study explanation:**

For a unit eigenvector p, projected variance is $p^TCp=\lambda$. PCA chooses the eigenvector with the greater eigenvalue first. Total variance is the sum of the two eigenvalues, so divide the larger one by that total. The fraction is a measure of variance captured, not classification accuracy.

</details>

**(c) [3 marks]** Centre the given observation, compute its score on PC1, then reconstruct it using PC1 only. Give numerical results to three decimal places.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

$x_c=(3, 1)$. Score $x_cp_1=2.828$. Reconstruction $\hat x=\mu+(x_cp_1)p_1^T=(3, 3)$.

**Marking:** 1 each.

**Study guide reference:** W7 §§2–4



**Study explanation:**

Subtract the supplied feature mean componentwise from x. Compute the scalar score $z=x_cp_1$. Recover the centred approximation $zp_1^T$ by multiplying the score by the unit direction; add the mean to return to original coordinates. Do not add the mean before projecting, and keep the square-root factors exact until the final rounding. The score is $(3+1)/\sqrt2$ and the centred reconstruction has both entries equal to $(3+1)/2=2$. Add 1 to both entries.

</details>

**(d) [2 marks]** Are PCA scores necessarily statistically independent? Explain how ICA differs in its objective.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

No; PCA produces uncorrelated scores, which need not be independent. ICA seeks statistically independent components.

**Marking:** 1 each.

**Study guide reference:** W7 §§2–4



**Study explanation:**

PCA diagonalises covariance, so its scores have zero pairwise covariance. This removes linear association but does not prove statistical independence. ICA instead attempts to recover independent components using information beyond covariance, including non-Gaussianity in the guide's source-separation example.

</details>

#### Q2 — convolutional networks (10 marks)

A CNN receives an image with 3 channels and spatial size $40\times 40$. The first ordinary convolution has 6 output channels, a $3\times3$ kernel, stride 1, padding 1 and biases. It is followed by ReLU, $2\times2$ max pooling (stride 2, no padding), then a three-output affine classifier.

**(a) [2 marks]** Give the channel count and spatial size after convolution and after pooling.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Convolution: $(6,40,40)$; pooling: $(6,20,20)$ (channels, height, width).

**Marking:** 1 each.

**Study guide reference:** W9 §§1–3; W10 §2



**Study explanation:**

For each spatial axis use $N_{out}=\lfloor(N+2P-K)/S\rfloor+1$. Substitute the supplied image width, kernel, stride and padding; the output channel count is set by the number of filters. ReLU changes values, not shape. Apply the pooling size formula to the resulting spatial dimensions with kernel and stride 2 and no padding. Pooling acts within channels, so it preserves their number.

</details>

**(b) [3 marks]** Calculate the number of trainable parameters of the convolution, including biases. Explain why this number does not depend on image width or height.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

Weights $=6\times3\times9=162$; biases $=6$; total $=168$. Local kernels are shared across spatial locations.

**Marking:** 1 weights, 1 total, 1 explanation.

**Study guide reference:** W9 §§1–3; W10 §2



**Study explanation:**

An ordinary output filter has $C_{in}K^2$ weights, because it combines every input channel over a K by K spatial patch. Multiply by the number of output channels and add one bias per output filter. The same weights are reused at every spatial location, so changing image width or height does not create extra learned convolution weights.

</details>

**(c) [3 marks]** Calculate the classifier parameter count if its input is flattened, and if global average pooling is used instead. Include biases in both counts.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

Flatten: input width $20^2\times6=2400$, parameters $=7203$. GAP: 6 inputs, parameters $=21$.

**Marking:** 1 flattened width, 1 flattened total, 1 GAP total.

**Study guide reference:** W9 §§1–3; W10 §2



**Study explanation:**

Flattening combines all C channels and H by W spatial entries into a feature row of length CHW. For three outputs the affine classifier needs $3CHW+3$ parameters. Global average pooling produces one mean per channel, so its input width is C and the classifier needs $3C+3$. The three biases remain in either design.

</details>

**(d) [2 marks]** Explain why an ordinary CNN can exploit spatially local image structure and why scrambling pixels can remove this advantage.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Nearby image pixels contain meaningful local patterns that small shared kernels can detect. Scrambling destroys this local arrangement, so the architecture no longer matches the structure as well.

**Marking:** 1 each.

**Study guide reference:** W9 §§1–3; W10 §2



**Study explanation:**

Natural images have meaningful patterns among neighbouring pixels. A shared local kernel can detect a pattern wherever it occurs rather than learning a different set of weights at each position. A fixed random permutation of pixels destroys much of this spatial arrangement, so the local CNN assumption no longer matches the input as well. The guide's experiments illustrate that architectural fit matters.

</details>

#### Q3 — language modelling and transformer architectures (10 marks)

Consider GPT-style, BERT-style and T5-style models. For a three-token target sequence, a causal model assigns the observed tokens conditional probabilities $(0.5, 0.5, 0.25)$.

**(a) [2 marks]** Write the autoregressive factorisation of the three-token probability and compute its value.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$p(w_1)p(w_2|w_1)p(w_3|w_1,w_2)=0.5\times0.5\times0.25=0.0625$.

**Marking:** 1 formula, 1 value.

**Study guide reference:** W11 §§3–5; W10 §6



**Study explanation:**

Use the chain factorisation $p(w_1,w_2,w_3)=p(w_1)p(w_2|w_1)p(w_3|w_1,w_2)$. These are the probabilities assigned to the actual observed tokens given their preceding context. Multiply, not add them; taking negative logs would instead convert their product into a sum of token losses.

</details>

**(b) [3 marks]** For each of GPT, BERT and T5, state the architecture and one characteristic pretraining objective.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

GPT: decoder-only, causal next-token prediction. BERT: encoder-only, masked token prediction using bidirectional context. T5: encoder-decoder, text-to-text denoising/corruption objective.

**Marking:** 1 per correct architecture/objective pair.

**Study guide reference:** W11 §§3–5; W10 §6



**Study explanation:**

Architecture describes the flow of representations and training objective describes the prediction target. GPT uses causal decoder self-attention and next-token targets. BERT uses a bidirectional encoder and predicts withheld token identities. T5 encodes an input and autoregressively decodes a text target, with text-to-text denoising/corruption pretraining in the lecture. Do not equate masked-token prediction with ordinary next-token generation.

</details>

**(c) [3 marks]** Which architecture is a natural choice for summarisation of a source passage, and which for detecting whether an input message is spam? Explain both choices.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

T5 is a natural choice for conditional sequence-to-sequence generation because its encoder represents the source and its decoder generates a target. BERT is a natural choice for input classification using a contextual representation and classifier head. Other well-justified choices consistent with the guide can receive credit.

**Marking:** 1 each choice, 1 for appropriate reasoning for both.

**Study guide reference:** W11 §§3–5; W10 §6



**Study explanation:**

A source-to-target text transformation benefits from an encoder representation of the supplied input and a decoder that can generate a sequence while cross-attending to it. For input classification, a bidirectional encoder can represent the entire input and supply features to a classifier. These are natural architecture choices, not claims that other architectures cannot be adapted to the same tasks.

</details>

**(d) [2 marks]** Explain why the causal model can train on many positions in parallel but generates the sequence one token at a time.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Training has the full observed sequence with shifted labels and a causal mask. At inference each new token must be generated before it becomes context for the next.

**Marking:** 1 each.

**Study guide reference:** W11 §§3–5; W10 §6



**Study explanation:**

Training already has every observed token in the sequence. Shift the targets by one position, then use a causal mask so each position sees only the permitted prefix; compute many position losses in parallel. At inference, the next token is not known until the model selects it, so later contexts must wait for generated earlier tokens.

</details>

---

## Mock 07

### Section A — Short questions (50 marks)

Answer all 25 questions. Each question is worth 2 marks.

#### Q01 — 2 marks

A least-squares predictor has no input and always predicts $b$. The targets are $(8, 10, 12, 14)$. Find the optimal $b$.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

The optimal constant is the target mean: $b=11$.

**Marking:** 1 for mean, 1 for value.

**Study guide reference:** W2 §3



**Study explanation:**

The same prediction b is used for every target, so $L(b)=\sum_i(b-y_i)^2$. Differentiating gives $L\prime(b)=2\sum_i(b-y_i)=2(4b-44)$. Setting the derivative to zero gives $b=44/4=11$. The coefficient of $b^2$ is positive, so this stationary point is the global minimum, not a maximum. This explains why the mean is optimal for squared loss.

</details>

#### Q02 — 2 marks

For $F(u,v)=8u^2+15uv+v^2$, evaluate the two partial derivatives at $(u,v)=(2,-1)$.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$\partial_u F=16u+15v=17$; $\partial_v F=15u+2v=28$.

**Marking:** 1 each.

**Study guide reference:** W1 §4



**Study explanation:**

When differentiating with respect to u, treat v as constant; the $v^2$ term contributes zero, so $\partial_u F=16u+15v$. When differentiating with respect to v, the $u^2$ term contributes zero, giving $\partial_v F=15u+2v$. Substitute $u=2,v=-1$: the two values are $16(2)+15(-1)=17$ and $15(2)+2(-1)=28$. Collect these in the gradient column in the order u, v.

</details>

#### Q03 — 2 marks

A binary classifier uses score $s=8x-32$ and the course rule $h=1$ only when $s>0$. Find the boundary and the label at $x=3$.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Solve $s=0$, giving $x=4$. The score at the test point is $-8$, so the label is 0.

**Marking:** 1 each.

**Study guide reference:** W3 §1



**Study explanation:**

The boundary occurs when the score changes sign, i.e. $8x-32=0$, giving $x=4$. At the test point substitute $x=3$ to obtain $s=8(3)-32=-8$. The rule is strict: class 1 requires a positive score; negative or zero scores give class 0. Equivalently a zero score has sigmoid probability 0.5 and is assigned class 0 by the course convention.

</details>

#### Q04 — 2 marks

A three-class classifier has logits $(0, 3, 2)$. Find the softmax probabilities to three decimal places.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Exponentiate and normalise by $\sum_j e^{a_j}=28.475$, giving $(0.035,0.705,0.259)$.

**Marking:** 1 for method, 1 for probabilities.

**Study guide reference:** W3 §4



**Study explanation:**

Softmax converts logits into positive probabilities by exponentiating and dividing by the common sum: $p_i=e^{a_i}/\sum_j e^{a_j}$. The three exponentials are approximately 1.000000, 20.085537, 7.389056. Their sum is 28.474593. Divide each exponential separately by this sum, yielding 0.035119, 0.705385, 0.259496 before final rounding. Their unrounded sum is 1. Equal logits produce equal probabilities; the largest logit has the largest probability.

</details>

#### Q05 — 2 marks

Why use softmax rather than independent sigmoids for mutually exclusive classes?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Softmax makes positive probabilities sum to one; independent sigmoids do not enforce that normalisation.

**Marking:** 1 each.

**Study guide reference:** W3 §4



**Study explanation:**

For mutually exclusive classes there is one categorical distribution. Softmax exponentiates all logits and divides by their common sum, giving positive probabilities that sum to 1. Independent sigmoids model each output separately and do not enforce that sum or mutual competition.

</details>

#### Q06 — 2 marks

Explain why evaluating a binary cross-entropy expression using a rounded sigmoid probability of exactly zero can create NaN.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Taking log of zero gives negative infinity; multiplying infinity by a zero label coefficient may yield NaN. Stable log-sigmoid avoids this.

**Marking:** 1 for log(0), 1 for invalid product.

**Study guide reference:** W4 §6



**Study explanation:**

A mathematically finite score gives a sigmoid strictly between 0 and 1, but numerical rounding can yield exactly 0. Then $\ln0=-\infty$, and a term like $0\cdot(-\infty)$ can become NaN rather than zero. The lab uses stable log-sigmoid of raw scores instead of taking logs of rounded probabilities.

</details>

#### Q07 — 2 marks

What is the Kronecker delta $\delta_{jk}$? Explain why $\partial w_j/\partial w_k=\delta_{jk}$.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

It equals 1 when the indices agree and 0 otherwise. A coordinate varies with itself but is constant with respect to another coordinate.

**Marking:** 1 each.

**Study guide reference:** W1 §3



**Study explanation:**

The delta equals 1 when j=k and 0 otherwise. Differentiating an independent parameter coordinate $w_j$ with respect to itself gives 1; differentiating it with respect to another independent coordinate gives 0. The delta expresses both cases in one formula.

</details>

#### Q08 — 2 marks

A fully connected network has widths $11\to 5\to 2$. How many trainable parameters, including biases, does each layer have?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

First: $11\times 5+5=60$. Second: $5\times 2+2=12$.

**Marking:** 1 each.

**Study guide reference:** W4 §2; FORMULAS Layer parameters



**Study explanation:**

Each output unit has one weight for every incoming coordinate plus its own bias. Layer 1 has weight matrix $11\times5$, giving $55$ weights, and 5 biases. Layer 2 has weight matrix $5\times2$, giving $10$ weights and 2 biases. In general the affine parameter count is $(d_{in}+1)d_{out}$. The input units themselves do not introduce a separate trainable layer.

</details>

#### Q09 — 2 marks

A ReLU unit has preactivation $a(x)=-8x+16$. Give its activation as a piecewise function and sketch it.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$\phi(x)=0$ for $x\ge 2$ and $-8x+16$ for $x<2$. The breakpoint is $(2,0)$.

Sketch: draw the horizontal zero branch on the stated inactive side and the straight-line active branch, joining at the given breakpoint. The slope is the coefficient of $x$ in the active expression.

**Marking:** 1 for piecewise rule, 1 for correct sketch (breakpoint and slope).

**Study guide reference:** W4 §4



**Study explanation:**

ReLU is $\max(0,a(x))$. Solve $-8x+16=0$ to obtain the breakpoint $x=2$. The affine argument is positive to the left of this breakpoint because its slope is -8; on that side the output equals the affine function, while on the other side it is zero. At the breakpoint both expressions give zero. Draw a horizontal zero branch and an active straight branch with slope -8, meeting continuously at $(2,0)$.

</details>

#### Q10 — 2 marks

Training loss keeps falling but validation loss begins to rise. What does this suggest? How could validation be used?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

It suggests overfitting; validation performance can guide early stopping.

**Marking:** 1 each.

**Study guide reference:** W10 §6



**Study explanation:**

The model continues to improve fit on training examples while its performance on unseen validation examples deteriorates. This is evidence of overfitting. Compare validation losses to select a checkpoint or tune model choices without using validation examples as training targets.

</details>

#### Q11 — 2 marks

What is a preactivation? How is it related to a hidden-layer activation?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

It is the affine value $a=\phi W+b$; the activation is obtained by applying a nonlinearity such as ReLU to it.

**Marking:** 1 each.

**Study guide reference:** W4 §2



**Study explanation:**

A preactivation is the affine weighted sum plus bias, $a_r=\phi_{r-1}W_r+b_r$. A hidden activation is the result of applying the nonlinear function, here $\phi_r=\max(0,a_r)$ componentwise. The distinction matters because the ReLU backward multiplier depends on the preactivation.

</details>

#### Q12 — 2 marks

A PCA covariance matrix has eigenvalues $(13, 8, 1)$. What fraction of the total variance is explained by the first component and by the first two together? Give fractions or three decimal places.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

First: $13/22=0.591$. First two: $21/22=0.955$.

**Marking:** 1 each.

**Study guide reference:** W7 §4



**Study explanation:**

For a covariance matrix, a principal direction has projected variance equal to its eigenvalue. All eigenvalues together give total variance, here $13+8+1=22$. Divide the largest eigenvalue by this total for PC1; for the first two, add their eigenvalues before dividing. This measures retained variance, not a fraction of the number of features or prediction accuracy.

</details>

#### Q13 — 2 marks

Contrast the goals of PCA and ICA.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

PCA finds orthogonal variance directions yielding uncorrelated scores; ICA seeks statistically independent components.

**Marking:** 1 each.

**Study guide reference:** W7 §6



**Study explanation:**

PCA chooses orthogonal directions ordered by variance and gives uncorrelated scores. ICA seeks statistically independent sources, exploiting information beyond second-order covariance such as non-Gaussianity. Directions that best preserve variance need not correspond to independent generating sources.

</details>

#### Q14 — 2 marks

For $q(z|x)=\mathcal N(1,1^2)$ and $p(z)=\mathcal N(0,1)$, calculate their KL divergence to three decimal places.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$\tfrac12(1^2+1^2-1-\ln(1^2))=0.500$. (The first square is of the mean, including its sign.)

**Marking:** 1 for substitution, 1 for value.

**Study guide reference:** W8 §5



**Study explanation:**

The Gaussian KL formula is $\frac12(\mu^2+\sigma^2-1-\ln\sigma^2)$. The second quantity inside the distribution is variance, so here $\sigma^2=1$ and $\mu^2=1$. The log term is $\ln(1)=0.000000$. Substitute all four terms into the bracket and multiply by one half: the result is 0.500000, then round to three decimals. KL compares the whole posterior distribution with the prior, not a single sampled latent.

</details>

#### Q15 — 2 marks

What does a decoder direction represent in a sparse autoencoder? How might the meaning of one direction be investigated?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

It is a feature direction added to the reconstruction when that unit activates; inspect examples with strong activation for common properties.

**Marking:** 1 each.

**Study guide reference:** W9 §7



**Study explanation:**

A decoder column is the direction added to the reconstruction when its corresponding hidden activation increases. A sparse code represents a vector as a combination of a few such directions. Inspect examples with the largest activation for common properties, or examine output changes when the direction is intervened on.

</details>

#### Q16 — 2 marks

What is a dead feature in a sparse autoencoder? Why monitor dead features?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

It rarely or never activates; such dictionary entries are unused, indicating poor use of feature capacity.

**Marking:** 1 each.

**Study guide reference:** W9 §7



**Study explanation:**

A dead feature is a hidden unit that never activates on the assessed data. It contributes no useful direction to reconstruction on those examples; an oversized dictionary could therefore be largely unused. Monitoring activation frequency reveals this failure, which reconstruction error alone may not expose.

</details>

#### Q17 — 2 marks

A $48\times 48$ image undergoes a $3\times 3$ convolution with stride 2 and padding 1 on each side, then $2\times 2$ max pooling with stride 2 and no padding. Give the spatial dimensions after each operation.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Convolution: $\lfloor(48+2(1)-3)/2\rfloor+1=24$, so $24\times 24$. Pooling: $12\times 12$.

**Marking:** 1 each.

**Study guide reference:** W9 §2



**Study explanation:**

Use $N_{out}=\lfloor(N+2P-K)/S\rfloor+1$ for each spatial dimension. Padding adds 1 on each side, so the numerator is $48+2(1)-3=47$. Divide by stride 2, floor, and add one, giving 24. The image and kernel are square so both dimensions agree. Pooling now acts on that output, using $\lfloor(24-2)/2\rfloor+1=12$, with no padding. Do not apply the pooling calculation directly to the original image.

</details>

#### Q18 — 2 marks

An ordinary convolution has 9 input channels, 18 output channels and a $5\times 5$ kernel. How many trainable weights and biases are there in total?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Weights: $9\times 18\times 5^2=4050$. Including $18$ biases: $4068$.

**Marking:** 1 for weights, 1 for total.

**Study guide reference:** W9 §2



**Study explanation:**

Each output channel uses a spatial kernel for every input channel, so one filter has $9\cdot5^2=225$ weights. There are 18 such filters, giving $18\cdot225=4050$ weights. Add exactly one bias per output channel, i.e. 18. Spatial reuse means there is not a different parameter for every output pixel. The calculation assumes an ordinary (not depthwise) convolution.

</details>

#### Q19 — 2 marks

How does Fast R-CNN reduce repeated computation relative to R-CNN?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

It computes shared full-image features once and extracts region features using ROI pooling, rather than running a CNN on each proposal independently.

**Marking:** 1 each.

**Study guide reference:** W10 §3



**Study explanation:**

R-CNN processes separate proposed image regions through a CNN, repeating feature extraction. Fast R-CNN computes a shared convolutional feature map once, then obtains region features for the candidate boxes from that map. This reuses expensive image-wide computation.

</details>

#### Q20 — 2 marks

What does the region proposal network add in Faster R-CNN?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

It generates candidate regions from shared image features; proposal generation is integrated into the network rather than separate.

**Marking:** 1 each.

**Study guide reference:** W10 §3



**Study explanation:**

Faster R-CNN integrates a learned region proposal network into the detector, producing candidate boxes using shared image features rather than a separate external proposal method. The later region classification and box-refinement stages operate on those candidates.

</details>

#### Q21 — 2 marks

For self-attention on 10 tokens, $Q$ and $K$ have 4 columns and $V$ has 3 columns. State the shapes of the score matrix and the final attention output.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$QK^T$ has shape $10\times 10$; multiplying attention weights by $V$ gives $10\times 3$.

**Marking:** 1 each.

**Study guide reference:** W11 §4; FORMULAS Dimensions



**Study explanation:**

Rows represent tokens, so Q and K are both $10\times4$ while V is $10\times3$. Multiplying Q by $K^T$ contracts the key dimension: $(10\times4)(4\times10)$ gives $10\times10$. Row-wise softmax keeps this shape. Multiply the resulting attention weights by V, $(10\times10)(10\times3)$, giving $10\times3$. Each token obtains a weighted mixture of value vectors, whose width is the value dimension.

</details>

#### Q22 — 2 marks

Compare GPT and T5 in terms of transformer architecture.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

GPT is decoder-only with causal attention; T5 has an encoder and causal decoder with cross-attention to the encoder.

**Marking:** 1 each.

**Study guide reference:** W11 §5



**Study explanation:**

GPT uses a causal decoder-only stack for next-token prediction. T5 uses an encoder to represent a source input and an autoregressive decoder that can cross-attend to that representation. Both can generate text, but T5's source/target separation naturally supports text-to-text transformations.

</details>

#### Q23 — 2 marks

How does autoregressive generation proceed after a next-token probability distribution is calculated?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Choose or sample a token from the distribution; append it and repeat with the updated context.

**Marking:** 1 each.

**Study guide reference:** W11 §5



**Study explanation:**

First obtain a probability distribution over the vocabulary from the current context's final logits. Select or sample a token, append its ID to the context, and repeat the forward prediction process until the stopping condition. A later token cannot be predicted from the actual generated earlier token until that token exists.

</details>

#### Q24 — 2 marks

What does the final output layer of a language model produce? How is it turned into a next-token distribution?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

It produces one logit per vocabulary token; softmax normalises these to probabilities.

**Marking:** 1 each.

**Study guide reference:** W11 §4



**Study explanation:**

The output head maps each contextual hidden vector to one score per vocabulary entry. These raw scores are logits; applying softmax across the vocabulary makes them a probability distribution. The chosen next token is selected using this distribution, not from the hidden coordinates directly.

</details>

#### Q25 — 2 marks

Why are language-model targets shifted by one token relative to their inputs?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

At each position the model is trained to predict the following token, not simply reproduce the current one; the shifted targets align that supervision.

**Marking:** 1 each.

**Study guide reference:** W10 §6



**Study explanation:**

The model at input position t must predict the token at t+1, not simply reproduce the visible current token. Shifting the target sequence aligns each input position with its following observed token. Causal masking prevents that following token from being read as context during training.

</details>

### Section B — Long questions (20 marks)

Answer two of the following three questions. All three model solutions are included.

#### Q1 — linear regression (10 marks)

Fit the affine model $f(x)=b+ax$ by minimising summed squared error. The training inputs are $x=(-1, 0, 1)$ and the corresponding targets are $y=(0, 1, 8)$. Use $\theta=(b,a)^T$.

**(a) [2 marks]** Write the design matrix $X$ and target column $y$.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$X=\begin{pmatrix}1 & -1\\1 & 0\\1 & 1\end{pmatrix}$, $y=\begin{pmatrix}0\\1\\8\end{pmatrix}$.

**Marking:** 1 each.

**Study guide reference:** W2 §§2–6



**Study explanation:**

The affine model has two parameters in the specified order, so each row of X is $(1,x_i)$. The first column multiplies the intercept and the second the slope. Keep target values in a separate column in the same observation order; this makes $X\theta$ the column of predictions.

</details>

**(b) [3 marks]** Compute $X^TX$ and $X^Ty$, and solve the normal equations for $\theta$.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

$X^TX=\begin{pmatrix}3 & 0\\0 & 2\end{pmatrix}$, $X^Ty=\begin{pmatrix}9\\8\end{pmatrix}$. Solving gives $\theta=\begin{pmatrix}3\\4\end{pmatrix}$.

**Marking:** 1 each matrix/product, 1 solution.

**Study guide reference:** W2 §§2–6



**Study explanation:**

The objective is $L=(X\theta-y)^T(X\theta-y)$, so $\nabla L=2X^T(X\theta-y)$. At a minimiser this is zero. The Gram matrix has entries $N,\sum x_i,\sum x_i,\sum x_i^2$ in row order, and the right side is $(\sum y_i,\sum x_iy_i)^T$. Here the inputs are centred, so $\sum x_i=0$ and the equations separate: divide the first right-hand entry by 3 for b and the second by 2 for a. The positive diagonal entries also establish invertibility. Here the right-hand entries are $(0)+(1)+(8)=9$ and $(-1)(0)+0(1)+1(8)=8$. Thus $b=9/3=3$ and $a=8/2=4$.

</details>

**(c) [2 marks]** Compute the residuals and summed loss at the optimum.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$r=X\theta-y=(-1, 2, -1)$ (as a column); $L=6$.

**Marking:** 1 each.

**Study guide reference:** W2 §§2–6



**Study explanation:**

Evaluate the fitted line at each of the three inputs: the predictions are $(b-a,b,b+a)^T$. Subtract the matching targets, using the tutor's prediction-minus-target convention. Square each resulting residual, then add them; there is no division by 3 for the specified summed loss. Opposite residual signs do not cancel after squaring. The prediction column is $(-1, 3, 7)^T$. Subtract $(0, 1, 8)^T$ entry by entry to obtain the residuals in the model answer; their squares sum to 6.

</details>

**(d) [3 marks]** From $\theta=(0,0)^T$, compute the summed loss gradient and one gradient descent update with $\eta=0.1$.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

$\nabla L=2X^T(X\theta-y)=-2X^Ty=\begin{pmatrix}-18\\-16\end{pmatrix}$. The update is $\theta_{new}=\begin{pmatrix}1.8\\1.6\end{pmatrix}$.

**Marking:** 1 formula, 1 gradient, 1 update.

**Study guide reference:** W2 §§2–6



**Study explanation:**

At the zero parameter vector, all predictions are zero, so $r=-y$. The gradient therefore equals $-2X^Ty$ from part (b). Multiply both gradient entries by the learning rate and subtract from the original zero vector. This is one simultaneous step, not the analytic optimum; its result need not equal the normal-equation solution. Specifically, $\theta_{new}=(0,0)^T-0.1(-18, -16)^T=(1.8, 1.6)^T$.

</details>

#### Q2 — variational autoencoders (10 marks)

A VAE has Gaussian approximate posterior $q_\phi(z|x)$ and prior $p(z)=\mathcal N(0,1)$. Its objective is the evidence lower bound (ELBO) on the formula sheet.

**(a) [3 marks]** Explain the two ELBO terms and why reconstruction alone may not give a useful latent space for generation.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

Expected decoder log-likelihood rewards accurate reconstruction. KL discourages divergence from the prior. With only reconstruction, latent codes may occupy irregular regions or leave holes, so random prior samples may decode poorly.

**Marking:** 1 each point.

**Study guide reference:** W8 §§3–7



**Study explanation:**

The ELBO is maximised, so higher expected log-likelihood is desirable and larger KL divergence is penalised. The first term trains the decoder to reproduce observed data from encoder-sampled latents. The second encourages each conditional latent distribution to resemble the prior. Without this constraint, accurate reconstruction of training inputs does not require useful decoding at arbitrary prior samples; there can be holes between occupied latent regions.

</details>

**(b) [2 marks]** For one latent coordinate, take $\mu=1$, $\sigma=2$. Compute the KL divergence to three decimal places and state when it is zero.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$\frac12((1)^2+2^2-1-\ln(2^2))=1.307$. Zero at $\mu=0$, $\sigma=1$.

**Marking:** 1 each.

**Study guide reference:** W8 §§3–7



**Study explanation:**

Use $\frac12(\mu^2+\sigma^2-1-\ln\sigma^2)$ for the one-dimensional Gaussian against the standard normal. The supplied sigma is a standard deviation: square it inside both the variance term and the logarithm, and square the signed mean. The factor one half multiplies the entire bracket. KL is zero precisely when the two distributions agree, so mu is zero and sigma is one. Here $\mu^2=1$, $\sigma^2=4$, and $\ln\sigma^2=1.386294$, giving 1.306853 before rounding.

</details>

**(c) [3 marks]** Use reparameterisation with $\epsilon=0.5$. Compute $z$, give its two partial derivatives with respect to $\mu$ and $\sigma$, and explain why this helps backpropagation.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

$z=\mu+\sigma\epsilon=2$. Holding the sampled noise fixed, $\partial z/\partial\mu=1$, $\partial z/\partial\sigma=\epsilon=0.5$. Noise is independent of encoder parameters; the deterministic map is differentiable.

**Marking:** 1 sample, 1 derivatives, 1 explanation.

**Study guide reference:** W8 §§3–7



**Study explanation:**

The encoder parameters control mu and sigma but not the standard-normal draw epsilon. Substitute the stated values into $z=\mu+\sigma\epsilon$. With the draw fixed, this is an ordinary affine function of mu and sigma; its derivatives are 1 and epsilon respectively. The reconstruction gradient can thus propagate through z to the encoder outputs, despite the random draw.

</details>

**(d) [2 marks]** How would you generate an unseen example from the trained VAE?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Sample from the latent prior, rather than encoding a known input. Pass that latent through the trained decoder to produce the new example.

**Marking:** 1 each.

**Study guide reference:** W8 §§3–7



**Study explanation:**

Generation differs from reconstruction: no observed x is required to compute an encoder mean or variance. Instead draw a fresh z from the prior, standard normal in this question, and pass it to the trained decoder. Its output represents a newly generated observation (or parameters of its output distribution). The KL term during training helps make prior samples meaningful.

</details>

#### Q3 — sparse autoencoders (10 marks)

A sparse autoencoder has four nonnegative hidden activations $h=(2, 0, 2, 0)^T$ and decoder matrix $W_d=\begin{pmatrix}1 & 0 & 0 & 1\\0 & 1 & 1 & -1\end{pmatrix}$. Bias is zero and the input is $x=(3, 1)^T$. The objective is $\|x-W_dh\|_2^2+\lambda\|h\|_1$ with $\lambda=0.75$.

**(a) [3 marks]** Calculate the reconstruction and its summed squared error.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

$\hat x=W_dh=(2, 2)^T$; residual $\hat x-x=(-1, 1)^T$; error $=2$.

**Marking:** 1 reconstruction method, 1 reconstruction, 1 error.

**Study guide reference:** W9 §7; FORMULAS SAE L1 and TopK



**Study explanation:**

The decoder multiplication $W_dh$ is a weighted sum of its columns, with coefficients given by the hidden activations. Zero activations contribute nothing. Form the two-coordinate reconstruction, then subtract x and square and sum the coordinate errors. The reconstruction term ignores residual sign but penalises its magnitude.

</details>

**(b) [3 marks]** Calculate the L1 norm of the hidden code, the total objective and the number of nonzero activations.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

$\|h\|_1=4$. Total $=2+0.75(4)=5$. Nonzero count = 2.

**Marking:** 1 each.

**Study guide reference:** W9 §7; FORMULAS SAE L1 and TopK



**Study explanation:**

For a nonnegative code the L1 norm equals the sum of its entries, without cancellation. Multiply it by lambda and add the squared reconstruction error from (a). L0 is a different quantity: count nonzero entries, not their magnitudes. The objective balances reconstruction against activation magnitude; L0 describes how many dictionary features are used.

</details>

**(c) [2 marks]** Why use a wide hidden layer and a sparsity penalty together?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Width gives a large dictionary of candidate feature directions; sparsity encourages each observation to use only a small subset.

**Marking:** 1 each.

**Study guide reference:** W9 §7; FORMULAS SAE L1 and TopK



**Study explanation:**

Overcompleteness supplies many candidate decoder directions even when the input dimension is small. A sparsity penalty discourages using all of them for every example, favouring a small set of active directions. Width and sparsity therefore play complementary roles, unlike an unconstrained wide autoencoder that might copy its inputs.

</details>

**(d) [2 marks]** Describe one way to investigate whether an individual feature is interpretable, and why reconstruction quality must also be monitored.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Inspect the inputs with the strongest activation for common properties. Sparse but inaccurate codes may fail to capture the input, so monitor reconstruction as well.

**Marking:** 1 each.

**Study guide reference:** W9 §7; FORMULAS SAE L1 and TopK



**Study explanation:**

Inspect inputs producing a large activation for a given unit and look for a shared characteristic. Alternatively intervene on its decoder direction and inspect resulting model behaviour. A sparse but badly reconstructing code may discard substantial information, so interpretability/sparsity should be assessed alongside reconstruction quality rather than by active counts alone.

</details>

---

## Mock 08

### Section A — Short questions (50 marks)

Answer all 25 questions. Each question is worth 2 marks.

#### Q01 — 2 marks

A regression model $f(x)=ax$ is fitted by summed squared loss to inputs $(1, 2, 3)$ and targets $(8, 17, 23)$. Find $a$ (give an exact fraction or round to three decimal places).

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$a=\sum x_i y_i/\sum x_i^2=111/14=7.929$.

**Marking:** 1 for method, 1 for value.

**Study guide reference:** W2 §3



**Study explanation:**

With no intercept, minimise $L(a)=\sum_i(ax_i-y_i)^2$. Its derivative is $2\sum_i x_i(ax_i-y_i)$ by the chain rule. Set it to zero to obtain $a\sum_i x_i^2=\sum_i x_i y_i$. Here the denominator is $1^2+2^2+3^2=14$, and the numerator is $1(8)+2(17)+3(23)=111$. Dividing gives $111/14\approx7.929$. The quadratic coefficient is positive, so this is a minimum. Do not introduce an intercept when the model is explicitly $ax$.

</details>

#### Q02 — 2 marks

For $L(w)=9w^2$, take one gradient descent step from $w=8$ using $\eta=0.1$. Give the derivative and the new $w$.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$L\prime(w)=18w$, giving $144$ at the old point. $w_{new}=8-0.1(144)=-6.4$.

**Marking:** 1 each.

**Study guide reference:** W2 §6



**Study explanation:**

Use the power rule to differentiate $L(w)=9w^2$, giving $L\prime(w)=18w$. The derivative must be evaluated at the old weight 8, giving $18(8)=144$. Gradient descent subtracts the derivative times the learning rate: $8-0.1(144)=-6.4$. The sign matters: do not add the gradient. A single finite step is not necessarily the minimum or even a reduction in loss if the learning rate is large.

</details>

#### Q03 — 2 marks

A binary classifier assigns probability $0.80$ to class 1. Compute its cross-entropy loss for true labels 1 and 0, to three decimal places.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

For 1: $-\ln(0.80)=0.223$. For 0: $-\ln(0.20)=1.609$.

**Marking:** 1 each.

**Study guide reference:** W3 §2



**Study explanation:**

The binary loss is $-y\ln p-(1-y)\ln(1-p)$. When y=1 the second term is zero, so the true-class probability is 0.80 and the loss is $-\ln(0.80)=0.223144$. When y=0 the first term vanishes; the true-class probability is $1-0.80=0.20$ and the loss is $-\ln(0.20)=1.609438$. The incorrect high-confidence prediction is penalised more strongly. Use natural logarithms.

</details>

#### Q04 — 2 marks

A three-class classifier has logits $(1, 0, 3)$. Find the softmax probabilities to three decimal places.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Exponentiate and normalise by $\sum_j e^{a_j}=23.804$, giving $(0.114,0.042,0.844)$.

**Marking:** 1 for method, 1 for probabilities.

**Study guide reference:** W3 §4



**Study explanation:**

Softmax converts logits into positive probabilities by exponentiating and dividing by the common sum: $p_i=e^{a_i}/\sum_j e^{a_j}$. The three exponentials are approximately 2.718282, 1.000000, 20.085537. Their sum is 23.803819. Divide each exponential separately by this sum, yielding 0.114195, 0.042010, 0.843795 before final rounding. Their unrounded sum is 1. Equal logits produce equal probabilities; the largest logit has the largest probability.

</details>

#### Q05 — 2 marks

Distinguish a local minimum from a global minimum.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

A local minimum has no smaller value in some neighbourhood; a global minimum has no smaller value anywhere in the domain.

**Marking:** 1 each.

**Study guide reference:** W1 §5



**Study explanation:**

A local minimum has no lower objective value within some neighbourhood. A global minimum has no lower value anywhere in the permitted domain. Every global minimum is local, but an objective can have several local minima with different losses; a zero gradient alone does not prove either type.

</details>

#### Q06 — 2 marks

Why is a column of ones included in the design matrix for affine regression?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Multiplying that column by the intercept adds the same constant to every prediction; the intercept can then be fitted as part of $\theta$.

**Marking:** 1 each.

**Study guide reference:** W2 §4



**Study explanation:**

For $f(x)=b+xw$, augment every feature row with a leading 1. Multiplication by the parameter vector then produces $1\cdot b+xw$. This allows the intercept to be fitted using the same matrix normal equations or gradient formula as all other weights.

</details>

#### Q07 — 2 marks

What is the difference between a binary classifier score and a predicted class probability?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

The score can be any real number; sigmoid converts it to a probability in (0,1).

**Marking:** 1 each.

**Study guide reference:** W3 §1



**Study explanation:**

The score s is the raw affine or network output and can be any real number. The sigmoid converts it to $p=1/(1+e^{-s})$, which lies between 0 and 1 and is interpreted as a positive-class probability. The course prediction is 1 only for $s>0$, equivalently $p>0.5$.

</details>

#### Q08 — 2 marks

A fully connected network has widths $12\to 6\to 3$. How many trainable parameters, including biases, does each layer have?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

First: $12\times 6+6=78$. Second: $6\times 3+3=21$.

**Marking:** 1 each.

**Study guide reference:** W4 §2; FORMULAS Layer parameters



**Study explanation:**

Each output unit has one weight for every incoming coordinate plus its own bias. Layer 1 has weight matrix $12\times6$, giving $72$ weights, and 6 biases. Layer 2 has weight matrix $6\times3$, giving $18$ weights and 3 biases. In general the affine parameter count is $(d_{in}+1)d_{out}$. The input units themselves do not introduce a separate trainable layer.

</details>

#### Q09 — 2 marks

A hidden layer takes row $x=(8, -1)$, $W=\begin{pmatrix}1 & -1\\2 & 1\end{pmatrix}$ and $b=(-1, 2)$. Compute $a=xW+b$ and $\phi=\mathrm{ReLU}(a)$.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$a=(5, -7)$ and $\phi=(5, 0)$.

**Marking:** 1 each.

**Study guide reference:** W4 §2



**Study explanation:**

Use row-column multiplication: the first preactivation is $8(1)+(-1)(2)-1=5$, and the second is $8(-1)+(-1)(1)+2=-7$. Add each bias only once. Apply ReLU to each coordinate separately: $\max(0,5)=5$ and $\max(0,-7)=0$. Preactivation and activation are distinct arrays of the same shape.

</details>

#### Q10 — 2 marks

Why is the output-layer derivative for multiclass cross-entropy written with respect to logits rather than probabilities?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Backpropagation starts at the affine output. The derivative $p-y$ already includes the softmax and cross-entropy chain rule.

**Marking:** 1 each.

**Study guide reference:** W5 §3



**Study explanation:**

The final affine parameters determine logits a directly, while probabilities are a function of all logits through softmax. Applying the chain rule to the combined softmax and cross-entropy gives $\partial L/\partial a=p-y$. This is the derivative needed for the final weight and bias gradients, not $\partial L/\partial p$ alone.

</details>

#### Q11 — 2 marks

What is meant by a nonconvex neural-network training objective? Why does this matter for gradient descent?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

It may have local minima or stationary regions that are not global minima; gradient descent need not find the global optimum.

**Marking:** 1 each.

**Study guide reference:** W4 §5



**Study explanation:**

A nonconvex objective need not have one basin or globally optimal stationary points. Neural-network layers and nonlinearities make predictions depend on multiple interacting parameters, so gradient descent can reach different solutions depending on starting point and steps. A small gradient is not proof of the global optimum.

</details>

#### Q12 — 2 marks

A PCA covariance matrix has eigenvalues $(14, 9, 1)$. What fraction of the total variance is explained by the first component and by the first two together? Give fractions or three decimal places.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

First: $14/24=0.583$. First two: $23/24=0.958$.

**Marking:** 1 each.

**Study guide reference:** W7 §4



**Study explanation:**

For a covariance matrix, a principal direction has projected variance equal to its eigenvalue. All eigenvalues together give total variance, here $14+9+1=24$. Divide the largest eigenvalue by this total for PC1; for the first two, add their eigenvalues before dividing. This measures retained variance, not a fraction of the number of features or prediction accuracy.

</details>

#### Q13 — 2 marks

Why might PCA fail to recover the original sources of a mixture even if it captures all the variance?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

PCA imposes orthogonal directions; independent underlying sources can have nonorthogonal directions in the original coordinates.

**Marking:** 1 each.

**Study guide reference:** W7 §6



**Study explanation:**

Even if all principal components are retained, PCA merely rotates the centred observations into uncorrelated coordinates. It does not enforce statistical independence, and the variance-maximising axes can be mixtures of the original sources. ICA has a different criterion designed to disentangle independent sources.

</details>

#### Q14 — 2 marks

A VAE uses $\mu=2$ and $\sigma=2$. For a sampled $\epsilon=1.5$, compute $z$ and state which distribution $\epsilon$ is sampled from.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$z=\mu+\sigma\epsilon=5$. $\epsilon\sim\mathcal N(0,1)$.

**Marking:** 1 each.

**Study guide reference:** W8 §4



**Study explanation:**

The encoder gives mean mu and standard deviation sigma. Reparameterisation separates the randomness into a standard-normal draw epsilon, independent of these encoder outputs. Substitute in $z=\mu+\sigma\epsilon$: $2+2(1.5)=5$. Epsilon has mean zero and variance one; multiplying it by sigma scales the noise and adding mu shifts the resulting latent. Sigma is not squared in this sampling formula.

</details>

#### Q15 — 2 marks

What does the mean L0 measure in a sparse autoencoder? Why also measure reconstruction quality?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

It counts the mean number of active features per observation; sparsity alone can be achieved by reconstructing poorly.

**Marking:** 1 each.

**Study guide reference:** W9 §7



**Study explanation:**

L0 counts the number of nonzero activations for one input; mean L0 averages that count over examples. A low count indicates sparse use of the dictionary, but an all-zero code would also score well on sparsity alone. Reconstruction error checks whether the retained activations still explain the input.

</details>

#### Q16 — 2 marks

How does a denoising autoencoder differ from an ordinary reconstruction autoencoder?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

It receives a corrupted input but is trained to reconstruct the clean original; this encourages robust representations.

**Marking:** 1 each.

**Study guide reference:** W10 §4



**Study explanation:**

An ordinary AE receives x and aims to reproduce x. A denoising AE receives a corrupted version but is trained against the clean original x. The encoder/decoder must therefore use structure in the data to reconstruct information rather than simply copying the corrupted input.

</details>

#### Q17 — 2 marks

A $52\times 52$ image undergoes a $5\times 5$ convolution with stride 1 and padding 2 on each side, then $2\times 2$ max pooling with stride 2 and no padding. Give the spatial dimensions after each operation.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Convolution: $\lfloor(52+2(2)-5)/1\rfloor+1=52$, so $52\times 52$. Pooling: $26\times 26$.

**Marking:** 1 each.

**Study guide reference:** W9 §2



**Study explanation:**

Use $N_{out}=\lfloor(N+2P-K)/S\rfloor+1$ for each spatial dimension. Padding adds 2 on each side, so the numerator is $52+2(2)-5=51$. Divide by stride 1, floor, and add one, giving 52. The image and kernel are square so both dimensions agree. Pooling now acts on that output, using $\lfloor(52-2)/2\rfloor+1=26$, with no padding. Do not apply the pooling calculation directly to the original image.

</details>

#### Q18 — 2 marks

An ordinary convolution has 10 input channels, 20 output channels and a $3\times 3$ kernel. How many trainable weights and biases are there in total?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Weights: $10\times 20\times 3^2=1800$. Including $20$ biases: $1820$.

**Marking:** 1 for weights, 1 for total.

**Study guide reference:** W9 §2



**Study explanation:**

Each output channel uses a spatial kernel for every input channel, so one filter has $10\cdot3^2=90$ weights. There are 20 such filters, giving $20\cdot90=1800$ weights. Add exactly one bias per output channel, i.e. 20. Spatial reuse means there is not a different parameter for every output pixel. The calculation assumes an ordinary (not depthwise) convolution.

</details>

#### Q19 — 2 marks

What is the additional output of Mask R-CNN compared with Faster R-CNN? Why is it useful?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

A per-instance pixel mask is predicted in addition to class and box; it identifies the shape of each detected object.

**Marking:** 1 each.

**Study guide reference:** W10 §3



**Study explanation:**

Faster R-CNN predicts object boxes and classes. Mask R-CNN additionally predicts a pixel mask for each detected instance. This locates an object's detailed spatial extent and separates objects of the same class, rather than returning only rectangular locations.

</details>

#### Q20 — 2 marks

Why are YOLO and SSD described as one-stage detectors?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

They directly predict boxes and class information without a separate proposal-then-classification stage.

**Marking:** 1 for direct predictions, 1 for avoiding separate stage.

**Study guide reference:** W10 §3



**Study explanation:**

YOLO and SSD predict detections in a single detection pipeline from feature maps rather than first generating separate region proposals and then classifying each region as in two-stage detectors. The one-stage description concerns the detection pipeline, not the number of neural network layers.

</details>

#### Q21 — 2 marks

An autoregressive language model assigns the three successive observed tokens conditional probabilities $(0.5, 0.34, 0.8)$. Calculate the joint probability and its negative natural logarithm (give the latter to three decimal places).

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Joint probability $=0.5\times 0.34\times 0.8=0.1360$. Negative log $=1.995$.

**Marking:** 1 each.

**Study guide reference:** W11 §5; FORMULAS Autoregressive factorisation



**Study explanation:**

Autoregressive modelling factorises the probability into conditional probabilities: $p(w_1,w_2,w_3)=p(w_1)p(w_2|w_1)p(w_3|w_1,w_2)$. Multiply the given numbers, $0.5\times0.34\times0.8=0.136000$. Negative natural logarithm gives $-\ln(0.136000)=1.995100$. Equivalently, add the three individual negative log probabilities. These are observed-token probabilities at successive positions, not three alternative classes to sum.

</details>

#### Q22 — 2 marks

What is the role of the token-wise feedforward block in a transformer? How does it differ from attention?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

It transforms each token representation separately; attention combines information across positions.

**Marking:** 1 each.

**Study guide reference:** W11 §4



**Study explanation:**

The feedforward block transforms each token's feature vector using the same learned nonlinear network independently at every position. Attention instead mixes information across token positions through query-key-dependent weighted sums. These two operations contribute complementary kinds of representation processing.

</details>

#### Q23 — 2 marks

Why can next-token training compute losses at many positions in parallel even though generation is sequential?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

All target sequences are available during training and masking enforces allowed context; at generation the next token must be chosen before it can be used as input.

**Marking:** 1 each.

**Study guide reference:** W11 §5



**Study explanation:**

The entire target sequence is already known during training, allowing shifted target labels for many positions to be evaluated in parallel with a causal mask. At generation time the next context contains the model's actual newly selected token, so the next step must wait for it.

</details>

#### Q24 — 2 marks

What is the role of the BERT CLS representation? What is the role of SEP?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

CLS can supply a representation to a classifier; SEP separates text segments.

**Marking:** 1 each.

**Study guide reference:** W11 §5



**Study explanation:**

The special CLS token provides a contextual representation that can be used by a classifier for the whole input. SEP marks the separation between text segments, helping represent paired inputs or boundaries. Neither is simply a normal content word with an ordinary task-independent meaning.

</details>

#### Q25 — 2 marks

Why does standard self-attention become costly for long sequences?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

It constructs scores for pairs of tokens; the score matrix contains a quadratic number of entries.

**Marking:** 1 each.

**Study guide reference:** W9 §6



**Study explanation:**

For n token positions, every query is compared with n keys, so the raw attention score array contains $n^2$ entries. With fixed feature dimensions this causes quadratic score computation and storage growth; doubling n gives four times as many entries.

</details>

### Section B — Long questions (20 marks)

Answer two of the following three questions. All three model solutions are included.

#### Q1 — binary logistic classification (10 marks)

An affine classifier has score $s=b+ax$, probability $p=\sigma(s)$ and class rule $h=1$ if $s>0$, otherwise 0. The training inputs are $(-3, 0, 3)$, with labels $(0, 1, 1)$. Initially $b=0$, $a=1$. Use summed logistic loss.

**(a) [3 marks]** Give the decision boundary, the three predicted labels and the mistake count.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

Boundary $x=0$; labels $(0, 0, 1)$; mistakes $=1$.

**Marking:** 1 each.

**Study guide reference:** W3 §§1–3



**Study explanation:**

Solve $b+ax=0$ for the boundary. Substitute each listed input into the old affine score and apply the strict-positive rule separately: class 1 only when $s>0$, so a score of zero gives class 0. Compare each prediction with its corresponding target and count unequal entries; do not count probability differences as fractional mistakes. The initial scores are $(-3, 0, 3)$ since b=0 and a=1. Compare the resulting labels directly against $(0, 1, 1)$.

</details>

**(b) [3 marks]** Compute the three probabilities and the total logistic loss to three decimal places.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

$p=(0.047,0.500,0.953)$. Per-example losses $(0.049,0.693,0.049)$; total $L=0.790$.

**Marking:** 1 probabilities, 1 correct loss method, 1 total.

**Study guide reference:** W3 §§1–3



**Study explanation:**

For each score evaluate $p=1/(1+e^{-s})$. The true label determines its negative log-likelihood: $-\ln p$ if y=1 and $-\ln(1-p)$ if y=0. Sum the three terms rather than averaging. Use natural logarithms and keep unrounded probabilities through the total to avoid accumulated rounding errors. In input order the true-class probabilities are 0.952574, 0.500000, 0.952574. Their negative logs are 0.048587, 0.693147, 0.048587. Add before rounding.

</details>

**(c) [2 marks]** Using $\partial L/\partial s_i=p_i-y_i$, calculate the gradient with respect to $(b,a)$ and take a step with $\eta=0.2$. Use unrounded probabilities.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Gradient $X^T(p-y)=(-0.500,-0.285)^T$. New $(b,a)=(0.100,1.057)$.

**Marking:** 1 each.

**Study guide reference:** W3 §§1–3



**Study explanation:**

For one observation $\partial_s L=p-y$. Since $\partial_b s=1$ and $\partial_a s=x$, the intercept gradient is $\sum_i(p_i-y_i)$ and the slope gradient is $\sum_i x_i(p_i-y_i)$. Equivalently form $X^T(p-y)$ using rows $(1,x_i)$. Subtract 0.2 times each gradient from the corresponding old parameter simultaneously; the probabilities must all come from the original forward pass. The score derivatives are $(0.047426, -0.500000, -0.047426)$. Their sum is -0.500000; the slope gradient is the sum of $(-0.142278, -0.000000, -0.142278)$, giving -0.284555. The step then gives the new values in the answer.

</details>

**(d) [2 marks]** Why does a reduction in logistic loss not guarantee a reduction in mistake count?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Loss depends on confidence as well as class decisions. Probabilities can improve without crossing the decision threshold (and improvements on some observations may offset new mistakes).

**Marking:** 1 confidence, 1 threshold explanation.

**Study guide reference:** W3 §§1–3



**Study explanation:**

The hard decision changes only when a score crosses zero. Logistic loss also depends on confidence, so making an already-correct example more confidently correct lowers loss while its class remains unchanged. Since total loss sums contributions, improvements on several examples can outweigh deterioration on another. It is a differentiable surrogate, not the mistake count itself.

</details>

#### Q2 — causal self-attention (10 marks)

Three token embeddings are $x_1=(1, 0)$, $x_2=(3, 1)$ and $x_3=(0, 1)$. Use a single attention head, identity query, key and value maps, and ignore the $1/\sqrt d$ scaling. Rows are queries; columns are keys.

**(a) [3 marks]** Calculate the $3\times3$ raw score matrix $S=QK^T$.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

$S=\begin{pmatrix}1 & 3 & 0\\3 & 10 & 1\\0 & 1 & 1\end{pmatrix}$.

**Marking:** 3 for correct matrix; deduct 1 per incorrect entry, minimum 0.

**Study guide reference:** W9 §6; W10 §6; W11 §4



**Study explanation:**

Because all three projection matrices are identity, Q, K and V are just the supplied embeddings in rows. The entry $S_{ij}$ is the dot product of embedding i with embedding j. Diagonal entries are squared lengths and off-diagonal entries are pairwise inner products; S is symmetric in this special identity-map example. There is no scaling in this question. For example, the first row consists of $x_1\cdot x_1=1$, $x_1\cdot x_2=3$ and $x_1\cdot x_3=0$. Compute the remaining rows by the same rule.

</details>

**(b) [2 marks]** State which entries the causal mask removes and explain why.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$S_{12},S_{13},S_{23}$ become $-\infty$ so their weights are zero. Later tokens must not leak into earlier next-token predictions.

**Marking:** 1 entries, 1 explanation.

**Study guide reference:** W9 §6; W10 §6; W11 §4



**Study explanation:**

Rows index the querying position and columns index the attended position. Position 1 cannot see 2 or 3, and position 2 cannot see 3; position 3 can see all three. Replace forbidden entries with negative infinity before row-wise softmax. Their exponentials become zero, preventing future-token information from entering an earlier prediction.

</details>

**(c) [3 marks]** Calculate the attention output at positions 1 and 2, to three decimal places.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

Position 1 attends only to itself: $(1, 0)$. Position 2 weights $(0.001,0.999)$ on tokens 1 and 2, giving $(2.998,0.999)$.

**Marking:** 1 position 1, 1 weights, 1 position 2.

**Study guide reference:** W9 §6; W10 §6; W11 §4



**Study explanation:**

For the first row only one score survives, so its exponential divided by itself equals 1 and the output is $v_1=x_1$. For the second row, use $D=e^{S_{21}}+e^{S_{22}}$ and weights $e^{S_{21}}/D$ and $e^{S_{22}}/D$. Multiply each weight by its whole value vector and add componentwise. The third weight is zero. Keep full precision until rounding the final coordinates. The allowed scores are $(3, 10)$, so the denominator is $e^{3}+e^{10}$. The unrounded output is approximately $(2.99818, 0.999089)$. This explains the rounded values in the answer.

</details>

**(d) [2 marks]** Explain how the score-matrix size grows with sequence length and why earlier keys and values can be cached at generation time.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

For $n$ tokens there are $n^2$ entries. Causal masking makes earlier representations independent of appended future tokens, so earlier keys and values can be reused.

**Marking:** 1 each.

**Study guide reference:** W9 §6; W10 §6; W11 §4



**Study explanation:**

The score matrix has one entry for every ordered query-key pair, so with n positions it has $n^2$ entries. Doubling n quadruples this count. During autoregressive generation, earlier causal representations cannot depend on tokens appended later, so store their projected keys and values. The new query still attends to the history, and the cache requires growing memory.

</details>

#### Q3 — vision architectures (10 marks)

A vision system uses an ordinary $3\times 3$ convolution with 6 input channels and 12 output channels. Compare it to a depthwise spatial convolution (one filter per input channel) followed by a pointwise convolution with 12 outputs. Ignore biases.

**(a) [3 marks]** Calculate the weight counts for the ordinary and depthwise-separable alternatives.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

Ordinary: $3^2\times 6\times 12=648$. Depthwise: $3^2\times 6=54$; pointwise: $6\times 12=72$; total $126$.

**Marking:** 1 ordinary, 1 depthwise and pointwise counts, 1 total.

**Study guide reference:** W10 §§2–4



**Study explanation:**

For ordinary convolution, every output channel has a spatial kernel for every input channel, giving $K^2C_{in}C_{out}$ weights. For depthwise-separable convolution, depthwise filtering uses $K^2C_{in}$ weights and pointwise channel mixing uses $C_{in}C_{out}$. Add these latter terms. The question asks for weights, not biases; keep the two conventions distinct.

</details>

**(b) [2 marks]** Explain the purpose of a residual connection $y=x+F(x)$ and the shape requirement.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

It allows learning a residual transformation while preserving an identity path. The shapes must match for addition (or a projection must make them compatible).

**Marking:** 1 each.

**Study guide reference:** W10 §§2–4



**Study explanation:**

A residual block adds an identity path to a learned transformation: $y=x+F(x)$. It can retain the input while learning an adjustment, and the backward chain includes a direct gradient contribution from the identity path. Addition is coordinatewise, so the shapes must match or be made compatible by a projection.

</details>

**(c) [3 marks]** The system must find multiple objects and return a separate pixel mask for each. Name the task, identify a suitable architecture from the lectures and explain its additional prediction.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

Instance segmentation. Mask R-CNN is suitable; in addition to boxes and classes it predicts a mask for each instance.

**Marking:** 1 task, 1 architecture, 1 explanation.

**Study guide reference:** W10 §§2–4



**Study explanation:**

Multiple objects with individual pixel masks require instance segmentation, not image classification or semantic segmentation alone. Mask R-CNN extends a two-stage detector with a mask prediction branch for each detected instance. It therefore returns more than a class and a bounding rectangle: it estimates the object's pixel-level extent.

</details>

**(d) [2 marks]** Contrast GAN generation with a denoising autoencoder training objective.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

A GAN learns a generator from random latents through competition with a discriminator. A denoising AE reconstructs clean inputs from corrupted versions.

**Marking:** 1 each.

**Study guide reference:** W10 §§2–4



**Study explanation:**

GAN training is adversarial: random latents enter a generator and the discriminator distinguishes real and generated examples, supplying a learning signal. A denoising AE instead takes a corrupted observed input and predicts its clean counterpart using a reconstruction objective. The two objectives differ in both the source of input and the criterion for training.

</details>

---

## Mock 09

### Section A — Short questions (50 marks)

Answer all 25 questions. Each question is worth 2 marks.

#### Q01 — 2 marks

A least-squares predictor has no input and always predicts $b$. The targets are $(10, 12, 14, 16)$. Find the optimal $b$.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

The optimal constant is the target mean: $b=13$.

**Marking:** 1 for mean, 1 for value.

**Study guide reference:** W2 §3



**Study explanation:**

The same prediction b is used for every target, so $L(b)=\sum_i(b-y_i)^2$. Differentiating gives $L\prime(b)=2\sum_i(b-y_i)=2(4b-52)$. Setting the derivative to zero gives $b=52/4=13$. The coefficient of $b^2$ is positive, so this stationary point is the global minimum, not a maximum. This explains why the mean is optimal for squared loss.

</details>

#### Q02 — 2 marks

Compute the matrix product $\begin{pmatrix}9 & 1\\2 & 1\end{pmatrix}\begin{pmatrix}1 & 2\\3 & 1\end{pmatrix}$.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Row-column multiplication gives $\begin{pmatrix}12 & 19\\5 & 5\end{pmatrix}$.

**Marking:** 1 for correct method, 1 for all entries.

**Study guide reference:** W1 §2



**Study explanation:**

Multiply each row of the first matrix by each column of the second. The four entries, in row order, are $9(1)+1(3)=12$, $9(2)+1(1)=19$, $2(1)+1(3)=5$, and $2(2)+1(1)=5$. Assemble them as a $2\times2$ matrix. The inner dimension 2 is summed over; elementwise multiplication would not give this result.

</details>

#### Q03 — 2 marks

A binary classifier uses score $s=10x-50$ and the course rule $h=1$ only when $s>0$. Find the boundary and the label at $x=5$.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Solve $s=0$, giving $x=5$. The score at the test point is $0$, so the label is 0.

**Marking:** 1 each.

**Study guide reference:** W3 §1



**Study explanation:**

The boundary occurs when the score changes sign, i.e. $10x-50=0$, giving $x=5$. At the test point substitute $x=5$ to obtain $s=10(5)-50=0$. The rule is strict: class 1 requires a positive score; negative or zero scores give class 0. Equivalently a zero score has sigmoid probability 0.5 and is assigned class 0 by the course convention.

</details>

#### Q04 — 2 marks

A three-class classifier has logits $(2, 1, -1)$. Find the softmax probabilities to three decimal places.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Exponentiate and normalise by $\sum_j e^{a_j}=10.475$, giving $(0.705,0.259,0.035)$.

**Marking:** 1 for method, 1 for probabilities.

**Study guide reference:** W3 §4



**Study explanation:**

Softmax converts logits into positive probabilities by exponentiating and dividing by the common sum: $p_i=e^{a_i}/\sum_j e^{a_j}$. The three exponentials are approximately 7.389056, 2.718282, 0.367879. Their sum is 10.475217. Divide each exponential separately by this sum, yielding 0.705385, 0.259496, 0.035119 before final rounding. Their unrounded sum is 1. Equal logits produce equal probabilities; the largest logit has the largest probability.

</details>

#### Q05 — 2 marks

Why does a low training squared loss not establish that a regression model generalises well?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

The loss measures fit to training observations only; performance on unseen observations may differ.

**Marking:** 1 each.

**Study guide reference:** W2 §2



**Study explanation:**

Training loss compares the model's predictions only with examples used to fit its parameters. A flexible model may capture training-specific variation or noise rather than the underlying relationship. A separate validation/test set measures whether low error transfers to unseen observations.

</details>

#### Q06 — 2 marks

Why does the class with the largest logit also have the largest softmax probability?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

The exponential is strictly increasing; division by the same positive denominator preserves ordering.

**Marking:** 1 each.

**Study guide reference:** W3 §4



**Study explanation:**

Softmax has $p_i=e^{a_i}/\sum_j e^{a_j}$. If $a_i>a_k$ then $e^{a_i}>e^{a_k}$ because exponential is strictly increasing. The denominator is the same positive number for both, preserving their order, including equality for tied logits.

</details>

#### Q07 — 2 marks

What are the normal equations for summed least squares, and what condition allows their solution by an inverse?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$X^TX\theta=X^Ty$; $X^TX$ must be invertible (full column rank of $X$).

**Marking:** 1 each.

**Study guide reference:** W2 §4



**Study explanation:**

For residual $r=X\theta-y$ the summed squared loss gradient is $2X^Tr$. Setting it to zero gives $X^TX\theta=X^Ty$. If X has full column rank, its Gram matrix is invertible, giving a unique parameter solution by multiplying by the inverse.

</details>

#### Q08 — 2 marks

A fully connected network has widths $13\to 3\to 4$. How many trainable parameters, including biases, does each layer have?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

First: $13\times 3+3=42$. Second: $3\times 4+4=16$.

**Marking:** 1 each.

**Study guide reference:** W4 §2; FORMULAS Layer parameters



**Study explanation:**

Each output unit has one weight for every incoming coordinate plus its own bias. Layer 1 has weight matrix $13\times3$, giving $39$ weights, and 3 biases. Layer 2 has weight matrix $3\times4$, giving $12$ weights and 4 biases. In general the affine parameter count is $(d_{in}+1)d_{out}$. The input units themselves do not introduce a separate trainable layer.

</details>

#### Q09 — 2 marks

A ReLU unit has preactivation $a(x)=10x-30$. Give its activation as a piecewise function and sketch it.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$\phi(x)=0$ for $x\le 3$ and $10x-30$ for $x>3$. The breakpoint is $(3,0)$.

Sketch: draw the horizontal zero branch on the stated inactive side and the straight-line active branch, joining at the given breakpoint. The slope is the coefficient of $x$ in the active expression.

**Marking:** 1 for piecewise rule, 1 for correct sketch (breakpoint and slope).

**Study guide reference:** W4 §4



**Study explanation:**

ReLU is $\max(0,a(x))$. Solve $10x-30=0$ to obtain the breakpoint $x=3$. The affine argument is positive to the right of this breakpoint because its slope is 10; on that side the output equals the affine function, while on the other side it is zero. At the breakpoint both expressions give zero. Draw a horizontal zero branch and an active straight branch with slope 10, meeting continuously at $(3,0)$.

</details>

#### Q10 — 2 marks

What is the role of nonlinearities between successive affine layers?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Without them the composition is another affine mapping; nonlinearities allow more complex functions and decision boundaries.

**Marking:** 1 each.

**Study guide reference:** W4 §2



**Study explanation:**

Composing two affine maps yields $(xW_1+b_1)W_2+b_2=x(W_1W_2)+(b_1W_2+b_2)$, still affine in x. ReLU introduces piecewise changes of slope between maps, allowing nonlinear features and decision boundaries that a single affine map cannot represent.

</details>

#### Q11 — 2 marks

Distinguish full-batch gradient descent from minibatch gradient descent.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Full-batch updates use the whole training set; minibatch updates use a subset at a time.

**Marking:** 1 each.

**Study guide reference:** W5 §4



**Study explanation:**

Full-batch descent computes the gradient using every training observation before taking one step. Minibatch descent uses a smaller group, takes a step, then proceeds to further groups. The resulting gradient is a subset estimate and can differ from the full dataset gradient; an epoch is one pass through the training data.

</details>

#### Q12 — 2 marks

A PCA covariance matrix has eigenvalues $(15, 10, 1)$. What fraction of the total variance is explained by the first component and by the first two together? Give fractions or three decimal places.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

First: $15/26=0.577$. First two: $25/26=0.962$.

**Marking:** 1 each.

**Study guide reference:** W7 §4



**Study explanation:**

For a covariance matrix, a principal direction has projected variance equal to its eigenvalue. All eigenvalues together give total variance, here $15+10+1=26$. Divide the largest eigenvalue by this total for PC1; for the first two, add their eigenvalues before dividing. This measures retained variance, not a fraction of the number of features or prediction accuracy.

</details>

#### Q13 — 2 marks

How does whitening differ from ordinary PCA rotation?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

PCA rotates to uncorrelated components; whitening additionally rescales nonzero-variance components to unit variance.

**Marking:** 1 each.

**Study guide reference:** W7 §4



**Study explanation:**

PCA rotates centred data into principal directions, with score variances equal to the eigenvalues. Whitening further divides each score by the square root of its positive eigenvalue, giving unit variance. Rotation alone does not equalise variances; zero-variance directions cannot be divided by zero.

</details>

#### Q14 — 2 marks

For $q(z|x)=\mathcal N(-1,1.5^2)$ and $p(z)=\mathcal N(0,1)$, calculate their KL divergence to three decimal places.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$\tfrac12((-1)^2+1.5^2-1-\ln(1.5^2))=0.720$. (The first square is of the mean, including its sign.)

**Marking:** 1 for substitution, 1 for value.

**Study guide reference:** W8 §5



**Study explanation:**

The Gaussian KL formula is $\frac12(\mu^2+\sigma^2-1-\ln\sigma^2)$. The second quantity inside the distribution is variance, so here $\sigma^2=2.25$ and $\mu^2=1$. The log term is $\ln(2.25)=0.810930$. Substitute all four terms into the bracket and multiply by one half: the result is 0.719535, then round to three decimals. KL compares the whole posterior distribution with the prior, not a single sampled latent.

</details>

#### Q15 — 2 marks

Contrast the generator and discriminator in a GAN.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

The generator maps random latents to synthetic data; the discriminator distinguishes real and generated samples.

**Marking:** 1 each.

**Study guide reference:** W10 §4



**Study explanation:**

The generator converts a sampled latent into a synthetic image or other observation. The discriminator is trained to distinguish real observations from generated ones. The generator is trained to improve its ability to produce realistic samples through that adversarial signal rather than by reconstructing a particular input.

</details>

#### Q16 — 2 marks

What is mode collapse in a GAN? Why is it undesirable?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

The generator covers too little of the data distribution; generated examples lack the diversity of real data.

**Marking:** 1 each.

**Study guide reference:** W10 §4



**Study explanation:**

Mode collapse means generated samples represent only a small subset of the real distribution's possible patterns. A generator might make realistic individual images but repeat similar types, failing to match the distribution's diversity. Good visual quality of a few samples therefore does not establish good coverage.

</details>

#### Q17 — 2 marks

A $56\times 56$ image undergoes a $3\times 3$ convolution with stride 1 and padding 1 on each side, then $2\times 2$ max pooling with stride 2 and no padding. Give the spatial dimensions after each operation.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Convolution: $\lfloor(56+2(1)-3)/1\rfloor+1=56$, so $56\times 56$. Pooling: $28\times 28$.

**Marking:** 1 each.

**Study guide reference:** W9 §2



**Study explanation:**

Use $N_{out}=\lfloor(N+2P-K)/S\rfloor+1$ for each spatial dimension. Padding adds 1 on each side, so the numerator is $56+2(1)-3=55$. Divide by stride 1, floor, and add one, giving 56. The image and kernel are square so both dimensions agree. Pooling now acts on that output, using $\lfloor(56-2)/2\rfloor+1=28$, with no padding. Do not apply the pooling calculation directly to the original image.

</details>

#### Q18 — 2 marks

An ordinary convolution has 11 input channels, 22 output channels and a $5\times 5$ kernel. How many trainable weights and biases are there in total?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Weights: $11\times 22\times 5^2=6050$. Including $22$ biases: $6072$.

**Marking:** 1 for weights, 1 for total.

**Study guide reference:** W9 §2



**Study explanation:**

Each output channel uses a spatial kernel for every input channel, so one filter has $11\cdot5^2=275$ weights. There are 22 such filters, giving $22\cdot275=6050$ weights. Add exactly one bias per output channel, i.e. 22. Spatial reuse means there is not a different parameter for every output pixel. The calculation assumes an ordinary (not depthwise) convolution.

</details>

#### Q19 — 2 marks

What do the contracting and expanding paths of U-Net achieve?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

The contracting path builds higher-level features at reduced resolution; the expanding path recovers spatial resolution for pixel-level prediction.

**Marking:** 1 each.

**Study guide reference:** W10 §3



**Study explanation:**

The contracting path reduces spatial dimensions while learning more contextual features. The expanding path upsamples or otherwise restores spatial resolution, combining features for dense prediction. This encoder-decoder organisation is suitable when each original pixel needs a prediction.

</details>

#### Q20 — 2 marks

Why does U-Net include skip connections between corresponding encoder and decoder stages?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Earlier high-resolution features provide spatial detail to the expanding path; this helps localisation in segmentation.

**Marking:** 1 each.

**Study guide reference:** W10 §3



**Study explanation:**

Downsampling in the encoder discards fine spatial information. Passing high-resolution features directly to the corresponding decoder stages supplies those details during upsampling. The decoder can combine broad contextual features with precise localisation information for segmentation.

</details>

#### Q21 — 2 marks

For self-attention on 12 tokens, $Q$ and $K$ have 2 columns and $V$ has 5 columns. State the shapes of the score matrix and the final attention output.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$QK^T$ has shape $12\times 12$; multiplying attention weights by $V$ gives $12\times 5$.

**Marking:** 1 each.

**Study guide reference:** W11 §4; FORMULAS Dimensions



**Study explanation:**

Rows represent tokens, so Q and K are both $12\times2$ while V is $12\times5$. Multiplying Q by $K^T$ contracts the key dimension: $(12\times2)(2\times12)$ gives $12\times12$. Row-wise softmax keeps this shape. Multiply the resulting attention weights by V, $(12\times12)(12\times5)$, giving $12\times5$. Each token obtains a weighted mixture of value vectors, whose width is the value dimension.

</details>

#### Q22 — 2 marks

What is the difference between a pretrained language model and fine-tuning it for a task?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Pretraining learns general language patterns from the original objective; fine-tuning adapts parameters to a particular task.

**Marking:** 1 each.

**Study guide reference:** W11 §5



**Study explanation:**

Pretraining optimises a general objective on the initial large corpus, learning broadly useful language representations. Fine-tuning starts from those learned weights and updates them on a specific task or dataset. It adapts the model rather than learning all language representations from scratch.

</details>

#### Q23 — 2 marks

How is autoregressive image generation in PixelCNN analogous to language generation?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Both factorise a joint probability into conditional predictions in a chosen order; both generate sequentially while restricting access to future positions.

**Marking:** 1 each.

**Study guide reference:** W10 §4



**Study explanation:**

PixelCNN chooses an order of pixels and predicts each from preceding pixels, just as a causal language model predicts a token from earlier tokens. The joint probability factors into conditional probabilities; masked operations prevent access to ungenerated future values. Generation proceeds in the chosen order.

</details>

#### Q24 — 2 marks

What are the two kinds of embedding vectors in the skip-gram softmax model? How are they compared?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

A centre vector $v_c$ and a context vector $u_o$; their dot product determines the compatibility score.

**Marking:** 1 each.

**Study guide reference:** W11 §3



**Study explanation:**

The skip-gram model has one learned embedding for the centre role and another for the context/output role of each vocabulary item. For a centre c and context o the score is $u_o^Tv_c$. Softmax normalises such scores over candidate context items, encouraging likely observed pairs.

</details>

#### Q25 — 2 marks

What is temporal attention used for in an encoder-decoder translation model?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

It assigns weights to source sequence positions; this provides relevant source information instead of relying solely on one fixed summary.

**Marking:** 1 each.

**Study guide reference:** W11 §4



**Study explanation:**

The decoder forms a query from its current state and uses scores to weight representations at different encoder/source time positions. It obtains a context vector as their weighted sum. This lets each output step retrieve different source information instead of relying only on one fixed-length final state.

</details>

### Section B — Long questions (20 marks)

Answer two of the following three questions. All three model solutions are included.

#### Q1 — backpropagation (10 marks)

Consider $a=xW_1$, $h=\mathrm{ReLU}(a)$, $f=hW_2$ and $L=(f-y)^2$. All biases are fixed at zero. Use the row convention, with $x=(4, 1)$, $W_1=\begin{pmatrix}1 & -1\\-1 & 1\end{pmatrix}$, $W_2=\begin{pmatrix}3\\2\end{pmatrix}$ and $y=2$.

**(a) [3 marks]** Compute the preactivation, activation, prediction and loss.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

$a=(3, -3)$, $h=(3, 0)$, $f=9$ and $L=49$.

**Marking:** 1 preactivation, 1 activation, 1 prediction and loss.

**Study guide reference:** W5 §§1–4



**Study explanation:**

Multiply the row input by each column of $W_1$ to get the two preactivations. The first column is $(1,-1)^T$ and the second its negative, so the two entries are $x_1-x_2$ and $-x_1+x_2$. ReLU keeps the positive entry and zeros the negative one. Dot that activation row with $W_2$ to obtain the scalar f, subtract y, and square the residual. Save a and h for the backward pass. Numerically, $a_1=4-1=3$, $a_2=-3$, and $f=3(3)+0(2)=9$. The residual is 7.

</details>

**(b) [3 marks]** Compute $\partial L/\partial f$ and the weight gradient $\partial L/\partial W_2$.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

$\partial_f L=2(f-y)=14$. By the chain rule $\partial_{W_2}L=h^T\partial_f L=\begin{pmatrix}42\\0\end{pmatrix}$.

**Marking:** 1 output derivative, 1 chain rule, 1 vector.

**Study guide reference:** W5 §§1–4



**Study explanation:**

For squared loss, the outer derivative with respect to the scalar f is twice its residual. Each output weight multiplies one hidden activation, so $\partial f/\partial W_{2,i}=h_i$. Multiply by $2(f-y)$ using the chain rule. In row notation the complete weight gradient is the column $h^T\partial_f L$; an inactive hidden output also gives zero derivative for its outgoing weight. Here $2(9-2)=14$ and the two output-weight derivatives are $3(14)=42$ and $0(14)=0$.

</details>

**(c) [2 marks]** Compute the row gradients $\partial L/\partial h$ and $\partial L/\partial a$.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$\partial_h L=(42, 28)$; apply the ReLU mask $(1,0)$ to obtain $\partial_a L=(42, 0)$.

**Marking:** 1 each.

**Study guide reference:** W5 §§1–4



**Study explanation:**

Each hidden activation affects f through its corresponding entry of $W_2$, so the activation derivative row is $\partial_f L\,W_2^T$. To pass from h to a, multiply componentwise by the ReLU step mask: 1 at positive a and 0 at negative a. This may block a gradient even when the derivative with respect to the activation itself is nonzero. The two hidden activation derivatives are $14(3)=42$ and $14(2)=28$. After the mask only the first remains.

</details>

**(d) [2 marks]** Compute $\partial L/\partial W_1$ and identify the column that remains unchanged by gradient descent.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$x^T\partial_a L=\begin{pmatrix}168 & 0\\42 & 0\end{pmatrix}$. Column 2 is zero because its hidden ReLU is inactive.

**Marking:** 1 matrix, 1 column and reason.

**Study guide reference:** W5 §§1–4



**Study explanation:**

For each weight $W_{1,ij}$, $\partial a_j/\partial W_{1,ij}=x_i$. The chain rule gives $\partial L/\partial W_{1,ij}=x_i(\partial L/\partial a_j)$, so take the outer product, not a dot product. The inactive hidden unit's shared derivative is zero, making its whole incoming column zero. Subtracting any learning rate times a zero gradient leaves those weights unchanged for this observation. The first column is $42(4, 1)^T$ and the second is $0(4, 1)^T$, giving the matrix shown.

</details>

#### Q2 — principal component analysis (10 marks)

A centred two-feature dataset has sample covariance $C=\begin{pmatrix}6 & 3\\3 & 6\end{pmatrix}$. You may use candidate eigenvectors $(1,1)^T$ and $(1,-1)^T$. The original feature mean is $\mu=(1,1)$ and one original row observation is $x=(5, 3)$.

**(a) [3 marks]** Verify that both candidate vectors are eigenvectors, find their eigenvalues, and normalise the vectors.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

Multiplication gives $C(1,1)^T=9(1,1)^T$ and $C(1,-1)^T=3(1,-1)^T$. Divide each vector by $\sqrt2$.

**Marking:** 1 per eigenpair, 1 normalisation.

**Study guide reference:** W7 §§2–4



**Study explanation:**

For each candidate, compute both coordinates of $Cp$ by row-column multiplication. It is an eigenvector if the result is a scalar multiple of p; that scalar is its eigenvalue. Both candidates have squared norm 2, so divide their entries by $\sqrt2$ for unit vectors. Their dot product is zero, giving orthogonal directions. Here the products are $(9,9)^T$ and $(3,-3)^T$, giving eigenvalues 9 and 3.

</details>

**(b) [2 marks]** Which is the first principal component? Calculate its explained variance fraction.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$p_1=(1,1)^T/\sqrt2$ has the larger eigenvalue. Fraction $=9/12=0.750$.

**Marking:** 1 each.

**Study guide reference:** W7 §§2–4



**Study explanation:**

For a unit eigenvector p, projected variance is $p^TCp=\lambda$. PCA chooses the eigenvector with the greater eigenvalue first. Total variance is the sum of the two eigenvalues, so divide the larger one by that total. The fraction is a measure of variance captured, not classification accuracy.

</details>

**(c) [3 marks]** Centre the given observation, compute its score on PC1, then reconstruct it using PC1 only. Give numerical results to three decimal places.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

$x_c=(4, 2)$. Score $x_cp_1=4.243$. Reconstruction $\hat x=\mu+(x_cp_1)p_1^T=(4, 4)$.

**Marking:** 1 each.

**Study guide reference:** W7 §§2–4



**Study explanation:**

Subtract the supplied feature mean componentwise from x. Compute the scalar score $z=x_cp_1$. Recover the centred approximation $zp_1^T$ by multiplying the score by the unit direction; add the mean to return to original coordinates. Do not add the mean before projecting, and keep the square-root factors exact until the final rounding. The score is $(4+2)/\sqrt2$ and the centred reconstruction has both entries equal to $(4+2)/2=3$. Add 1 to both entries.

</details>

**(d) [2 marks]** Are PCA scores necessarily statistically independent? Explain how ICA differs in its objective.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

No; PCA produces uncorrelated scores, which need not be independent. ICA seeks statistically independent components.

**Marking:** 1 each.

**Study guide reference:** W7 §§2–4



**Study explanation:**

PCA diagonalises covariance, so its scores have zero pairwise covariance. This removes linear association but does not prove statistical independence. ICA instead attempts to recover independent components using information beyond covariance, including non-Gaussianity in the guide's source-separation example.

</details>

#### Q3 — language modelling and transformer architectures (10 marks)

Consider GPT-style, BERT-style and T5-style models. For a three-token target sequence, a causal model assigns the observed tokens conditional probabilities $(0.6, 0.5, 0.25)$.

**(a) [2 marks]** Write the autoregressive factorisation of the three-token probability and compute its value.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$p(w_1)p(w_2|w_1)p(w_3|w_1,w_2)=0.6\times0.5\times0.25=0.0750$.

**Marking:** 1 formula, 1 value.

**Study guide reference:** W11 §§3–5; W10 §6



**Study explanation:**

Use the chain factorisation $p(w_1,w_2,w_3)=p(w_1)p(w_2|w_1)p(w_3|w_1,w_2)$. These are the probabilities assigned to the actual observed tokens given their preceding context. Multiply, not add them; taking negative logs would instead convert their product into a sum of token losses.

</details>

**(b) [3 marks]** For each of GPT, BERT and T5, state the architecture and one characteristic pretraining objective.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

GPT: decoder-only, causal next-token prediction. BERT: encoder-only, masked token prediction using bidirectional context. T5: encoder-decoder, text-to-text denoising/corruption objective.

**Marking:** 1 per correct architecture/objective pair.

**Study guide reference:** W11 §§3–5; W10 §6



**Study explanation:**

Architecture describes the flow of representations and training objective describes the prediction target. GPT uses causal decoder self-attention and next-token targets. BERT uses a bidirectional encoder and predicts withheld token identities. T5 encodes an input and autoregressively decodes a text target, with text-to-text denoising/corruption pretraining in the lecture. Do not equate masked-token prediction with ordinary next-token generation.

</details>

**(c) [3 marks]** Which architecture is a natural choice for generating a text answer conditioned on a supplied question, and which for classifying the sentiment of an input sentence? Explain both choices.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

T5 is a natural choice for conditional sequence-to-sequence generation because its encoder represents the source and its decoder generates a target. BERT is a natural choice for input classification using a contextual representation and classifier head. Other well-justified choices consistent with the guide can receive credit.

**Marking:** 1 each choice, 1 for appropriate reasoning for both.

**Study guide reference:** W11 §§3–5; W10 §6



**Study explanation:**

A source-to-target text transformation benefits from an encoder representation of the supplied input and a decoder that can generate a sequence while cross-attending to it. For input classification, a bidirectional encoder can represent the entire input and supply features to a classifier. These are natural architecture choices, not claims that other architectures cannot be adapted to the same tasks.

</details>

**(d) [2 marks]** Explain why the causal model can train on many positions in parallel but generates the sequence one token at a time.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Training has the full observed sequence with shifted labels and a causal mask. At inference each new token must be generated before it becomes context for the next.

**Marking:** 1 each.

**Study guide reference:** W11 §§3–5; W10 §6



**Study explanation:**

Training already has every observed token in the sequence. Shift the targets by one position, then use a causal mask so each position sees only the permitted prefix; compute many position losses in parallel. At inference, the next token is not known until the model selects it, so later contexts must wait for generated earlier tokens.

</details>

---

## Mock 10

### Section A — Short questions (50 marks)

Answer all 25 questions. Each question is worth 2 marks.

#### Q01 — 2 marks

A regression model $f(x)=ax$ is fitted by summed squared loss to inputs $(1, 2, 3)$ and targets $(10, 21, 29)$. Find $a$ (give an exact fraction or round to three decimal places).

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$a=\sum x_i y_i/\sum x_i^2=139/14=9.929$.

**Marking:** 1 for method, 1 for value.

**Study guide reference:** W2 §3



**Study explanation:**

With no intercept, minimise $L(a)=\sum_i(ax_i-y_i)^2$. Its derivative is $2\sum_i x_i(ax_i-y_i)$ by the chain rule. Set it to zero to obtain $a\sum_i x_i^2=\sum_i x_i y_i$. Here the denominator is $1^2+2^2+3^2=14$, and the numerator is $1(10)+2(21)+3(29)=139$. Dividing gives $139/14\approx9.929$. The quadratic coefficient is positive, so this is a minimum. Do not introduce an intercept when the model is explicitly $ax$.

</details>

#### Q02 — 2 marks

For $F(u,v)=11u^2+21uv+v^2$, evaluate the two partial derivatives at $(u,v)=(2,-1)$.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$\partial_u F=22u+21v=23$; $\partial_v F=21u+2v=40$.

**Marking:** 1 each.

**Study guide reference:** W1 §4



**Study explanation:**

When differentiating with respect to u, treat v as constant; the $v^2$ term contributes zero, so $\partial_u F=22u+21v$. When differentiating with respect to v, the $u^2$ term contributes zero, giving $\partial_v F=21u+2v$. Substitute $u=2,v=-1$: the two values are $22(2)+21(-1)=23$ and $21(2)+2(-1)=40$. Collect these in the gradient column in the order u, v.

</details>

#### Q03 — 2 marks

A binary classifier assigns probability $0.88$ to class 1. Compute its cross-entropy loss for true labels 1 and 0, to three decimal places.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

For 1: $-\ln(0.88)=0.128$. For 0: $-\ln(0.12)=2.120$.

**Marking:** 1 each.

**Study guide reference:** W3 §2



**Study explanation:**

The binary loss is $-y\ln p-(1-y)\ln(1-p)$. When y=1 the second term is zero, so the true-class probability is 0.88 and the loss is $-\ln(0.88)=0.127833$. When y=0 the first term vanishes; the true-class probability is $1-0.88=0.12$ and the loss is $-\ln(0.12)=2.120264$. The incorrect high-confidence prediction is penalised more strongly. Use natural logarithms.

</details>

#### Q04 — 2 marks

A three-class classifier has logits $(0, 2, 0)$. Find the softmax probabilities to three decimal places.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Exponentiate and normalise by $\sum_j e^{a_j}=9.389$, giving $(0.107,0.787,0.107)$.

**Marking:** 1 for method, 1 for probabilities.

**Study guide reference:** W3 §4



**Study explanation:**

Softmax converts logits into positive probabilities by exponentiating and dividing by the common sum: $p_i=e^{a_i}/\sum_j e^{a_j}$. The three exponentials are approximately 1.000000, 7.389056, 1.000000. Their sum is 9.389056. Divide each exponential separately by this sum, yielding 0.106507, 0.786986, 0.106507 before final rounding. Their unrounded sum is 1. Equal logits produce equal probabilities; the largest logit has the largest probability.

</details>

#### Q05 — 2 marks

Why is $x^Tx$ a matrix but $xx^T$ a scalar when $x$ is a nonempty row vector?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

The first multiplies a column by a row (outer product); the second is a row-column dot product.

**Marking:** 1 each.

**Study guide reference:** W1 §2



**Study explanation:**

If x is $1\times d$, then $x^T$ is $d\times1$. The product $x^Tx$ has shape $d\times d$ and entries $x_ix_j$ (outer product). Conversely $xx^T$ has shape $1\times1$ and equals $\sum_i x_i^2$, a scalar inner product.

</details>

#### Q06 — 2 marks

What happens to an affine binary classifier if all feature weights are zero? What determines the resulting class?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

The score is the constant intercept $b$. Predict class 1 if $b>0$, otherwise class 0.

**Marking:** 1 each.

**Study guide reference:** W3 §1



**Study explanation:**

With all weights zero, $s=b+xw=b$ for every input. The model ignores all feature values, so its output class is constant. The tutor's rule selects class 1 only if b is strictly positive; b=0 belongs to class 0.

</details>

#### Q07 — 2 marks

Why is a one-dimensional PyTorch tensor not automatically a mathematical column vector? How could you make it one?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

A tensor of shape $(N,)$ has no separate column axis; reshape or unsqueeze to $(N,1)$.

**Marking:** 1 each.

**Study guide reference:** W2 §7



**Study explanation:**

A tensor with shape $(N,)$ has one axis, not a separate row and column dimension. The mathematical column has shape $(N,1)$; use reshape or unsqueeze to add the singleton axis. This matters for matrix products and for avoiding unintended broadcasting in residual calculations.

</details>

#### Q08 — 2 marks

A fully connected network has widths $14\to 4\to 2$. How many trainable parameters, including biases, does each layer have?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

First: $14\times 4+4=60$. Second: $4\times 2+2=10$.

**Marking:** 1 each.

**Study guide reference:** W4 §2; FORMULAS Layer parameters



**Study explanation:**

Each output unit has one weight for every incoming coordinate plus its own bias. Layer 1 has weight matrix $14\times4$, giving $56$ weights, and 4 biases. Layer 2 has weight matrix $4\times2$, giving $8$ weights and 2 biases. In general the affine parameter count is $(d_{in}+1)d_{out}$. The input units themselves do not introduce a separate trainable layer.

</details>

#### Q09 — 2 marks

A hidden layer takes row $x=(10, -1)$, $W=\begin{pmatrix}1 & -1\\2 & 1\end{pmatrix}$ and $b=(-1, 2)$. Compute $a=xW+b$ and $\phi=\mathrm{ReLU}(a)$.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$a=(7, -9)$ and $\phi=(7, 0)$.

**Marking:** 1 each.

**Study guide reference:** W4 §2



**Study explanation:**

Use row-column multiplication: the first preactivation is $10(1)+(-1)(2)-1=7$, and the second is $10(-1)+(-1)(1)+2=-9$. Add each bias only once. Apply ReLU to each coordinate separately: $\max(0,7)=7$ and $\max(0,-9)=0$. Preactivation and activation are distinct arrays of the same shape.

</details>

#### Q10 — 2 marks

Distinguish the width and depth of a neural network.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Width refers to units in a layer; depth refers to the number of successive layers.

**Marking:** 1 each.

**Study guide reference:** W4 §2



**Study explanation:**

Width counts units or coordinates within a layer. Depth counts the successive parameterised layers through which the input is transformed (the guide excludes the input layer from this count). Increasing either changes capacity but they describe different aspects of architecture.

</details>

#### Q11 — 2 marks

What output and loss are appropriate for a real-valued regression prediction, rather than binary classification?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Use a real-valued output (no required sigmoid) and squared prediction error.

**Marking:** 1 each.

**Study guide reference:** W5 §3



**Study explanation:**

Regression targets are real numerical quantities. The final affine output can take arbitrary real values, including negative ones, and squared loss $(f-y)^2$ measures prediction error. A sigmoid would unnecessarily restrict outputs to (0,1) unless the task specifically required that range.

</details>

#### Q12 — 2 marks

A PCA covariance matrix has eigenvalues $(16, 11, 1)$. What fraction of the total variance is explained by the first component and by the first two together? Give fractions or three decimal places.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

First: $16/28=0.571$. First two: $27/28=0.964$.

**Marking:** 1 each.

**Study guide reference:** W7 §4



**Study explanation:**

For a covariance matrix, a principal direction has projected variance equal to its eigenvalue. All eigenvalues together give total variance, here $16+11+1=28$. Divide the largest eigenvalue by this total for PC1; for the first two, add their eigenvalues before dividing. This measures retained variance, not a fraction of the number of features or prediction accuracy.

</details>

#### Q13 — 2 marks

What is an eigenvector? Why is its length arbitrary before normalisation?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

A nonzero vector $v$ satisfying $Av=\lambda v$; any nonzero multiple also satisfies the equation.

**Marking:** 1 each.

**Study guide reference:** W7 §2



**Study explanation:**

An eigenvector p is a nonzero vector such that $Cp=\lambda p$. For nonzero c, $C(cp)=cCp=\lambda(cp)$, so the same eigenvalue applies to every nonzero multiple. For PCA choose unit length so scores and explained variance use a consistent scale.

</details>

#### Q14 — 2 marks

A VAE uses $\mu=0$ and $\sigma=2.5$. For a sampled $\epsilon=-0.5$, compute $z$ and state which distribution $\epsilon$ is sampled from.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$z=\mu+\sigma\epsilon=-1.25$. $\epsilon\sim\mathcal N(0,1)$.

**Marking:** 1 each.

**Study guide reference:** W8 §4



**Study explanation:**

The encoder gives mean mu and standard deviation sigma. Reparameterisation separates the randomness into a standard-normal draw epsilon, independent of these encoder outputs. Substitute in $z=\mu+\sigma\epsilon$: $0+2.5(-0.5)=-1.25$. Epsilon has mean zero and variance one; multiplying it by sigma scales the noise and adding mu shifts the resulting latent. Sigma is not squared in this sampling formula.

</details>

#### Q15 — 2 marks

Describe the forward and reverse processes in diffusion generation.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

The forward process progressively adds noise; a learned reverse denoising process generates data from noise.

**Marking:** 1 each.

**Study guide reference:** W10 §4



**Study explanation:**

The forward diffusion process progressively corrupts data by adding noise. A learned reverse process removes noise step by step, guided by the model trained on noisy examples. At generation start with noise and apply the learned denoising sequence to obtain a sample; this is not ordinary one-pass reconstruction.

</details>

#### Q16 — 2 marks

How does latent diffusion differ from diffusion directly in pixel space?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

The denoising process operates in a compressed latent representation; the result is decoded back into pixels.

**Marking:** 1 each.

**Study guide reference:** W10 §4



**Study explanation:**

Pixel-space diffusion repeatedly denoises arrays at the original image resolution. Latent diffusion first uses a learned compressed representation, performs the diffusion/denoising steps there and decodes the final latent into pixels. This reduces the size of the arrays handled during denoising.

</details>

#### Q17 — 2 marks

A $60\times 60$ image undergoes a $5\times 5$ convolution with stride 2 and padding 2 on each side, then $2\times 2$ max pooling with stride 2 and no padding. Give the spatial dimensions after each operation.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Convolution: $\lfloor(60+2(2)-5)/2\rfloor+1=30$, so $30\times 30$. Pooling: $15\times 15$.

**Marking:** 1 each.

**Study guide reference:** W9 §2



**Study explanation:**

Use $N_{out}=\lfloor(N+2P-K)/S\rfloor+1$ for each spatial dimension. Padding adds 2 on each side, so the numerator is $60+2(2)-5=59$. Divide by stride 2, floor, and add one, giving 30. The image and kernel are square so both dimensions agree. Pooling now acts on that output, using $\lfloor(30-2)/2\rfloor+1=15$, with no padding. Do not apply the pooling calculation directly to the original image.

</details>

#### Q18 — 2 marks

An ordinary convolution has 12 input channels, 24 output channels and a $3\times 3$ kernel. How many trainable weights and biases are there in total?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Weights: $12\times 24\times 3^2=2592$. Including $24$ biases: $2616$.

**Marking:** 1 for weights, 1 for total.

**Study guide reference:** W9 §2



**Study explanation:**

Each output channel uses a spatial kernel for every input channel, so one filter has $12\cdot3^2=108$ weights. There are 24 such filters, giving $24\cdot108=2592$ weights. Add exactly one bias per output channel, i.e. 24. Spatial reuse means there is not a different parameter for every output pixel. The calculation assumes an ordinary (not depthwise) convolution.

</details>

#### Q19 — 2 marks

What is the idea of shifted windows in Swin?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Attention is local to windows, and shifting windows across layers allows information to cross earlier window boundaries.

**Marking:** 1 each.

**Study guide reference:** W10 §2



**Study explanation:**

Swin performs attention within local windows to reduce the number of token pairs compared with global attention. Shifting the window boundaries in later layers means tokens separated by an earlier boundary can share a window later. Information can therefore propagate across windows without every layer doing full-image attention.

</details>

#### Q20 — 2 marks

Why is non-maximum suppression used in an object detector?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Multiple overlapping boxes may describe the same object; suppression removes redundant detections.

**Marking:** 1 each.

**Study guide reference:** W10 §3



**Study explanation:**

A detector may output several highly overlapping boxes for the same object. Non-maximum suppression retains a stronger-scoring candidate and suppresses sufficiently overlapping redundant candidates. Its purpose is to reduce multiple detections of one object, not to train the feature extractor.

</details>

#### Q21 — 2 marks

An autoregressive language model assigns the three successive observed tokens conditional probabilities $(0.5, 0.38, 0.8)$. Calculate the joint probability and its negative natural logarithm (give the latter to three decimal places).

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Joint probability $=0.5\times 0.38\times 0.8=0.1520$. Negative log $=1.884$.

**Marking:** 1 each.

**Study guide reference:** W11 §5; FORMULAS Autoregressive factorisation



**Study explanation:**

Autoregressive modelling factorises the probability into conditional probabilities: $p(w_1,w_2,w_3)=p(w_1)p(w_2|w_1)p(w_3|w_1,w_2)$. Multiply the given numbers, $0.5\times0.38\times0.8=0.152000$. Negative natural logarithm gives $-\ln(0.152000)=1.883875$. Equivalently, add the three individual negative log probabilities. These are observed-token probabilities at successive positions, not three alternative classes to sum.

</details>

#### Q22 — 2 marks

What does the original BERT next-sentence prediction objective ask the model to predict? How is this different from MLM?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

It predicts whether one sentence follows another; MLM predicts masked token identities from surrounding context.

**Marking:** 1 each.

**Study guide reference:** W11 §5



**Study explanation:**

Original BERT's NSP is a sentence-pair classification objective: decide whether the second sentence follows the first. MLM instead hides selected token identities and asks the model to recover them from surrounding context. They supervise different kinds of predictions; not all later BERT-like models retain NSP.

</details>

#### Q23 — 2 marks

Why can character tokenisation produce much longer sequences than subword tokenisation? What does it gain?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Each character is a token instead of combining multiple characters; the vocabulary can be much smaller.

**Marking:** 1 each.

**Study guide reference:** W11 §1



**Study explanation:**

Character tokenisation assigns one token to each character, whereas subword tokens can encode several characters at once. Thus character sequences may have more positions for the same text, but require fewer distinct vocabulary items. Longer sequences also increase the work of sequence models.

</details>

#### Q24 — 2 marks

How are separate attention head outputs combined in multi-head attention?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Concatenate the head outputs, then apply a learned output projection.

**Marking:** 1 each.

**Study guide reference:** W11 §4



**Study explanation:**

Each head calculates attention using its own query, key and value projections, producing a row of output features for each token. Concatenate these outputs along the feature dimension and multiply by a learned output projection, allowing the next layer to combine information from different heads.

</details>

#### Q25 — 2 marks

A transformer is evaluated on text not used for training. Why keep that validation text separate?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

It measures performance beyond the training data; using it for training would undermine that independent check.

**Marking:** 1 each.

**Study guide reference:** W10 §6



**Study explanation:**

Validation text should not contribute to parameter updates. Its loss estimates performance beyond the training corpus, allowing comparison of models or checkpoints. If the model trains on that text, its loss no longer serves as an independent estimate of generalisation.

</details>

### Section B — Long questions (20 marks)

Answer two of the following three questions. All three model solutions are included.

#### Q1 — convolutional networks (10 marks)

A CNN receives an image with 4 channels and spatial size $48\times 48$. The first ordinary convolution has 8 output channels, a $3\times3$ kernel, stride 1, padding 1 and biases. It is followed by ReLU, $2\times2$ max pooling (stride 2, no padding), then a three-output affine classifier.

**(a) [2 marks]** Give the channel count and spatial size after convolution and after pooling.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Convolution: $(8,48,48)$; pooling: $(8,24,24)$ (channels, height, width).

**Marking:** 1 each.

**Study guide reference:** W9 §§1–3; W10 §2



**Study explanation:**

For each spatial axis use $N_{out}=\lfloor(N+2P-K)/S\rfloor+1$. Substitute the supplied image width, kernel, stride and padding; the output channel count is set by the number of filters. ReLU changes values, not shape. Apply the pooling size formula to the resulting spatial dimensions with kernel and stride 2 and no padding. Pooling acts within channels, so it preserves their number.

</details>

**(b) [3 marks]** Calculate the number of trainable parameters of the convolution, including biases. Explain why this number does not depend on image width or height.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

Weights $=8\times4\times9=288$; biases $=8$; total $=296$. Local kernels are shared across spatial locations.

**Marking:** 1 weights, 1 total, 1 explanation.

**Study guide reference:** W9 §§1–3; W10 §2



**Study explanation:**

An ordinary output filter has $C_{in}K^2$ weights, because it combines every input channel over a K by K spatial patch. Multiply by the number of output channels and add one bias per output filter. The same weights are reused at every spatial location, so changing image width or height does not create extra learned convolution weights.

</details>

**(c) [3 marks]** Calculate the classifier parameter count if its input is flattened, and if global average pooling is used instead. Include biases in both counts.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

Flatten: input width $24^2\times8=4608$, parameters $=13827$. GAP: 8 inputs, parameters $=27$.

**Marking:** 1 flattened width, 1 flattened total, 1 GAP total.

**Study guide reference:** W9 §§1–3; W10 §2



**Study explanation:**

Flattening combines all C channels and H by W spatial entries into a feature row of length CHW. For three outputs the affine classifier needs $3CHW+3$ parameters. Global average pooling produces one mean per channel, so its input width is C and the classifier needs $3C+3$. The three biases remain in either design.

</details>

**(d) [2 marks]** Explain why an ordinary CNN can exploit spatially local image structure and why scrambling pixels can remove this advantage.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Nearby image pixels contain meaningful local patterns that small shared kernels can detect. Scrambling destroys this local arrangement, so the architecture no longer matches the structure as well.

**Marking:** 1 each.

**Study guide reference:** W9 §§1–3; W10 §2



**Study explanation:**

Natural images have meaningful patterns among neighbouring pixels. A shared local kernel can detect a pattern wherever it occurs rather than learning a different set of weights at each position. A fixed random permutation of pixels destroys much of this spatial arrangement, so the local CNN assumption no longer matches the input as well. The guide's experiments illustrate that architectural fit matters.

</details>

#### Q2 — sparse autoencoders (10 marks)

A sparse autoencoder has four nonnegative hidden activations $h=(3, 0, 2, 0)^T$ and decoder matrix $W_d=\begin{pmatrix}1 & 0 & 0 & 1\\0 & 1 & 1 & -1\end{pmatrix}$. Bias is zero and the input is $x=(4, 1)^T$. The objective is $\|x-W_dh\|_2^2+\lambda\|h\|_1$ with $\lambda=1$.

**(a) [3 marks]** Calculate the reconstruction and its summed squared error.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

$\hat x=W_dh=(3, 2)^T$; residual $\hat x-x=(-1, 1)^T$; error $=2$.

**Marking:** 1 reconstruction method, 1 reconstruction, 1 error.

**Study guide reference:** W9 §7; FORMULAS SAE L1 and TopK



**Study explanation:**

The decoder multiplication $W_dh$ is a weighted sum of its columns, with coefficients given by the hidden activations. Zero activations contribute nothing. Form the two-coordinate reconstruction, then subtract x and square and sum the coordinate errors. The reconstruction term ignores residual sign but penalises its magnitude.

</details>

**(b) [3 marks]** Calculate the L1 norm of the hidden code, the total objective and the number of nonzero activations.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

$\|h\|_1=5$. Total $=2+1(5)=7$. Nonzero count = 2.

**Marking:** 1 each.

**Study guide reference:** W9 §7; FORMULAS SAE L1 and TopK



**Study explanation:**

For a nonnegative code the L1 norm equals the sum of its entries, without cancellation. Multiply it by lambda and add the squared reconstruction error from (a). L0 is a different quantity: count nonzero entries, not their magnitudes. The objective balances reconstruction against activation magnitude; L0 describes how many dictionary features are used.

</details>

**(c) [2 marks]** Why use a wide hidden layer and a sparsity penalty together?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Width gives a large dictionary of candidate feature directions; sparsity encourages each observation to use only a small subset.

**Marking:** 1 each.

**Study guide reference:** W9 §7; FORMULAS SAE L1 and TopK



**Study explanation:**

Overcompleteness supplies many candidate decoder directions even when the input dimension is small. A sparsity penalty discourages using all of them for every example, favouring a small set of active directions. Width and sparsity therefore play complementary roles, unlike an unconstrained wide autoencoder that might copy its inputs.

</details>

**(d) [2 marks]** Describe one way to investigate whether an individual feature is interpretable, and why reconstruction quality must also be monitored.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Inspect the inputs with the strongest activation for common properties. Sparse but inaccurate codes may fail to capture the input, so monitor reconstruction as well.

**Marking:** 1 each.

**Study guide reference:** W9 §7; FORMULAS SAE L1 and TopK



**Study explanation:**

Inspect inputs producing a large activation for a given unit and look for a shared characteristic. Alternatively intervene on its decoder direction and inspect resulting model behaviour. A sparse but badly reconstructing code may discard substantial information, so interpretability/sparsity should be assessed alongside reconstruction quality rather than by active counts alone.

</details>

#### Q3 — vision architectures (10 marks)

A vision system uses an ordinary $3\times 3$ convolution with 8 input channels and 16 output channels. Compare it to a depthwise spatial convolution (one filter per input channel) followed by a pointwise convolution with 16 outputs. Ignore biases.

**(a) [3 marks]** Calculate the weight counts for the ordinary and depthwise-separable alternatives.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

Ordinary: $3^2\times 8\times 16=1152$. Depthwise: $3^2\times 8=72$; pointwise: $8\times 16=128$; total $200$.

**Marking:** 1 ordinary, 1 depthwise and pointwise counts, 1 total.

**Study guide reference:** W10 §§2–4



**Study explanation:**

For ordinary convolution, every output channel has a spatial kernel for every input channel, giving $K^2C_{in}C_{out}$ weights. For depthwise-separable convolution, depthwise filtering uses $K^2C_{in}$ weights and pointwise channel mixing uses $C_{in}C_{out}$. Add these latter terms. The question asks for weights, not biases; keep the two conventions distinct.

</details>

**(b) [2 marks]** Explain the purpose of a residual connection $y=x+F(x)$ and the shape requirement.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

It allows learning a residual transformation while preserving an identity path. The shapes must match for addition (or a projection must make them compatible).

**Marking:** 1 each.

**Study guide reference:** W10 §§2–4



**Study explanation:**

A residual block adds an identity path to a learned transformation: $y=x+F(x)$. It can retain the input while learning an adjustment, and the backward chain includes a direct gradient contribution from the identity path. Addition is coordinatewise, so the shapes must match or be made compatible by a projection.

</details>

**(c) [3 marks]** The system must find multiple objects and return a separate pixel mask for each. Name the task, identify a suitable architecture from the lectures and explain its additional prediction.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

Instance segmentation. Mask R-CNN is suitable; in addition to boxes and classes it predicts a mask for each instance.

**Marking:** 1 task, 1 architecture, 1 explanation.

**Study guide reference:** W10 §§2–4



**Study explanation:**

Multiple objects with individual pixel masks require instance segmentation, not image classification or semantic segmentation alone. Mask R-CNN extends a two-stage detector with a mask prediction branch for each detected instance. It therefore returns more than a class and a bounding rectangle: it estimates the object's pixel-level extent.

</details>

**(d) [2 marks]** Contrast GAN generation with a denoising autoencoder training objective.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

A GAN learns a generator from random latents through competition with a discriminator. A denoising AE reconstructs clean inputs from corrupted versions.

**Marking:** 1 each.

**Study guide reference:** W10 §§2–4



**Study explanation:**

GAN training is adversarial: random latents enter a generator and the discriminator distinguishes real and generated examples, supplying a learning signal. A denoising AE instead takes a corrupted observed input and predicts its clean counterpart using a reconstruction objective. The two objectives differ in both the source of input and the criterion for training.

</details>

---

## Mock 11

### Section A — Short questions (50 marks)

Answer all 25 questions. Each question is worth 2 marks.

#### Q01 — 2 marks

Evaluate $\sum_{j=1}^4 j\delta_{j3}$, then explain how the Kronecker delta makes the sum simpler.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Only the $j=3$ term survives, giving 3. All the other delta values are zero.

**Marking:** 1 for value; 1 for explanation.

**Study guide reference:** W1 §3



**Study explanation:**

The Kronecker delta is 1 only when its indices coincide. Expand the sum: $1(0)+2(0)+3(1)+4(0)=3$. Thus the delta acts as a selector, retaining the coefficient whose index matches the fixed index 3.

</details>

#### Q02 — 2 marks

For $g(t)=\log(1+t^2)$, find $g'(t)$ and evaluate it at $t=1$.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Chain rule: $g'(t)=2t/(1+t^2)$; $g'(1)=1$.

**Marking:** 1 each.

**Study guide reference:** W1 §4



**Study explanation:**

Let $u=1+t^2$. Differentiate the outer logarithm, obtaining $1/u$, and multiply by the inner derivative $2t$. This gives $g'(t)=2t/(1+t^2)$. At t=1 the numerator and denominator are both 2, giving 1.

</details>

#### Q03 — 2 marks

Solve $Au=c$ for $A=\begin{pmatrix}2&1\\1&1\end{pmatrix}$ and $c=(5,3)^T$.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$\det A=1$; $A^{-1}=\begin{pmatrix}1&-1\\-1&2\end{pmatrix}$. Hence $u=(2,1)^T$.

**Marking:** 1 for valid method; 1 for solution.

**Study guide reference:** W1 §2



**Study explanation:**

The determinant is $2(1)-1(1)=1$, so the inverse exists. Swap the diagonal entries and negate the off-diagonal entries, then divide by the determinant. Multiply the inverse by c: first coordinate $5-3=2$, second $-5+2(3)=1$. Substitution gives $2(2)+1=5$ and $2+1=3$.

</details>

#### Q04 — 2 marks

A tensor $A$ has shape $(3,4,5)$. Give the shapes of $A.\mathrm{mean}(1)$ and $A.\mathrm{sum}(2)$.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Reducing axis 1 gives $(3,5)$; reducing axis 2 gives $(3,4)$.

**Marking:** 1 each.

**Study guide reference:** W2 §7



**Study explanation:**

PyTorch axes start at 0. Mean over axis 1 averages the four entries at each fixed pair of other indices; that axis disappears unless keepdim is specified. Sum over axis 2 combines the five entries at each fixed pair. The order of the remaining axes is unchanged, giving $(3,5)$ and $(3,4)$ respectively.

</details>

#### Q05 — 2 marks

An affine least-squares fit has slope 3. The means of the inputs and targets are 2 and 7. Find the intercept and prediction at input 4.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$b=7-3(2)=1$; $f(4)=1+3(4)=13$.

**Marking:** 1 each.

**Study guide reference:** W2 §3



**Study explanation:**

The normal equation for the intercept gives $\sum_i(b+ax_i-y_i)=0$. Divide by N and rearrange to $b=\bar y-a\bar x$. Substitute $7-3\cdot2=1$. The resulting fitted line passes through $(2,7)$; evaluating it at 4 gives $1+12=13$.

</details>

#### Q06 — 2 marks

For $r=X\theta-y$, what is $X^Tr$ at a least-squares optimum? Explain its geometric meaning.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$X^Tr=0$; the residual is orthogonal to each column of the design matrix.

**Marking:** 1 each.

**Study guide reference:** W2 §4



**Study explanation:**

The summed objective is $L=r^Tr$. Differentiation gives $\nabla_\theta L=2X^Tr$, which vanishes at the optimum. The kth coordinate of $X^Tr$ is the dot product of column k of X with r; zero means orthogonality. The remaining error is perpendicular to the space of fitted predictions.

</details>

#### Q07 — 2 marks

An affine classifier has score $s=1+2x_1-x_2$. Give the decision boundary and the label for $(x_1,x_2)=(1,3)$. Use the course tie rule.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Boundary $x_2=1+2x_1$; the score at $(1,3)$ is zero, hence label 0.

**Marking:** 1 each.

**Study guide reference:** W3 §1



**Study explanation:**

The boundary is where $s=0$, so $1+2x_1-x_2=0$ gives $x_2=1+2x_1$. At $(1,3)$ the score is $1+2-3=0$. Under the strict positive rule, the tie is class 0, not class 1; the corresponding sigmoid probability is 0.5.

</details>

#### Q08 — 2 marks

A classifier has total summed logistic loss 1.2 over ten observations. Using the lecture bound, what is the maximum possible integer mistake count?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$E\leq1.2/\ln2\approx1.73$; hence at most one mistake.

**Marking:** 1 for bound; 1 for integer result.

**Study guide reference:** W3 §2



**Study explanation:**

Every misclassification costs at least $\ln2$ in summed logistic loss because the true-class probability is at most one half. Correct examples also have nonnegative loss, so $E\ln2\le1.2$. As $1.2/0.693147\approx1.731$ and E is an integer, E cannot be 2. The upper bound is one, not a claim that exactly one mistake occurred.

</details>

#### Q09 — 2 marks

For one multiclass observation, predicted probabilities are $(0.1,0.6,0.3)$ and class 3 is correct. Give the loss and gradient with respect to logits.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$L=-\ln0.3\approx1.204$; gradient $p-y=(0.1,0.6,-0.7)$.

**Marking:** 1 each.

**Study guide reference:** W3 §4; W5 §3



**Study explanation:**

For the correct class 3, the one-hot target is $(0,0,1)$. Cross-entropy is $-\sum_j y_j\ln p_j=-\ln(0.3)=1.20397$. The combined softmax/loss derivative with respect to each logit is $p_j-y_j$, giving $0.1-0$, $0.6-0$, and $0.3-1$. The negative third component favours increasing the correct logit under descent.

</details>

#### Q10 — 2 marks

Evaluate $T(x)=\mathrm{ReLU}(x)-2\mathrm{ReLU}(x-1)+\mathrm{ReLU}(x-2)$ at $x=0.5$ and $x=1.5$.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$T(0.5)=0.5$; $T(1.5)=1.5-2(0.5)=0.5$.

**Marking:** 1 each.

**Study guide reference:** W4 §4



**Study explanation:**

At 0.5, the three ReLU arguments are $0.5,-0.5,-1.5$, giving $(0.5,0,0)$. At 1.5 they are $1.5,0.5,-0.5$, giving $(1.5,0.5,0)$. Substituting into the weighted sum gives 0.5 in both cases. They lie on the two slopes of the triangular tent function.

</details>

#### Q11 — 2 marks

A regression network has a hidden ReLU output of 3 and an affine final layer with weight $-2$ and bias 1. Calculate the prediction and explain why it can be negative.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$f=3(-2)+1=-5$; the final affine layer has no ReLU restriction.

**Marking:** 1 each.

**Study guide reference:** W4 §3



**Study explanation:**

The hidden activation is already 3. The final affine output multiplies it by its weight and adds the bias: $-2\cdot3+1=-5$. ReLU constrains the hidden activation, not the final affine output; regression needs the freedom to predict negative numbers.

</details>

#### Q12 — 2 marks

A binary network has logit 0 and target 1. Compute the derivative of its logistic loss with respect to that logit. In which direction should gradient descent move the logit if it were directly adjustable?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$\sigma(0)-1=-0.5$; the logit increases when taking a positive-rate descent step.

**Marking:** 1 each.

**Study guide reference:** W5 §3



**Study explanation:**

The binary logistic derivative with respect to the raw score is $p-y$. The sigmoid at zero equals $1/(1+1)=0.5$, so $p-y=0.5-1=-0.5$. Subtracting a negative derivative in a positive-learning-rate step increases s, thereby increasing the probability of the correct positive class.

</details>

#### Q13 — 2 marks

A parameter has a gradient of 3 after one backward call. A second backward call contributes 5 without clearing the gradient. What is now stored, and what should be done before a fresh iteration?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

The gradient buffer holds 8; clear it (e.g. set `p.grad=None`) before the next independent backward pass.

**Marking:** 1 each.

**Study guide reference:** W5 §5



**Study explanation:**

Gradient buffers accumulate the derivatives from backward calls rather than replacing them. Thus the stored 3 is added to the new contribution 5. Before the next independent training iteration, clear gradients so the update reflects only its new forward pass; a backward call does not update parameters itself.

</details>

#### Q14 — 2 marks

For $C=\begin{pmatrix}3&0\\0&1\end{pmatrix}$, give the first principal direction and its eigenvalue.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

The first direction is $(1,0)^T$ (or its negative); eigenvalue 3.

**Marking:** 1 each.

**Study guide reference:** W7 §2



**Study explanation:**

Multiply C by the standard coordinate vectors: $(1,0)^T$ maps to $(3,0)^T$ and $(0,1)^T$ maps to $(0,1)^T$. Their eigenvalues are 3 and 1. PCA orders by decreasing variance, so the first direction is the first coordinate, with either sign equivalent.

</details>

#### Q15 — 2 marks

A centred observation is $(3,4)$ and a retained PCA direction is $p=(0,1)^T$. Find its score and its one-component centred reconstruction.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Score 4; reconstruction $(0,4)$.

**Marking:** 1 each.

**Study guide reference:** W7 §4



**Study explanation:**

Since the observation is already centred, compute the dot product directly: $(3,4)(0,1)^T=4$. Reconstruct by multiplying the score by the direction's transpose: $4(0,1)=(0,4)$. The first coordinate is discarded. No mean is added because the question explicitly asks for centred reconstruction.

</details>

#### Q16 — 2 marks

An autoencoder reconstructs target pixels $(1,0)$ as $(0.8,0.1)$. Find the summed pixel BCE to three decimal places.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$-\ln0.8-\ln0.9\approx0.329$.

**Marking:** 1 for expression; 1 for value.

**Study guide reference:** W8 §2



**Study explanation:**

Pixel BCE is summed over the two pixels. The target 1 contributes $-\ln(0.8)$ and target 0 contributes $-\ln(1-0.1)=-\ln(0.9)$. These are about 0.22314 and 0.10536, giving 0.32850 (0.329 to three decimals). Use the probability of the observed pixel outcome, not simply the predicted positive probability for both.

</details>

#### Q17 — 2 marks

A VAE's KL divergence is zero for an input. What does this say about its approximate posterior, and what does it not establish about its reconstruction?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

The approximate posterior matches the prior. This alone says nothing about reconstruction accuracy.

**Marking:** 1 each.

**Study guide reference:** W8 §5



**Study explanation:**

KL measures the discrepancy between the encoder distribution for this input and the prior. Zero means those distributions coincide (for the standard normal Gaussian case, mean 0 and standard deviation 1). It does not measure decoder output error: the posterior could match the prior perfectly while the reconstruction is poor. Both objective terms are needed.

</details>

#### Q18 — 2 marks

An unpadded 3 by 3 convolution uses a kernel of all ones. Its current 3 by 3 image patch has all entries 2. What is the response with zero bias? What changes if the bias is $-3$?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

The weighted sum is 18; with bias $-3$ it is 15.

**Marking:** 1 each.

**Study guide reference:** W9 §2



**Study explanation:**

The course convolution is the sum of products of patch entries and kernel entries. There are nine products, each $2\cdot1=2$, so the weighted sum is 18. Bias is added once to this response, not once per pixel; adding -3 gives 15.

</details>

#### Q19 — 2 marks

An SAE has nonnegative activations $(0,4,1,0,2)$. Give the output after a TopK rule with $k=2$, and the resulting L0 count.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$(0,4,0,0,2)$; L0 count 2.

**Marking:** 1 each.

**Study guide reference:** W9 §7



**Study explanation:**

Rank the nonnegative activations: 4, 2, 1, 0, 0. Keep the largest two in their original coordinates, setting the third coordinate to zero. This yields $(0,4,0,0,2)$; exactly two entries are nonzero, so L0 is 2. TopK does not reorder the feature vector.

</details>

#### Q20 — 2 marks

What is unrolled during training of an RNN, and why do its gradient calculations involve repeated products?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

The recurrent computation is expanded over time; successive hidden-state dependencies contribute repeated chain-rule Jacobian products.

**Marking:** 1 each.

**Study guide reference:** W9 §5



**Study explanation:**

Unrolling represents the recurrent transition once at each sequence position while sharing its parameters. A loss at a later step depends on earlier states through the intervening transitions. The chain rule multiplies their derivatives; repeatedly multiplying by small or large factors explains vanishing or exploding gradients.

</details>

#### Q21 — 2 marks

A residual block computes $y=x+F(x)$ for $x=(2,1)$ and $F(x)=(-1,3)$. Give $y$ and explain one reason for using the skip path.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$y=(1,4)$; the identity path facilitates information or gradient flow in deep networks.

**Marking:** 1 each.

**Study guide reference:** W10 §2



**Study explanation:**

Add the two vectors componentwise: $2-1=1$ and $1+3=4$. The skip path carries x directly while F learns a residual adjustment. In backpropagation the identity path contributes a direct derivative, helping information and gradients move through deeper networks. The shapes here match for addition.

</details>

#### Q22 — 2 marks

A system must assign a class label to every pixel rather than one label to the whole image. Name the task and explain the required output.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Semantic segmentation; a spatial map of pixel-level class predictions rather than a single image label.

**Marking:** 1 each.

**Study guide reference:** W10 §3



**Study explanation:**

The task is semantic segmentation: predict a semantic class at every spatial location. A classifier that outputs a single vector for the entire image would not meet this requirement. A segmentation output retains or recovers spatial resolution so each pixel receives class scores or a label.

</details>

#### Q23 — 2 marks

Why can a causal decoder cache keys and values for earlier positions after appending a new token? State one cost of caching.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Earlier positions cannot attend to the new token, so their representations do not change; cached keys and values require memory.

**Marking:** 1 each.

**Study guide reference:** W10 §6



**Study explanation:**

A causal token representation cannot use any later token, so appending one does not change previously computed keys and values. Store them and compute the new query and relevant new projections rather than recomputing the whole history. The cache consumes memory, increasing with the number of stored positions.

</details>

#### Q24 — 2 marks

In BPE training, pair $(a,b)$ occurs 12 times and pair $(b,c)$ occurs 5 times; all other pairs occur less often. Which pair is merged next, and what is stored for use at inference?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Merge $(a,b)$; record the merge rule/order used later by the tokenizer.

**Marking:** 1 each.

**Study guide reference:** W11 §1



**Study explanation:**

BPE selects the highest-frequency adjacent pair, here (a,b) with 12 occurrences compared with 5 for (b,c). Merge it into one new token and record the merge rule/order in the tokenizer. Later text uses the learned merge rules; it does not relearn pair frequencies from each input sentence.

</details>

#### Q25 — 2 marks

For a skip-gram centre word at an interior corpus position and window radius 2, how many context targets are used? Why is the centre itself excluded?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Four targets, at offsets $-2,-1,1,2$; the task predicts neighbouring context rather than the centre token itself.

**Marking:** 1 each.

**Study guide reference:** W11 §3



**Study explanation:**

A radius of 2 gives the positions two steps before, one before, one after and two after the centre: four targets, since this is an interior position. Skip-gram learns to predict neighbouring context from the centre, not trivially predict the centre from itself.

</details>

### Section B — Long questions (20 marks)

Answer two of the following three questions. All three model solutions are included.

#### Q1 — Least-squares geometry (10 marks)

For the observations $(x,y)=(0,1),(1,4),(2,4)$ use an affine predictor $f(x)=b+ax$ and summed squared error.

**(a) [3 marks]** Write $X$, $y$, $X^TX$ and $X^Ty$ using parameter order $(b,a)^T$.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

$X=\begin{pmatrix}1&0\\1&1\\1&2\end{pmatrix}$, $y=(1,4,4)^T$ [1]; $X^TX=\begin{pmatrix}3&3\\3&5\end{pmatrix}$ [1]; $X^Ty=(9,12)^T$ [1].

**Marking:** Individual marks are indicated in square brackets above.

**Study guide reference:** W2 §4



**Study explanation:**

Rows are $(1,x_i)$, so the column of ones multiplies b and the input column multiplies a. The Gram matrix entries are sums of pairwise column products: 3, $0+1+2=3$, 3, and $0^2+1^2+2^2=5$. The right side is the target sum 9 and weighted target sum $0(1)+1(4)+2(4)=12$.

</details>

**(b) [3 marks]** Solve the normal equations and calculate all three residuals.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

Inverse is $\frac16\begin{pmatrix}5&-3\\-3&3\end{pmatrix}$ [1]; $(b,a)=(1.5,1.5)$ [1]; predictions $(1.5,3,4.5)$, residuals $(0.5,-1,0.5)$ [1].

**Marking:** Individual marks are indicated in square brackets above.

**Study guide reference:** W2 §4



**Study explanation:**

The determinant is $3(5)-3(3)=6$. Use the formula sheet inverse and multiply it by $(9,12)^T$: first coordinate $(45-36)/6=1.5$, second $(-27+36)/6=1.5$. Predictions are $1.5+1.5x$, giving 1.5, 3, 4.5. Subtract targets in order to obtain the stated residual column.

</details>

**(c) [2 marks]** Check the two components of $X^Tr$ and give the minimum loss.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$X^Tr=(0.5-1+0.5,-1+2(0.5))^T=(0,0)^T$ [1]; $L=0.25+1+0.25=1.5$ [1].

**Marking:** Individual marks are indicated in square brackets above.

**Study guide reference:** W2 §4



**Study explanation:**

The first entry of $X^Tr$ sums residuals, and the second weights them by x. Both vanish, so the residual is orthogonal to the columns of X as required by the normal equations. Squaring $0.5,-1,0.5$ and summing yields 1.5, without dividing by the three observations.

</details>

**(d) [2 marks]** Explain why adding a perturbation $v$ to the optimum cannot reduce squared loss. When is the increase strictly positive?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Expand $\|r+Xv\|^2=L+2v^TX^Tr+\|Xv\|^2=L+\|Xv\|^2$ [1]. Increase is positive for any nonzero $v$ when $X$ has full column rank, as here [1].

**Marking:** Individual marks are indicated in square brackets above.

**Study guide reference:** W2 §4



**Study explanation:**

At the optimum r is orthogonal to every vector of the form Xv. The new residual after perturbing theta is $r+Xv$. Expand its squared norm into the original loss, the cross term $2v^TX^Tr=0$ and the nonnegative squared norm of Xv. Thus no perturbation lowers loss. Full column rank here ensures Xv is nonzero for nonzero v, proving strict increase and uniqueness.

</details>

#### Q2 — Backpropagation with two observations (10 marks)

A single affine output layer receives two hidden activation rows, $H=\begin{pmatrix}1&2\\3&0\end{pmatrix}$. Its output is $f=Hw+b$ with $w=(1,-1)^T$, $b=1$, target $y=(1,2)^T$. Use summed squared loss and learning rate 0.1. Treat $H$ as fixed when updating this output layer.

**(a) [3 marks]** Compute predictions, residuals and loss.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

Predictions $(0,4)^T$ [1]; residuals $(-1,2)^T$ [1]; loss $1+4=5$ [1].

**Marking:** Individual marks are indicated in square brackets above.

**Study guide reference:** W5 §§2–4



**Study explanation:**

Use each row of H with the same weight column and bias: first $1(1)+2(-1)+1=0$, second $3(1)+0(-1)+1=4$. The residuals are prediction minus target, namely -1 and 2. Summed squared loss is $(-1)^2+2^2=5$.

</details>

**(b) [3 marks]** Compute output derivative $g$, weight gradient and bias gradient.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

$g=2(f-y)=(-2,4)^T$ [1]; $H^Tg=(10,-4)^T$ [1]; $\partial_b L=2$ [1].

**Marking:** Individual marks are indicated in square brackets above.

**Study guide reference:** W5 §§2–4



**Study explanation:**

For each prediction, the derivative of squared loss is twice its own residual: $g=(-2,4)^T$. The weight gradient adds the two per-example input times derivative contributions, so first entry $1(-2)+3(4)=10$, second $2(-2)+0(4)=-4$. Since the same bias adds to both predictions, sum g to obtain 2.

</details>

**(c) [2 marks]** Apply one simultaneous gradient descent update to $w$ and $b$.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$w_{new}=(1,-1)^T-0.1(10,-4)^T=(0,-0.6)^T$ [1]; $b_{new}=0.8$ [1].

**Marking:** Individual marks are indicated in square brackets above.

**Study guide reference:** W5 §§2–4



**Study explanation:**

Use the gradients calculated from the original forward pass. First weight $1-0.1(10)=0$, second weight $-1-0.1(-4)=-0.6$, bias $1-0.1(2)=0.8$. This update is simultaneous; the negative second gradient increases that weight, rather than making it more negative.

</details>

**(d) [2 marks]** Compute the gradient with respect to the two hidden activation rows at the old parameters. Why use the old weights?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$gw^T=\begin{pmatrix}-2&2\\4&-4\end{pmatrix}$ [1]. All chain-rule derivatives must refer to the same old forward pass, not partially updated parameters [1].

**Marking:** Individual marks are indicated in square brackets above.

**Study guide reference:** W5 §§2–4



**Study explanation:**

Each hidden row influences its own prediction through the old weight column. Thus row i of the hidden gradient is $g_iw^T$, giving $(-2,2)$ and $(4,-4)$. Using updated w here would mix derivatives of two different parameter states and would not be the gradient of the original loss.

</details>

#### Q3 — Attention with different projections (10 marks)

A three-token attention row has query $q=(1,1)$, keys $k_1=(1,0)$, $k_2=(1,1)$, $k_3=(0,2)$ and values $v_1=(2,0)$, $v_2=(0,2)$, $v_3=(4,4)$. The query is at position 2. Ignore scaling unless explicitly asked for it.

**(a) [2 marks]** Compute the three raw dot products and write the masked score row for causal attention.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Raw scores $(1,2,2)$ [1]; masked scores $(1,2,-\infty)$ [1].

**Marking:** Individual marks are indicated in square brackets above.

**Study guide reference:** W9 §6; W10 §6



**Study explanation:**

Dot the query $(1,1)$ with each key: $1(1)+1(0)=1$, $1(1)+1(1)=2$, $1(0)+1(2)=2$. Although key 3 has a high score, position 2 cannot see position 3 under causal attention. Replace its score with negative infinity before softmax.

</details>

**(b) [3 marks]** Find the two allowed softmax weights and resulting attention output to three decimal places.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

Denominator $e+e^2$ [1]; weights $(0.269,0.731,0)$ [1]; output $(0.538,1.462)$ [1].

**Marking:** Individual marks are indicated in square brackets above.

**Study guide reference:** W9 §6; W10 §6



**Study explanation:**

The denominator is $e+e^2$, because the forbidden exponential is zero. Dividing numerator and denominator by e gives weights $1/(1+e)$ and $e/(1+e)$, approximately 0.26894 and 0.73106. The output is $0.26894(2,0)+0.73106(0,2)$, giving the stated coordinates after rounding.

</details>

**(c) [3 marks]** Remove the causal mask and compute the unscaled attention output at the same query to three decimal places. Explain the effect of the new value.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

Weights $(1/(1+2e),e/(1+2e),e/(1+2e))\approx(0.155,0.422,0.422)$ [1]; output $(2.000,2.534)$ [1]; the output now mixes in information from the future token [1].

**Marking:** Individual marks are indicated in square brackets above.

**Study guide reference:** W9 §6; W10 §6



**Study explanation:**

All keys now contribute. The denominator is $e+2e^2$ and the last two weights are equal. Writing the first weight a and each later weight b, the output is $(2a+4b,2b+4b)=(2,6b)$ since $a+2b=1$. The third token's value changes the mixture, illustrating why removing a causal mask leaks future information.

</details>

**(d) [2 marks]** With key dimension 2, what scaled scores would be used before masking? Why divide by the square root of the key dimension?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$(1/\sqrt2,2/\sqrt2,2/\sqrt2)$ [1]; controls score magnitude and avoids excessive softmax saturation [1].

**Marking:** Individual marks are indicated in square brackets above.

**Study guide reference:** W9 §6; W10 §6



**Study explanation:**

The score is divided by $\sqrt d$ with d the number of coordinates per key/query, here 2. Apply it to each raw score before masking and softmax. The dot product sums d coordinate products, so scaling helps keep score magnitudes controlled and softmax from becoming excessively peaked as dimensions increase.

</details>

---

## Mock 12

### Section A — Short questions (50 marks)

Answer all 25 questions. Each question is worth 2 marks.

#### Q01 — 2 marks

Use local linearisation to estimate $F(w+\Delta)-F(w)$ for gradient $(3,-2)^T$ and perturbation $(0.1,0.2)^T$. Is the estimated change positive or negative?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$\nabla F^T\Delta=0.3-0.4=-0.1$; negative.

**Marking:** 1 each.

**Study guide reference:** W1 §4



**Study explanation:**

The local linear approximation is $F(w+\Delta)-F(w)\approx\nabla F(w)^T\Delta$. Compute the dot product $3(0.1)-2(0.2)=0.3-0.4=-0.1$. It is negative, predicting a small decrease. This is a first-order approximation, not a guarantee for arbitrary finite displacements.

</details>

#### Q02 — 2 marks

Python executes `a=[1,2]; b=a; b[0]=7`. What is `a`, and why?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

`[7,2]`; both names reference the same mutable list.

**Marking:** 1 each.

**Study guide reference:** W1 §6



**Study explanation:**

Assignment b=a binds another name to the same mutable list object. Setting b[0] changes that object's first element from 1 to 7. Reading a therefore gives [7,2]. It would be different if a separate list copy had been created.

</details>

#### Q03 — 2 marks

Adding tensors of shapes $(4,1)$ and $(1,3)$ is legal. Give the output shape and explain the broadcast rule.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$(4,3)$; size-one axes expand to match the corresponding other axes.

**Marking:** 1 each.

**Study guide reference:** W2 §7



**Study explanation:**

Align the axes from the right: sizes 1 and 3 are compatible on the last axis, and 4 and 1 on the first. Each singleton axis can be expanded logically to the other size, producing $(4,3)$. The entry at row i and column j is the ith entry of the first array plus the jth entry of the second.

</details>

#### Q04 — 2 marks

Why can timing an asynchronous GPU operation without synchronisation be misleading? Why might a tiny tensor operation not benefit from a GPU?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Timing can measure dispatch rather than completion; kernel launch/transfer overhead may dominate small work.

**Marking:** 1 each.

**Study guide reference:** W2 §8



**Study explanation:**

GPU operations can be queued asynchronously, so a timer around dispatch alone may stop before computation completes. Synchronising ensures completion before taking the end time. Data transfer and kernel-launch overhead can dominate very small operations, which may not exploit the GPU's parallelism sufficiently to offset those costs.

</details>

#### Q05 — 2 marks

There are 8 observations with 3 features each, and an intercept is fitted. State the shapes of $X$ and $X^TX$.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$X$ is $8\times4$; $X^TX$ is $4\times4$.

**Marking:** 1 each.

**Study guide reference:** W2 §4



**Study explanation:**

Each observation is a row. The three features plus a leading 1 for the intercept give four columns, so X is $8\times4$. Its transpose is $4\times8$, and the product $X^TX$ has matching inner dimension 8 and output shape $4\times4$.

</details>

#### Q06 — 2 marks

For $L(a)=4a^2$, express the next iterate in terms of $a$ when $\eta=0.3$. From any nonzero initial value, will its magnitude shrink?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$a_{new}=a-0.3(8a)=-1.4a$; magnitude grows, not shrinks.

**Marking:** 1 each.

**Study guide reference:** W2 §6



**Study explanation:**

Differentiate $4a^2$ to get $8a$. With learning rate 0.3, $a_{new}=a-0.3(8a)=-1.4a$. The sign reverses and the magnitude increases by a factor of 1.4 for any nonzero a. The step overshoots the minimum at zero rather than converging.

</details>

#### Q07 — 2 marks

For a true positive example, rewrite logistic loss directly in terms of its score $s$. Give its limiting behaviour as $s$ becomes very large and positive.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$\ln(1+e^{-s})$; it approaches zero.

**Marking:** 1 each.

**Study guide reference:** W3 §2



**Study explanation:**

For y=1 only the term $-\ln\sigma(s)$ remains. Substitute $\sigma(s)=1/(1+e^{-s})$ to get $\ln(1+e^{-s})$. As s tends to positive infinity, $e^{-s}$ tends to 0 and the logarithm tends to $\ln1=0$. Confidence in the correct class increases.

</details>

#### Q08 — 2 marks

For two observations with feature values 2 and 4, probabilities 0.25 and 0.75, and labels 0 and 1, calculate the summed logistic-loss gradient for the intercept and slope.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Intercept $(0.25-0)+(0.75-1)=0$; slope $2(0.25)+4(-0.25)=-0.5$.

**Marking:** 1 each.

**Study guide reference:** W3 §3



**Study explanation:**

Per-example score derivatives are $(0.25-0,0.75-1)=(0.25,-0.25)$. The intercept affects both scores with derivative 1, so its gradient is $0.25-0.25=0$. The slope derivatives are the feature values, giving $2(0.25)+4(-0.25)=-0.5$. Do not divide by two: the loss is summed.

</details>

#### Q09 — 2 marks

Why is computing $\log(1-\sigma(s))$ directly problematic for very large positive finite $s$ in floating-point arithmetic? Name a stable alternative.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

The sigmoid may round to 1, so the log is of zero; use $\mathrm{logsigmoid}(-s)$ or a stable logits loss.

**Marking:** 1 each.

**Study guide reference:** W4 §6



**Study explanation:**

For a large positive score, numerical sigmoid may round to exactly 1, so the computed $1-\sigma(s)$ is zero even though the mathematical probability is positive. Taking its logarithm yields negative infinity and may lead to NaN in loss expressions. Use the lab's stable $\mathrm{logsigmoid}(-s)$ or BCE evaluated directly from logits.

</details>

#### Q10 — 2 marks

Consider $f(x_1,x_2)=\lvert x_1-x_2\rvert-0.5$. Apply the lecture step rule to $(0,0)$ and $(1,0)$.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

At $(0,0)$ the score is $-0.5$, label 0; at $(1,0)$ the score is $0.5$, label 1.

**Marking:** 1 each.

**Study guide reference:** W4 §4



**Study explanation:**

The score for $(0,0)$ is $|0-0|-0.5=-0.5$, so it is class 0. For $(1,0)$ it is $|1-0|-0.5=0.5$, so it is class 1. The absolute value separates equal from unequal coordinates, and the course step rule assigns class 1 only to strictly positive scores.

</details>

#### Q11 — 2 marks

For layer input $(2,3)$ and preactivation gradient $(1,-2)$, calculate the weight gradient using the row convention.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Outer product $\begin{pmatrix}2\\3\end{pmatrix}(1,-2)=\begin{pmatrix}2&-4\\3&-6\end{pmatrix}$.

**Marking:** 1 for outer product; 1 for entries.

**Study guide reference:** W5 §2



**Study explanation:**

The incoming weight gradient is the outer product of the layer input column and the preactivation derivative row. Multiply $(2,3)^T(1,-2)$: first row $(2,-4)$, second $(3,-6)$. There is one derivative per weight; an inner product would incorrectly produce a single number.

</details>

#### Q12 — 2 marks

Two examples produce bias gradients $(2,-1)$ and $(-3,4)$. Give the gradient for summed loss and for mean loss.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Sum $(-1,3)$; mean $(-0.5,1.5)$.

**Marking:** 1 each.

**Study guide reference:** W5 §4



**Study explanation:**

For summed loss, add corresponding components: $(2-3,-1+4)=(-1,3)$. For mean loss over two examples divide the sum by 2, giving $(-0.5,1.5)$. The normalisation affects gradient magnitude but not the minimiser for a fixed batch.

</details>

#### Q13 — 2 marks

What does `loss.backward()` compute, and why use `torch.no_grad()` around a manual parameter update?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

It computes/accumulates derivatives of the loss; no-grad prevents the optimiser update being recorded as part of the differentiation graph.

**Marking:** 1 each.

**Study guide reference:** W5 §5



**Study explanation:**

Backward follows the chain rule through the recorded forward computation and accumulates parameter gradients. Updating manually is a separate optimisation step. The no-grad context prevents recording this update in the differentiation graph, so it does not become part of the next loss computation's history.

</details>

#### Q14 — 2 marks

A feature covariance matrix is $\begin{pmatrix}9&3\\3&4\end{pmatrix}$. Give the two feature standard deviations and their correlation.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Standard deviations 3 and 2; correlation $3/(3\cdot2)=0.5$.

**Marking:** 1 for both standard deviations; 1 for correlation.

**Study guide reference:** W7 §3



**Study explanation:**

Standard deviations are square roots of the diagonal variances: $\sqrt9=3$ and $\sqrt4=2$. Divide the off-diagonal covariance 3 by their product $3\cdot2=6$, giving correlation 0.5. The diagonal variances alone do not tell us the correlation.

</details>

#### Q15 — 2 marks

A principal component has variance 16 and an observation has score $-8$. After whitening this component, what is its score and what is the variance?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Score $-8/4=-2$; variance 1.

**Marking:** 1 each.

**Study guide reference:** W7 §4



**Study explanation:**

Whitening divides a score by the square root of its variance. Here $\sqrt{16}=4$, so the score becomes $-8/4=-2$. Dividing a variable by 4 divides its variance by 16, hence the whitened variance is $16/16=1$.

</details>

#### Q16 — 2 marks

A VAE encoder returns standard deviation 0.5 for a latent coordinate. For a fixed sampled $\epsilon=3$, what are $\partial z/\partial\mu$ and $\partial z/\partial\sigma$?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

From $z=\mu+\sigma\epsilon$, the derivatives are 1 and 3.

**Marking:** 1 each.

**Study guide reference:** W8 §4



**Study explanation:**

The reparameterised latent coordinate is $z=\mu+\sigma\epsilon$. Treat the sampled epsilon as a fixed independent number during the derivative. Changing mu shifts z one-for-one, so its derivative is 1; changing sigma scales the noise, so its derivative is $\epsilon=3$. The value of sigma itself does not change either partial derivative.

</details>

#### Q17 — 2 marks

For two candidate encoders, expected log reconstruction likelihoods are $-6$ and $-5$ and KL divergences are 1 and 4 respectively. Which has the larger ELBO? Show the two values.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

First $-6-1=-7$; second $-5-4=-9$. The first is larger.

**Marking:** 1 for both values; 1 for comparison.

**Study guide reference:** W8 §6



**Study explanation:**

ELBO is expected reconstruction log-likelihood minus KL. Candidate one gives $-6-1=-7$; candidate two gives $-5-4=-9$. We maximise ELBO, so -7 is better even though the second candidate has better reconstruction likelihood. The larger KL penalty outweighs that improvement.

</details>

#### Q18 — 2 marks

Max pooling with a 2 by 2 window sees entries $\begin{pmatrix}-2&5\\1&3\end{pmatrix}$. Find the output and the output if every entry is increased by 1.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

5 initially, then 6.

**Marking:** 1 each.

**Study guide reference:** W9 §2



**Study explanation:**

The largest value of the given window is 5. Adding 1 to every entry gives $(-1,6;2,4)$, whose largest is 6. Max pooling retains the largest entry, including its magnitude; it is not an average. A uniform additive shift changes the maximum by that same shift.

</details>

#### Q19 — 2 marks

An SAE has mean squared reconstruction distance 3 and mean squared distance of inputs from their mean 12. Compute its fraction of variance unexplained, and interpret zero on this metric.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$3/12=0.25$; zero means perfect reconstruction.

**Marking:** 1 each.

**Study guide reference:** W9 §7



**Study explanation:**

Fraction of variance unexplained is squared reconstruction distance averaged across examples divided by their average squared distance from the input mean. Here $3/12=0.25$, so reconstruction error accounts for one quarter of the baseline variation. Zero means perfect reconstruction on the evaluated examples, not necessarily sparse or interpretable features.

</details>

#### Q20 — 2 marks

Attention weights for one token are $(0.25,0.75)$ and values are $(4,0)$ and $(0,8)$. Calculate the attention output.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$0.25(4,0)+0.75(0,8)=(1,6)$.

**Marking:** 1 for method; 1 for result.

**Study guide reference:** W9 §6



**Study explanation:**

Each attention weight multiplies the whole corresponding value vector. Compute $0.25(4,0)=(1,0)$ and $0.75(0,8)=(0,6)$, then add to get $(1,6)$. The weights sum to one; the output is a weighted mixture, not a concatenation of values.

</details>

#### Q21 — 2 marks

What is the principal difference between a ResNet skip connection and a DenseNet connection?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

ResNet adds features along a residual path; DenseNet concatenates earlier feature maps.

**Marking:** 1 each.

**Study guide reference:** W10 §2



**Study explanation:**

A ResNet skip adds the input and residual output, requiring compatible shapes. DenseNet concatenates previous feature maps along the feature/channel dimension, making those earlier maps available as separate inputs to later layers. Addition combines coordinates, whereas concatenation preserves separate features.

</details>

#### Q22 — 2 marks

How does instance segmentation differ from semantic segmentation when two objects have the same class?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Semantic segmentation labels pixels by class; instance segmentation additionally distinguishes the separate objects.

**Marking:** 1 each.

**Study guide reference:** W10 §3



**Study explanation:**

Semantic segmentation labels both objects' pixels with the same class. Instance segmentation also distinguishes which individual object each pixel belongs to, so two objects of one class receive separate masks. This is why instance segmentation requires more than a per-pixel semantic category.

</details>

#### Q23 — 2 marks

Why must transformations in a normalising flow be invertible? What quantity corrects for the density change under the transformation?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Invertibility allows movement between data and base distribution coordinates; the Jacobian determinant accounts for volume/density change.

**Marking:** 1 each.

**Study guide reference:** W10 §4



**Study explanation:**

A normalising flow maps a simple density through invertible transformations so that each output can be mapped back to its latent input and evaluated under the original density. The change-of-variables formula uses the absolute Jacobian determinant (or its logarithm in log-density calculations) to account for local expansion or contraction of volume.

</details>

#### Q24 — 2 marks

Compute the dot product of one-hot vectors for two distinct vocabulary items. Why is this a limitation for representing meaning?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Dot product 0; even semantically related distinct words are represented as orthogonal.

**Marking:** 1 each.

**Study guide reference:** W11 §2



**Study explanation:**

Distinct one-hot vectors have their single 1 at different coordinates; every componentwise product is zero, so their dot product is 0. The representation treats all distinct pairs equally regardless of context or meaning. Dense learned embeddings can encode similarities that one-hot identity does not express.

</details>

#### Q25 — 2 marks

What input information does BERT's masked-language task use to predict a masked token? Why does this differ from a causal next-token predictor?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

BERT can use surrounding context on both sides; a causal predictor cannot see future tokens.

**Marking:** 1 each.

**Study guide reference:** W11 §5



**Study explanation:**

BERT masks a token and uses surrounding visible tokens, including both left and right context, to predict it. A causal next-token model must not see the target position or later tokens; it can only use preceding context. The visibility constraint corresponds to the prediction task.

</details>

### Section B — Long questions (20 marks)

Answer two of the following three questions. All three model solutions are included.

#### Q1 — Interpreting numerical training code (10 marks)

A training batch uses $X=\begin{pmatrix}1&0\\1&2\end{pmatrix}$, $\theta=(0,0)^T$ and labels $y=(0,1)^T$. A binary model computes $s=X\theta$, $p=\sigma(s)$ and $g=X^T(p-y)$.

**(a) [2 marks]** Find the initial scores, probabilities and class predictions with the lecture tie rule.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$s=(0,0)^T$, $p=(0.5,0.5)^T$ [1]; classes $(0,0)$ [1].

**Marking:** Individual marks are indicated in square brackets above.

**Study guide reference:** W1 §§2–4; W2 §§4,6; W3 §3



**Study explanation:**

Both weights are initially zero, making both dot products zero. Sigmoid at zero is $1/(1+e^0)=0.5$. The lecturer's decision rule is strict: neither score is positive, so both classes are 0. Do not use a greater-than-or-equal threshold.

</details>

**(b) [3 marks]** Calculate the summed logistic loss and $g$.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

Loss $-2\ln0.5=2\ln2\approx1.386$ [1]; $p-y=(0.5,-0.5)^T$ [1]; $g=(0,-1)^T$ [1].

**Marking:** Individual marks are indicated in square brackets above.

**Study guide reference:** W1 §§2–4; W2 §§4,6; W3 §3



**Study explanation:**

Both labels have true-class probability 0.5, so each contributes $-\ln0.5=\ln2$. The score derivative subtracts labels from probabilities, yielding $(0.5,-0.5)^T$. Multiply by the two columns of X: intercept $0.5-0.5=0$, slope $0(0.5)+2(-0.5)=-1$.

</details>

**(c) [3 marks]** Use learning rate 0.5 to update $\theta$. Give the new scores and predictions.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

$\theta=(0,0.5)^T$ [1]; $s=(0,1)^T$ [1]; predicted classes $(0,1)$ [1].

**Marking:** Individual marks are indicated in square brackets above.

**Study guide reference:** W1 §§2–4; W2 §§4,6; W3 §3



**Study explanation:**

Subtract 0.5 times the gradient from $(0,0)^T$, giving $(0,0.5)^T$. Re-evaluate with the new parameters: scores $1(0)+0(0.5)=0$ and $1(0)+2(0.5)=1$. The strict rule assigns 0 to the tie and 1 to the positive score.

</details>

**(d) [2 marks]** In a tensor implementation, suppose probabilities have shape $(2,1)$ but labels have shape $(2,)$. What is the subtraction's shape? Give a correction.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Broadcasting yields $(2,2)$ [1]; reshape labels to $(2,1)$ or make both arrays one-dimensional with aligned shapes [1].

**Marking:** Individual marks are indicated in square brackets above.

**Study guide reference:** W1 §§2–4; W2 §§4,6; W3 §3



**Study explanation:**

A shape $(2,)$ aligns as $(1,2)$ for broadcasting, while probabilities have shape $(2,1)$. Singleton axes expand in opposite directions, producing all four pairwise differences rather than two aligned errors. Add a singleton target axis or flatten both to compatible one-dimensional shapes before computing the gradient/loss.

</details>

#### Q2 — PCA directly from observations (10 marks)

The rows of $X$ are $(3,2),(1,2),(2,3),(2,1)$. Use sample covariance with denominator $N-1$. For this question either coordinate can be chosen as the first PCA direction if they tie.

**(a) [3 marks]** Find the mean row and centred matrix, then calculate the sample covariance.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

Mean $(2,2)$ [1]; $X_c=\begin{pmatrix}1&0\\-1&0\\0&1\\0&-1\end{pmatrix}$ [1]; $C=\frac13X_c^TX_c=\frac23I_2$ [1].

**Marking:** Individual marks are indicated in square brackets above.

**Study guide reference:** W7 §§3–4



**Study explanation:**

Feature means are $(3+1+2+2)/4=2$ and $(2+2+3+1)/4=2$. Subtract the mean from every row. The centred column sums vanish; each column has sum of squares 2 and their dot product is zero. Divide the Gram matrix by $N-1=3$ for the specified sample covariance, giving $2I/3$.

</details>

**(b) [2 marks]** Find its two eigenvalues and explain why no unique first component exists.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Both $2/3$ [1]. Equal eigenvalues mean every unit direction has the same variance; an orthonormal basis in that eigenspace is not unique [1].

**Marking:** Individual marks are indicated in square brackets above.

**Study guide reference:** W7 §§3–4



**Study explanation:**

Multiplication by $2I/3$ scales every vector by $2/3$, so both eigenvalues are equal. For any unit p, $p^TCp=2/3$. No direction has strictly greater projected variance, so the first component can be chosen arbitrarily within that eigenspace (with a perpendicular direction completing the basis).

</details>

**(c) [3 marks]** Choose $p=(1,0)^T$. Compute all scores, reconstruct the first and third observations in original coordinates, and give the explained variance fraction.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

Scores $(1,-1,0,0)^T$ [1]; reconstructions $(3,2)$ and $(2,2)$ [1]; explained fraction $1/2$ [1].

**Marking:** Individual marks are indicated in square brackets above.

**Study guide reference:** W7 §§3–4



**Study explanation:**

The chosen p retains only the first centred coordinate: scores 1, -1, 0, 0. For observation one, reconstruct $(1,0)+(2,2)=(3,2)$. For observation three, reconstruct $(0,0)+(2,2)=(2,2)$, losing its second-coordinate deviation. One eigenvalue divided by their sum is $(2/3)/(4/3)=1/2$.

</details>

**(d) [2 marks]** Are the centred coordinates independent? Give an argument using the observations as equally likely outcomes.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

No [1]. Both coordinates are nonzero with probability $1/2$ each but never simultaneously nonzero; independence would give probability $1/4$ [1].

**Marking:** Individual marks are indicated in square brackets above.

**Study guide reference:** W7 §§3–4



**Study explanation:**

Treat each of the four rows as equally likely. The events that the first and second coordinates are nonzero each occur on two rows, so each has probability 1/2. No row has both nonzero, so their joint event has probability 0, not the product 1/4. This proves dependence despite zero covariance.

</details>

#### Q3 — VAE reconstruction and inference (10 marks)

A VAE encodes two independent latent coordinates with $\mu=(1,0)$ and $\sigma=(1,2)$, using a standard normal prior. A sampled noise vector is $\epsilon=(-1,0.5)$. For this latent sample the decoder predicts two pixel probabilities $(0.75,0.25)$ for target $(1,1)$.

**(a) [2 marks]** Calculate the sampled latent vector and identify the distribution of the noise vector.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$z=\mu+\sigma\odot\epsilon=(0,1)$ [1]; $\epsilon\sim\mathcal N(0,I)$ [1].

**Marking:** Individual marks are indicated in square brackets above.

**Study guide reference:** W8 §§2,4–6



**Study explanation:**

For independent standard-normal noise coordinates use $z_j=\mu_j+\sigma_j\epsilon_j$. First coordinate $1+1(-1)=0$, second $0+2(0.5)=1$. The draw has distribution $\mathcal N(0,I)$, and multiplication with sigma is elementwise, not a dot product.

</details>

**(b) [3 marks]** Calculate the KL divergence for each latent coordinate and their total (three decimals).

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

First $\frac12(1+1-1-\ln1)=0.5$ [1]; second $\frac12(4-1-\ln4)=0.807$ [1]; total $1.307$ [1].

**Marking:** Individual marks are indicated in square brackets above.

**Study guide reference:** W8 §§2,4–6



**Study explanation:**

Independent Gaussian coordinates contribute additively to KL. For coordinate one, variance is 1 and mean is 1, giving half of $1+1-1-0=1$, or 0.5. For coordinate two, mean is zero and variance 4; half of $4-1-\ln4$ is 0.806853. Summing gives 1.306853, rounded to 1.307.

</details>

**(c) [3 marks]** Compute summed reconstruction BCE and the one-sample estimate of negative ELBO. Which terms encourage reconstruction and prior matching?

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

BCE $-\ln0.75-\ln0.25=1.674$ [1]; negative ELBO $1.674+1.307=2.981$ [1]; BCE rewards reconstructing data, KL encourages posterior matching the prior [1].

**Marking:** Individual marks are indicated in square brackets above.

**Study guide reference:** W8 §§2,4–6



**Study explanation:**

Both target pixels are 1, so BCE is $-\ln(0.75)-\ln(0.25)$, approximately $0.287682+1.386294=1.673976$. The expected reconstruction log-likelihood is estimated using this sample; its negative is BCE. Negative ELBO adds positive BCE and positive KL, giving 2.980829. Minimise this sum, equivalently maximise ELBO; do not subtract KL when minimising negative ELBO.

</details>

**(d) [2 marks]** Explain the distinction between the true posterior and approximate posterior and why the latter is useful.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

True posterior $p_\theta(z\mid x)$ is defined by Bayes' rule but its evidence integral is generally difficult [1]; learned encoder $q_\phi(z\mid x)$ approximates it and provides tractable inference/training [1].

**Marking:** Individual marks are indicated in square brackets above.

**Study guide reference:** W8 §§2,4–6



**Study explanation:**

Bayes' rule defines the true posterior as $p_\theta(z|x)=p_\theta(x|z)p(z)/p_\theta(x)$, with evidence obtained by integrating over z. That integral is generally difficult for a nonlinear decoder. The encoder supplies a tractable parameterised approximation $q_\phi(z|x)$ from which latent samples can be drawn for training.

</details>

---

## Mock 13

### Section A — Short questions (50 marks)

Answer all 25 questions. Each question is worth 2 marks.

#### Q01 — 2 marks

For matrices $A$ of shape $2\times3$ and $B$ of shape $3\times4$, give the shape of $AB$ and $(AB)^T$.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$2\times4$ and $4\times2$.

**Marking:** 1 each.

**Study guide reference:** W1 §2



**Study explanation:**

Matrix multiplication contracts the shared dimension 3. The outer dimensions are 2 and 4, so AB has shape $2\times4$. Transposition exchanges the axes, giving $4\times2$ for $(AB)^T$. The operation is not elementwise multiplication.

</details>

#### Q02 — 2 marks

Differentiate $u(t)=t e^t$ and evaluate the derivative at $t=0$.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Product rule: $u'(t)=e^t+te^t$; $u'(0)=1$.

**Marking:** 1 each.

**Study guide reference:** W1 §4



**Study explanation:**

Apply the product rule: derivative of t is 1 and derivative of $e^t$ is $e^t$. Thus $u'(t)=e^t+te^t=e^t(1+t)$. At zero, $e^0=1$, so the result is 1.

</details>

#### Q03 — 2 marks

The function $F(u,v)=u^2-v^2$ has a stationary point at the origin. Explain why this is neither a local maximum nor a local minimum.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Along the $u$ axis nearby values are positive; along the $v$ axis nearby values are negative (origin is a saddle).

**Marking:** 1 for each direction.

**Study guide reference:** W1 §5



**Study explanation:**

At the origin the gradient $(2u,-2v)^T$ is zero. Along the u-axis the function is $u^2>0$ at nonzero points; along the v-axis it is $-v^2<0$. Both larger and smaller values occur arbitrarily close to the origin, so it is a saddle point.

</details>

#### Q04 — 2 marks

Two tensors each have shape $(2,3)$. Give the shape after concatenation along axis 0 and after stacking along a new axis 0.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Concatenation $(4,3)$; stacking $(2,2,3)$.

**Marking:** 1 each.

**Study guide reference:** W2 §7



**Study explanation:**

Concatenation along axis 0 joins the existing rows, producing four rows of length 3: $(4,3)$. Stack creates a new first axis of length two selecting the original tensor, preserving its two existing axes. The stacked shape is $(2,2,3)$.

</details>

#### Q05 — 2 marks

Write the feature row for input $x=-2$ in an affine quadratic regression $b+w_1x+w_2x^2$, then give the prediction for parameters $(1,2,-1)^T$.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Feature row $(1,-2,4)$; prediction $1-4-4=-7$.

**Marking:** 1 each.

**Study guide reference:** W2 §5



**Study explanation:**

The feature row is $(1,x,x^2)$, which becomes $(1,-2,4)$. Dot it with $(1,2,-1)^T$: $1+(-2)(2)+4(-1)=1-4-4=-7$. Even though the input is squared, the prediction is linear in its trainable coefficients.

</details>

#### Q06 — 2 marks

A design matrix has 4 columns but only 3 observations. Can $X^TX$ be invertible? Justify.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

No; its rank is at most 3, below its dimension 4.

**Marking:** 1 each.

**Study guide reference:** W2 §4



**Study explanation:**

The rank of a $3\times4$ matrix cannot exceed 3. Therefore its four columns are linearly dependent and there exists nonzero v with $Xv=0$. Then $X^TXv=0$ too, proving the $4\times4$ Gram matrix singular. The inverse formula is not valid.

</details>

#### Q07 — 2 marks

A classifier probability is $\sigma(s)=0.2$. What is $\sigma(-s)$ and what class is predicted from $s$?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$0.8$; class 0 because $p<0.5$.

**Marking:** 1 each.

**Study guide reference:** W3 §1



**Study explanation:**

The sigmoid identity is $\sigma(-s)=1-\sigma(s)$. Thus $\sigma(-s)=0.8$. A positive-class probability of 0.2 lies below the 0.5 threshold, so s is negative and the course prediction is class 0.

</details>

#### Q08 — 2 marks

A model's multiclass logits are $(2,0,-1)$. If the same number 10 is added to every logit, will the probabilities change? Explain mathematically.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

No; numerator and denominator of softmax are both multiplied by $e^{10}$, which cancels.

**Marking:** 1 for no; 1 for explanation.

**Study guide reference:** W3 §4



**Study explanation:**

If a common constant c is added, $e^{a_i+c}=e^ce^{a_i}$. Both numerator and denominator of softmax gain the same factor $e^c$, which cancels. The distribution, not just its largest component, stays exactly the same mathematically.

</details>

#### Q09 — 2 marks

A single affine layer has $W$ of shape $4\times7$ in row notation. Give the shape of its bias row and the output for a batch of 12 input rows.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Bias $1\times7$; output $12\times7$.

**Marking:** 1 each.

**Study guide reference:** W4 §2



**Study explanation:**

W has four input coordinates and seven output coordinates. One bias is needed per output, giving shape $1\times7$. A $12\times4$ batch times a $4\times7$ matrix gives $12\times7$; adding the bias broadcasts the same seven values to every row.

</details>

#### Q10 — 2 marks

Does the ordinary derivative of ReLU exist at zero? What backward multiplier does the tutor's step convention use at zero?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

No, left and right slopes differ; multiplier 0.

**Marking:** 1 each.

**Study guide reference:** W4 §5



**Study explanation:**

On the negative side ReLU has slope 0, and on the positive side slope 1. The left and right derivatives differ at zero, so the ordinary derivative is undefined. For computation the tutor chooses step(0)=0; this is a convention, not a proof that the derivative exists.

</details>

#### Q11 — 2 marks

An output has three equal logits, with correct class 2. Give the cross-entropy gradient with respect to the three logits.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Softmax $(1/3,1/3,1/3)$; gradient $(1/3,-2/3,1/3)$.

**Marking:** 1 each.

**Study guide reference:** W5 §3



**Study explanation:**

Three equal logits produce equal softmax probabilities $1/3$ each. Class 2 has one-hot target $(0,1,0)$. Subtract the target from the probabilities to get $(1/3,1/3-1,1/3)=(1/3,-2/3,1/3)$. This is the derivative with respect to logits, not probabilities.

</details>

#### Q12 — 2 marks

A previous hidden layer has $a=(2,-3)$ and the gradient with respect to its activations is $(-4,6)$. Find the gradient with respect to its preactivations.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Multiply elementwise by $(1,0)$, yielding $(-4,0)$.

**Marking:** 1 for mask; 1 for result.

**Study guide reference:** W5 §2



**Study explanation:**

ReLU passes the gradient through unchanged where a is positive and blocks it where a is negative. The mask for $(2,-3)$ is $(1,0)$. Elementwise multiply it by $(-4,6)$, giving $(-4,0)$. The blocked coordinate receives no gradient regardless of its incoming derivative 6.

</details>

#### Q13 — 2 marks

A dataset contains 100 observations with 6 features. Three PCA directions are retained. Give the shapes of $P_k$ and the score matrix $Z_k$.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$P_k$ is $6\times3$; $Z_k$ is $100\times3$.

**Marking:** 1 each.

**Study guide reference:** W7 §4



**Study explanation:**

With six features, each retained loading is a column of length six. Three such columns form $P_k$ of shape $6\times3$. The centred data matrix has shape $100\times6$, so the scores $Z_k=X_cP_k$ have shape $100\times3$, one score row for each observation.

</details>

#### Q14 — 2 marks

Why does ICA seek non-Gaussian directions in the source-separation example? Give one ambiguity that remains in the recovered components.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Mixtures of independent sources tend to be more Gaussian; searching non-Gaussian directions can reveal sources. Sign, scale or order is ambiguous.

**Marking:** 1 each.

**Study guide reference:** W7 §6



**Study explanation:**

PCA uses only covariance and may yield uncorrelated mixtures, whereas ICA looks for directions whose distributions reveal independent sources through non-Gaussianity. Linear combinations of independent non-Gaussian sources are generally more Gaussian-looking in the lecture example. Source recovery can leave sign, scale or permutation ambiguities; their ordering is not fixed by independence.

</details>

#### Q15 — 2 marks

In the guide's MNIST autoencoder, why does the decoder's pixel output use a sigmoid? Why are raw logits supplied to a BCE-with-logits loss?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Sigmoid yields intensities/probabilities in $(0,1)$; the loss internally performs stable sigmoid/BCE computation.

**Marking:** 1 each.

**Study guide reference:** W8 §2



**Study explanation:**

The guide's pixel BCE treats each target pixel as a Bernoulli-like quantity, so the sigmoid maps decoder scores to the probability/intensity range (0,1). A BCE-with-logits implementation incorporates sigmoid and logarithms stably; it expects the raw scores, not probabilities already passed through sigmoid. Sigmoid is used when interpreting or displaying the reconstruction.

</details>

#### Q16 — 2 marks

Two latent points decode to plausible digits, but their midpoint decodes to an ambiguous image in a deterministic AE. Explain why this can occur.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Training constrains decoder behaviour on encoded samples; the midpoint may lie in a gap with no training codes, so good reconstruction at endpoints does not ensure good interpolation.

**Marking:** 1 for unconstrained gaps; 1 for implication.

**Study guide reference:** W8 §3



**Study explanation:**

The AE's loss only constrains decoding of codes assigned to training examples. The straight line between two encoded digits may pass through a region with few or no training codes. A midpoint can therefore decode ambiguously even if both endpoints are good; prior regularisation in a VAE aims to improve the usefulness of the latent space.

</details>

#### Q17 — 2 marks

An SAE feature has nonzero activity on 2 of 10 evaluation examples, with magnitudes 1 and 9. What is its activation frequency and why is it not a dead feature?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Frequency $2/10=0.2$; it is active on at least one example.

**Marking:** 1 each.

**Study guide reference:** W9 §7



**Study explanation:**

Frequency counts the examples with nonzero activation, not their magnitudes. Two of ten gives $2/10=0.2$ or 20 percent. The values 1 and 9 affect activation strength, not the count. A dead feature would have no nonzero activations on the evaluation examples.

</details>

#### Q18 — 2 marks

Why normalise decoder direction lengths when training an L1 sparse autoencoder? Describe the unwanted rescaling otherwise possible.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Shrink activations to reduce L1 while increasing decoder weights to preserve reconstruction; unit decoder norm prevents this scale evasion.

**Marking:** 1 each.

**Study guide reference:** W9 §7



**Study explanation:**

In $W_dh$, multiplying a decoder column by c and dividing its associated activation by c preserves the reconstruction contribution. For positive c larger than one, the L1 activation penalty becomes smaller without any real improvement in sparsity of represented information. Constraining direction lengths prevents that trivial rescaling from defeating the penalty.

</details>

#### Q19 — 2 marks

A query and key each have dimension 4, with dot product 6. Give the scaled score and explain why a causal mask may replace it with $-\infty$.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Score $6/\sqrt4=3$; a future key is forbidden and must receive zero softmax weight.

**Marking:** 1 each.

**Study guide reference:** W9 §6



**Study explanation:**

The score scaling is by the square root of the key dimension: $6/\sqrt4=3$. If the key belongs to a position later than the query, the causal mask replaces this score by negative infinity so its exponential is zero and it receives no attention weight. The position is excluded regardless of compatibility.

</details>

#### Q20 — 2 marks

What architectural idea distinguishes Vision Transformer input handling from an ordinary pixel-grid CNN? Why add positional information?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Split the image into patches represented as tokens; positions distinguish spatial arrangement that token content alone may not convey.

**Marking:** 1 each.

**Study guide reference:** W10 §2



**Study explanation:**

A ViT creates a token sequence from image patches by embedding each patch. A CNN instead applies spatial kernels directly to a pixel or feature-map grid. Attention needs positional information to distinguish the original locations/order of patches and learn spatial relationships between them.

</details>

#### Q21 — 2 marks

What is compound scaling in EfficientNet? Why consider more than just parameter count when comparing vision architectures?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

It balances depth, width and input resolution. Accuracy and computational operations or memory costs also matter.

**Marking:** 1 each.

**Study guide reference:** W10 §2



**Study explanation:**

EfficientNet compound scaling considers network depth, width and input resolution together rather than enlarging only one dimension. Parameter count measures stored learned weights but not all computation, which also depends on the size of feature maps and the operations performed. The lecture compares architecture efficiency with more than one metric.

</details>

#### Q22 — 2 marks

What does a WGAN critic replace in the standard adversarial setup? What training benefit is intended?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

It replaces the conventional discriminator objective with a Wasserstein-distance-based critic; aims to give more informative training signals.

**Marking:** 1 each.

**Study guide reference:** W10 §4



**Study explanation:**

A WGAN replaces the ordinary discriminator probability classifier with a critic that assigns real-valued scores to samples. Training uses a Wasserstein-style discrepancy rather than the original adversarial classification objective. The intended benefit is a more useful, stable training signal; it does not guarantee that every generated distribution is correct.

</details>

#### Q23 — 2 marks

For skip-gram with vocabulary size 3, the centre/context dot products are $(0,0,0)$. What probability is assigned to each context word? What is the negative log likelihood for any one observed context word?

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Each probability $1/3$; loss $\ln3\approx1.099$.

**Marking:** 1 each.

**Study guide reference:** W11 §3



**Study explanation:**

Softmax of three zeros has numerator $e^0=1$ for each and denominator $1+1+1=3$. Every candidate context word has probability $1/3$. For an observed target, negative log-likelihood is $-\ln(1/3)=\ln3\approx1.099$.

</details>

#### Q24 — 2 marks

For text-to-text T5, why can classification be formulated as generation? Give one contrast with an encoder-only classifier.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

T5 can generate a text label as an output sequence; an encoder-only classifier instead predicts a label from an encoded representation with a classifier head.

**Marking:** 1 each.

**Study guide reference:** W11 §5



**Study explanation:**

T5 maps text input to text output, so a classification target can be a generated class-name string conditioned on the input. An encoder-only classifier such as the guide's BERT example instead uses a contextual input representation and a classification head to output class logits. Both can classify, but their output mechanisms differ.

</details>

#### Q25 — 2 marks

A batch contains 16 token sequences, each of length 20, and the vocabulary has 100 tokens. Give the next-token logit tensor shape and the shape of aligned integer targets before flattening.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Logits $(16,20,100)$; targets $(16,20)$.

**Marking:** 1 each.

**Study guide reference:** W10 §6



**Study explanation:**

Each of the 16 sequences has 20 positions and each position predicts 100 vocabulary logits, giving shape $(16,20,100)$. Each aligned target is a single integer token ID rather than a vector of 100 probabilities, giving shape $(16,20)$. Before loss evaluation the corresponding position and target must remain aligned; the question is about already aligned targets.

</details>

### Section B — Long questions (20 marks)

Answer two of the following three questions. All three model solutions are included.

#### Q1 — Scalar ReLU network and chain rule (10 marks)

Consider $a_1=w_1x+b_1$, $h=\mathrm{ReLU}(a_1)$, $f=w_2h+b_2$, $L=(f-y)^2$. Let $x=2$, $y=3$, $w_1=2$, $b_1=-1$, $w_2=2$, $b_2=1$. All parameters are trainable.

**(a) [2 marks]** Compute $a_1,h,f$ and $L$.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$a_1=3,h=3$ [1]; $f=7,L=16$ [1].

**Marking:** Individual marks are indicated in square brackets above.

**Study guide reference:** W4 §4; W5 §§1–2



**Study explanation:**

First compute $2(2)-1=3$; positive preactivation passes through ReLU unchanged. The final affine output is $2(3)+1=7$. Its residual is $7-3=4$, and squared loss is $4^2=16$. Store the hidden preactivation and activation for backpropagation.

</details>

**(b) [3 marks]** Compute $\partial L/\partial f$, $\partial L/\partial w_2$ and $\partial L/\partial b_2$.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

$2(7-3)=8$ [1]; $8h=24$ [1]; $8$ [1].

**Marking:** Individual marks are indicated in square brackets above.

**Study guide reference:** W4 §4; W5 §§1–2



**Study explanation:**

The derivative of $(f-y)^2$ is $2(f-y)=8$. The output f has derivative h=3 with respect to $w_2$ and derivative 1 with respect to $b_2$. Applying the chain rule gives $8\cdot3=24$ and $8\cdot1=8$ respectively.

</details>

**(c) [3 marks]** Compute $\partial L/\partial a_1$, $\partial L/\partial w_1$ and $\partial L/\partial b_1$.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

$8w_2\mathrm{ReLU}'(3)=16$ [1]; $16x=32$ [1]; $16$ [1].

**Marking:** Individual marks are indicated in square brackets above.

**Study guide reference:** W4 §4; W5 §§1–2



**Study explanation:**

Move backward through the output weight and hidden ReLU. The derivative with respect to h is $8\cdot2=16$; because $a_1=3>0$, its ReLU multiplier is 1. The preactivation derivative remains 16. Since $a_1=w_1x+b_1$, its partial derivatives with respect to those parameters are x=2 and 1; multiply to get 32 and 16.

</details>

**(d) [2 marks]** Suppose instead that $b_1=-5$ with all other original quantities unchanged. State which gradients become zero, and which final-layer gradient remains nonzero.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$a_1=-1,h=0$; gradients for $w_1,b_1,w_2$ vanish [1]; $\partial L/\partial b_2=2(1-3)=-4$ remains nonzero [1].

**Marking:** Individual marks are indicated in square brackets above.

**Study guide reference:** W4 §4; W5 §§1–2



**Study explanation:**

With the changed bias, $a_1=4-5=-1$, so h=0 and f=1. The output derivative is $2(1-3)=-4$. Its product with h gives zero for $w_2$, and the inactive ReLU blocks the derivative reaching $w_1,b_1$. The output bias enters f directly with derivative 1, so its derivative remains -4. Use original parameters except for the specified bias change.

</details>

#### Q2 — Convolution, pooling and classifier heads (10 marks)

A one-channel $4\times4$ image is $I=\begin{pmatrix}1&0&2&1\\2&3&0&2\\0&2&1&0\\1&0&2&4\end{pmatrix}$. Apply the course's local weighted-sum convolution (no kernel flip) with $K=\begin{pmatrix}1&0\\0&-1\end{pmatrix}$, stride 1, no padding and no bias.

**(a) [3 marks]** Calculate the full output feature map and its shape.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

$3\times3$ [1]; each entry is top-left minus bottom-right, giving $\begin{pmatrix}-2&0&0\\0&2&0\\0&0&-3\end{pmatrix}$ [2].

**Marking:** Individual marks are indicated in square brackets above.

**Study guide reference:** W9 §2; W10 §§2–3



**Study explanation:**

The unpadded kernel can start at three rows and three columns because $4-2+1=3$. Each weighted sum is the patch's top-left entry minus its bottom-right entry. Compute the rows as $1-3,0-0,2-2$; $2-2,3-1,0-0$; $0-0,2-2,1-4$. Arrange these nine responses in their spatial order; do not flip the kernel or apply ReLU unless requested.

</details>

**(b) [2 marks]** Replace the kernel by a 2 by 2 all-ones kernel. Calculate the top-left and bottom-right output entries.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Top-left $1+0+2+3=6$ [1]; bottom-right $1+0+2+4=7$ [1].

**Marking:** Individual marks are indicated in square brackets above.

**Study guide reference:** W9 §2; W10 §§2–3



**Study explanation:**

An all-ones kernel sums all four entries of its patch. At the top left, the entries are 1, 0, 2, 3, giving 6. At the bottom right they are 1, 0, 2, 4, giving 7. The output grid still has three rows and three columns because only the kernel values changed.

</details>

**(c) [3 marks]** For the all-ones kernel, compute the top-left 2 by 2 region of the output map, then max pool that region.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

Region $\begin{pmatrix}6&5\\7&6\end{pmatrix}$ [2, one per correct row]; maximum 7 [1].

**Marking:** Individual marks are indicated in square brackets above.

**Study guide reference:** W9 §2; W10 §§2–3



**Study explanation:**

The four top-left output positions use overlapping patches. Their sums are $1+0+2+3=6$, $0+2+3+0=5$, $2+3+0+2=7$, and $3+0+2+1=6$. Max pooling chooses the largest of these responses, 7, rather than adding or averaging them.

</details>

**(d) [2 marks]** A larger CNN ends with 16 feature maps of size $4\times4$, followed by an affine 5-class head. Compare the number of parameters including biases with flattening versus global average pooling.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Flatten: $(16\cdot16)5+5=1285$ [1]; GAP: $16\cdot5+5=85$ [1].

**Marking:** Individual marks are indicated in square brackets above.

**Study guide reference:** W9 §2; W10 §§2–3



**Study explanation:**

Flattening gives $16\cdot4\cdot4=256$ features. Each of five outputs has 256 weights and one bias, so total $5(256+1)=1285$. Global average pooling summarises each feature map with a single number, giving 16 inputs and $5(16+1)=85$ parameters. Pooling itself introduces no learned weights here.

</details>

#### Q3 — Sparse features and language representations (10 marks)

A language-model activation vector is $x=(3,2)^T$. An SAE has decoder directions $d_1=(1,0)^T$, $d_2=(0,1)^T$, $d_3=(1,1)^T/\sqrt2$ and nonnegative activations $(2,1,\sqrt2)$. Its decoder has zero bias and reconstruction uses squared Euclidean distance.

**(a) [2 marks]** Compute the reconstruction and squared error before sparsification.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

$2d_1+d_2+\sqrt2d_3=(3,2)^T$ [1]; error zero [1].

**Marking:** Individual marks are indicated in square brackets above.

**Study guide reference:** W9 §7; W11 §§1–5



**Study explanation:**

Multiply each decoder direction by its activation: $2d_1=(2,0)^T$, $d_2=(0,1)^T$, and $\sqrt2d_3=(1,1)^T$. Add to obtain $(3,2)^T$, which equals x exactly. Both residual coordinates are zero, hence the squared reconstruction error is zero.

</details>

**(b) [3 marks]** Apply TopK with $k=2$ to the given activations. Calculate the new reconstruction and squared error.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

Retain activations 2 and $\sqrt2$ on features 1 and 3 [1]; reconstruction $(3,1)^T$ [1]; error 1 [1].

**Marking:** Individual marks are indicated in square brackets above.

**Study guide reference:** W9 §7; W11 §§1–5



**Study explanation:**

Compare activation magnitudes: $2>\sqrt2>1$. TopK keeps the first and third activations and zeros the second, so the code is $(2,0,\sqrt2)$. Its reconstruction is $(2,0)+(1,1)=(3,1)$. The missing contribution changes only the second coordinate, giving squared error $0^2+(-1)^2=1$.

</details>

**(c) [2 marks]** Instead use the L1-penalised objective $L=\|x-\hat x\|^2+0.5\|h\|_1$. Calculate this objective for the original and TopK codes, then state which is smaller.

<details>
<summary>Show model answer, marks and detailed explanation (2 marks)</summary>

**Model answer (exam style):**

Original $0.5(3+\sqrt2)\approx2.207$ [1]; TopK $1+0.5(2+\sqrt2)\approx2.707$, so original smaller [1].

**Marking:** Individual marks are indicated in square brackets above.

**Study guide reference:** W9 §7; W11 §§1–5



**Study explanation:**

The original L1 norm is $2+1+\sqrt2=3+\sqrt2$ with zero reconstruction error. The TopK norm is $2+\sqrt2$, but its reconstruction error is 1. The penalty falls by 0.5 while the squared error rises by 1, so the total objective rises by 0.5. Thus the original code is better under this particular lambda, even though TopK has fewer active features.

</details>

**(d) [3 marks]** Explain why sparsity is desirable even if reconstruction becomes worse, why a wide SAE is used, and how you could investigate the meaning of a feature learned from language-model activations.

<details>
<summary>Show model answer, marks and detailed explanation (3 marks)</summary>

**Model answer (exam style):**

Few active directions can improve interpretability [1]; a wide dictionary provides many possible features [1]; inspect inputs with high activation for shared meaning or intervene on a decoder direction and inspect output [1].

**Marking:** Individual marks are indicated in square brackets above.

**Study guide reference:** W9 §7; W11 §§1–5



**Study explanation:**

A wide decoder provides many possible directions, while sparsity encourages each individual input to use only a few. This can make the contribution of a direction easier to interpret, even if restricting the code raises reconstruction error. Check high-activation inputs for shared properties, or intervene along a direction and inspect the model output. Neither sparsity nor perfect reconstruction alone proves meaningful features.

</details>

---

## Shared formula sheet

The following is the formula sheet from the supplied SEMTM0051 sample examination, transcribed into LaTeX for convenient use with all thirteen mocks. The PDFs retain their original formula sheets.

**Linear regression.** $\theta^*=(X^\top X)^{-1}X^\top y$, provided $X^\top X$ is invertible. Include a column of ones in $X$ when fitting an intercept.

**Matrix inverse.** $\begin{pmatrix}a&b\\c&d\end{pmatrix}^{-1}=\frac{1}{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$, assuming $ad-bc\ne0$.

**Sigmoid and softmax.** $\sigma(x)=\frac{1}{1+e^{-x}}$, $\operatorname{softmax}(a)_i=\frac{e^{a_i}}{\sum_j e^{a_j}}$.

**Cross-entropy loss.** Binary: $L=-y\ln p-(1-y)\ln(1-p)$, where $y\in\{0,1\}$ and $p$ is the predicted probability of the positive class. Multiclass: $L=-\ln\operatorname{softmax}(a)_c$ for true class $c$.

**Derivatives.** $\sigma'(x)=\sigma(x)(1-\sigma(x))$. ReLU derivative is 1 for positive input and 0 for negative input; at 0 software often uses 0 by convention, not a mathematical derivative.

**2D convolution.** $a_{x,y}=\sum_{\delta x=-1}^{1}\sum_{\delta y=-1}^{1} h_{x+\delta x,y+\delta y}W_{\delta x,\delta y}$.

**Momentum.** $v\leftarrow\beta v+g$, $w\leftarrow w-\eta v$.

**Adam.** $m\leftarrow\beta_1m+(1-\beta_1)g$, $s\leftarrow\beta_2s+(1-\beta_2)g^2$, $w\leftarrow w-\eta\frac{m}{\sqrt{s}+\epsilon}$ (bias corrections omitted).

**Scaled dot-product attention.** $\operatorname{Attention}(Q,K,V)=\operatorname{softmax}(QK^\top/\sqrt{d})V$, with row-wise softmax.

**KL divergence between Gaussians.** $\operatorname{KL}(\mathcal N(\mu,\sigma^2)\|\mathcal N(0,1))=\frac12(\mu^2+\sigma^2-1-\ln\sigma^2)$.

**Evidence lower bound.** $\ln p_\theta(x)\ge\mathbb E_{q_\phi(z\mid x)}[\ln p_\theta(x\mid z)]-\operatorname{KL}(q_\phi(z\mid x)\|p(z))$.
