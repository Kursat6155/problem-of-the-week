# Problem of the Week — Archive

One engineering micro-problem every week — energy, AI and mathematics — with hints, worked answers and machine-checked solutions.

Every problem below is backed by an executable solution in `src/potw/solutions.py` and recorded in `src/potw/data/answers.json`. The test suite checks every answer against these reference values.

Part of [Kürşat Deniz's](https://github.com/Kursat6155) weekly problem series. Repository: [Kursat6155/problem-of-the-week](https://github.com/Kursat6155/problem-of-the-week).

## Energy (18 problems)

### Week 1 — Fuel-cell stack output

A hydrogen fuel-cell stack has 60 cells in series. Each cell outputs 0.70 V at a current of 50 A. What is the total stack power in kW?

**Hint:** Cells in series add voltage; power is voltage times current.

<details>
<summary>Show answer (Week 1)</summary>

$P = 0.70 \times 60 \times 50 = 2100\,\text{W} = \mathbf{2.1\,kW}$.

</details>

### Week 4 — Hydrogen fuel-cell efficiency

A fuel cell produces 1.5 kW of electricity while consuming 0.10 kg of hydrogen per hour. Taking the lower heating value of hydrogen as 33.3 kWh/kg, what is the electrical efficiency?

**Hint:** Chemical input power is mass flow rate times LHV.

<details>
<summary>Show answer (Week 4)</summary>

Input power $= 0.10 \times 33.3 = 3.33\,\text{kW}$. Efficiency $= 1.5 / 3.33 = 0.4505 \approx \mathbf{45.0\%}$.

</details>

### Week 7 — Electrolyser specific energy

A 2.0 MW PEM electrolyser produces 40 kg of hydrogen per hour. What is its specific energy consumption in kWh per kg of H₂?

**Hint:** Convert power to energy over one hour, then divide by mass.

<details>
<summary>Show answer (Week 7)</summary>

In one hour it uses 2000 kWh for 40 kg, so $2000 / 40 = \mathbf{50\,kWh/kg}$.

</details>

### Week 10 — Power-factor correction

An industrial load draws 30 kW at a lagging power factor of 0.75. How many kvar of capacitance are needed to raise the power factor to 0.95?

**Hint:** $Q = P \tan(\arccos(\mathrm{PF}))$; subtract the target reactive power from the initial reactive power.

<details>
<summary>Show answer (Week 10)</summary>

Initial $Q_1 = 30 \tan(\arccos 0.75) = 26.46$ kvar. Target $Q_2 = 30 \tan(\arccos 0.95) = 9.86$ kvar. Needed: $26.46 - 9.86 \approx \mathbf{16.6\,kvar}$.

</details>

### Week 13 — Usable battery energy

A 12 V, 100 Ah battery is discharged to 90% depth of discharge. Assuming constant nominal voltage, how much usable energy does this represent in kWh?

**Hint:** Nominal energy $= V \times$ capacity in Ah; then apply DoD.

<details>
<summary>Show answer (Week 13)</summary>

Nominal $= 12 \times 100 = 1200\,\text{Wh} = 1.2\,\text{kWh}$. Usable $= 1.2 \times 0.9 = \mathbf{1.08\,kWh}$.

</details>

### Week 16 — Transmission-line efficiency

A line with total conductor resistance 2 Ω delivers 100 kW to a load at 10 kV (single-phase equivalent). What is the transmission efficiency?

**Hint:** Find the current $I = P/V$, then the resistive loss $I^2 R$.

<details>
<summary>Show answer (Week 16)</summary>

$I = 100{,}000 / 10{,}000 = 10\,\text{A}$; loss $= 10^2 \times 2 = 200\,\text{W}$. Efficiency $= 100/(100 + 0.2) \approx \mathbf{99.8\%}$.

</details>

### Week 19 — Daily PV yield

A 450 W rooftop PV panel receives an average of 4.5 peak-sun-hours per day. With a system performance ratio of 0.80, what is its average daily energy yield in kWh?

**Hint:** Energy $=$ rated power $\times$ peak-sun-hours $\times$ performance ratio.

<details>
<summary>Show answer (Week 19)</summary>

$0.45\,\text{kW} \times 4.5\,\text{h} \times 0.80 = \mathbf{1.62\,kWh/day}$.

</details>

### Week 22 — Transformer full-load current

A three-phase transformer is rated 50 kVA with a 400 V line-to-line secondary. What is the full-load line current (one decimal place)?

**Hint:** $S = \sqrt{3}\,V_{LL}\,I_L$.

<details>
<summary>Show answer (Week 22)</summary>

$I_L = 50{,}000 / (\sqrt{3} \times 400) \approx \mathbf{72.2\,A}$.

</details>

### Week 25 — Counting hydrogen molecules

How many H₂ molecules are in 1 kg of hydrogen? Use molar mass $M = 2.016\,\text{g/mol}$ and $N_A = 6.022 \times 10^{23}\,\text{mol}^{-1}$. Give the result to three significant figures.

**Hint:** Convert 1 kg to grams, find moles $= m/M$, then multiply by Avogadro's number.

<details>
<summary>Show answer (Week 25)</summary>

$n = 1000 / 2.016 = 496.0\,\text{mol}$; $N = 496.0 \times 6.022 \times 10^{23} \approx \mathbf{2.99 \times 10^{26}}$ molecules.

</details>

### Week 28 — Battery pack energy

An EV battery pack uses 96 LiFePO₄ cells in series, each with 3.2 V nominal voltage and 100 Ah capacity. What is the pack's nominal energy in kWh?

**Hint:** Series cells add voltage; pack capacity in Ah stays the same.

<details>
<summary>Show answer (Week 28)</summary>

Pack voltage $= 96 \times 3.2 = 307.2\,\text{V}$; energy $= 307.2 \times 100 = 30{,}720\,\text{Wh} = \mathbf{30.72\,kWh}$.

</details>

### Week 31 — EV charging time

A 60 kWh EV battery is charged from 20% to 80% using an 11 kW charger with 90% efficiency. How long does charging take, in hours (two decimals)?

**Hint:** Energy added to the battery is 60% of 60 kWh; account for efficiency on the input side.

<details>
<summary>Show answer (Week 31)</summary>

Battery energy $= 0.60 \times 60 = 36\,\text{kWh}$. Grid energy $= 36/0.9 = 40\,\text{kWh}$. Time $= 40/11 \approx \mathbf{3.64\,h}$ (about 3 h 38 min).

</details>

### Week 34 — Hydroelectric output

A hydro plant has a flow of 50 m³/s and a net head of 20 m. With $\rho = 1000\,\text{kg/m}^3$, $g = 9.81\,\text{m/s}^2$, and overall efficiency 85%, what is the electrical output in MW (two decimals)?

**Hint:** $P = \eta \rho g Q h$.

<details>
<summary>Show answer (Week 34)</summary>

$P = 0.85 \times 1000 \times 9.81 \times 50 \times 20 \approx 8.34 \times 10^6\,\text{W} = \mathbf{8.34\,MW}$.

</details>

### Week 37 — The Betz limit

What is the theoretical maximum fraction of wind kinetic energy that a wind turbine can extract (the Betz limit), expressed as a percentage to two decimals?

**Hint:** The Betz coefficient is $16/27$.

<details>
<summary>Show answer (Week 37)</summary>

$16/27 \approx 0.59259$, i.e. $\mathbf{59.26\%}$.

</details>

### Week 40 — Available wind power

A wind turbine has a rotor diameter of 80 m. Air density is $1.225\,\text{kg/m}^3$ and wind speed is 10 m/s. What is the kinetic power available in the wind, in MW (two decimals)?

**Hint:** $P = \tfrac{1}{2} \rho A v^3$ with $A = \pi r^2$.

<details>
<summary>Show answer (Week 40)</summary>

$A = \pi \times 40^2 \approx 5026.5\,\text{m}^2$; $P = 0.5 \times 1.225 \times 5026.5 \times 1000 \approx 3.08 \times 10^6\,\text{W} = \mathbf{3.08\,MW}$.

</details>

### Week 43 — Real power in an RL circuit

A resistor $R = 30\,\Omega$ and inductor $X_L = 40\,\Omega$ are in series across a 100 V rms AC supply. What real power is dissipated in the resistor?

**Hint:** Impedance magnitude $Z = \sqrt{R^2 + X_L^2}$; current $I = V/Z$; real power $P = I^2 R$.

<details>
<summary>Show answer (Week 43)</summary>

$Z = 50\,\Omega$, $I = 100/50 = 2\,\text{A}$, $P = 2^2 \times 30 = \mathbf{120\,W}$ (power factor 0.6).

</details>

### Week 46 — Reserve margin

A power system has 15 MW of available generation and a peak demand of 12 MW. What is the reserve margin as a percentage of peak demand?

**Hint:** Reserve margin $= (\text{available} - \text{peak}) / \text{peak}$.

<details>
<summary>Show answer (Week 46)</summary>

$(15 - 12)/12 = 0.25 = \mathbf{25\%}$.

</details>

### Week 49 — Hydrogen energy content

Hydrogen has a lower heating value of 120 MJ/kg. What is the chemical energy content of 10 kg of hydrogen in kWh?

**Hint:** 1 kWh $= 3.6$ MJ.

<details>
<summary>Show answer (Week 49)</summary>

$10 \times 120 = 1200\,\text{MJ}$; $1200 / 3.6 = \mathbf{333.3\,kWh}$ ($1000/3$ kWh).

</details>

### Week 52 — Synchronous generator speed

A four-pole synchronous generator operates in a 50 Hz grid. At what synchronous speed does it rotate, in rpm?

**Hint:** $n = 120 f / p$ where $p$ is the number of poles.

<details>
<summary>Show answer (Week 52)</summary>

$n = 120 \times 50 / 4 = \mathbf{1500\,rpm}$.

</details>

## AI (17 problems)

### Week 2 — One gradient-descent step

Minimise $f(x) = x^2$ with gradient descent using learning rate $\eta = 0.1$. Starting from $x_0 = 3$, what is $x_1$?

**Hint:** $f'(x) = 2x$ and $x_{t+1} = x_t - \eta f'(x_t)$.

<details>
<summary>Show answer (Week 2)</summary>

$x_1 = 3 - 0.1 \times (2 \cdot 3) = 3 - 0.6 = \mathbf{2.4}$.

</details>

### Week 5 — Softmax probability

A classifier outputs logits $z = [1, 2, 3]$. After applying softmax, what is the probability assigned to the third class? Give three decimal places.

**Hint:** $\mathrm{softmax}(z)_i = e^{z_i} / \sum_j e^{z_j}$.

<details>
<summary>Show answer (Week 5)</summary>

$e^1 + e^2 + e^3 = 2.7183 + 7.3891 + 20.0855 = 30.1929$, so $p_3 = 20.0855 / 30.1929 \approx \mathbf{0.665}$ (66.5%).

</details>

### Week 8 — Sigmoid activation

Compute $\sigma(2) = 1 / (1 + e^{-2})$ to three decimal places.

**Hint:** $e^{-2} \approx 0.1353$.

<details>
<summary>Show answer (Week 8)</summary>

$1 / (1 + 0.1353) = 1 / 1.1353 \approx \mathbf{0.881}$.

</details>

### Week 11 — Binary cross-entropy loss

For a single example with true label $y = 1$ and predicted probability $\hat{p} = 0.8$, compute the binary cross-entropy loss $-\ln \hat{p}$ in nats (three decimals).

**Hint:** Only the term for the true class contributes when $y = 1$.

<details>
<summary>Show answer (Week 11)</summary>

$-\ln(0.8) = \ln(1.25) \approx \mathbf{0.223}$ nats.

</details>

### Week 14 — Perceptron decision

A perceptron has weights $w = [2, -1, 1]$, bias $b = -1$, and input $x = [1, 1, 2]$. Compute the weighted sum including bias and state the binary output (threshold at 0, step activation).

**Hint:** Compute $w \cdot x + b$.

<details>
<summary>Show answer (Week 14)</summary>

$2(1) - 1(1) + 1(2) - 1 = 2$. Since $2 \ge 0$, the output is $\mathbf{1}$.

</details>

### Week 17 — F1 score from a confusion matrix

A classifier yields TP = 40, FP = 10, FN = 20. Compute its F1 score to three decimal places.

**Hint:** Precision $= TP/(TP+FP)$, recall $= TP/(TP+FN)$, and $F_1 = 2PR/(P+R)$.

<details>
<summary>Show answer (Week 17)</summary>

$P = 40/50 = 0.80$, $R = 40/60 = 0.667$. $F_1 = 2(0.80)(0.667)/(1.467) \approx \mathbf{0.727}$.

</details>

### Week 20 — Backpropagation gradient

For the loss $L = \tfrac{1}{2}(wx - t)^2$ with $w = 2$, $x = 3$, and target $t = 5$, compute $\partial L / \partial w$.

**Hint:** Chain rule: $\partial L / \partial w = (wx - t)\,x$.

<details>
<summary>Show answer (Week 20)</summary>

$wx = 6$, so gradient $= (6 - 5) \times 3 = \mathbf{3}$.

</details>

### Week 23 — Scaled dot-product attention score

In self-attention, query $q = [1, 2]$ and key $k = [3, 4]$ have dimension $d_k = 2$. Compute the scaled score $q \cdot k / \sqrt{d_k}$ to two decimal places.

**Hint:** Dot product first, then divide by $\sqrt{2}$.

<details>
<summary>Show answer (Week 23)</summary>

$q \cdot k = 3 + 8 = 11$; $11 / \sqrt{2} \approx \mathbf{7.78}$.

</details>

### Week 26 — L2 regularisation penalty

A weight vector is $w = [3, 4]$ and the L2 regularisation strength is $\lambda = 0.01$. Compute $\lambda \|w\|_2^2$.

**Hint:** $\|w\|_2^2 = 3^2 + 4^2$.

<details>
<summary>Show answer (Week 26)</summary>

$\|w\|^2 = 9 + 16 = 25$, so penalty $= 0.01 \times 25 = \mathbf{0.25}$.

</details>

### Week 29 — Gradient step on a shifted quadratic

Minimise $f(x) = (x - 5)^2$ with gradient descent. Starting at $x_0 = 0$ with learning rate $\eta = 0.2$, what is $x_1$?

**Hint:** $f'(x) = 2(x - 5)$.

<details>
<summary>Show answer (Week 29)</summary>

$x_1 = 0 - 0.2 \times 2(0 - 5) = 0 + 2 = \mathbf{2}$.

</details>

### Week 32 — Trainable parameters in a dense layer

A fully connected layer maps 4 input features to 3 outputs and includes a bias for each output. How many trainable parameters does it have?

**Hint:** Weights form a $3 \times 4$ matrix; add 3 bias terms.

<details>
<summary>Show answer (Week 32)</summary>

$3 \times 4 + 3 = 12 + 3 = \mathbf{15}$ parameters.

</details>

### Week 35 — Binary cross-entropy for a confident prediction

Compute $-\ln(0.9)$ to three decimal places. This is the binary cross-entropy loss for a correct positive prediction with $\hat{p} = 0.9$.

**Hint:** $-\ln(0.9) = \ln(10/9)$.

<details>
<summary>Show answer (Week 35)</summary>

$\ln(1.1111) \approx \mathbf{0.105}$ nats.

</details>

### Week 38 — Entropy of a biased bit

A binary source emits 1 with probability 0.9 and 0 with probability 0.1. Compute its Shannon entropy in bits to three decimal places.

**Hint:** $H = -p\log_2 p - (1-p)\log_2(1-p)$.

<details>
<summary>Show answer (Week 38)</summary>

$H = -0.9\log_2 0.9 - 0.1\log_2 0.1 = 0.1368 + 0.3322 \approx \mathbf{0.469}$ bits.

</details>

### Week 41 — Cosine similarity

Compute the cosine similarity between $a = [1, 2, 2]$ and $b = [2, 1, 0]$ to three decimal places.

**Hint:** $\cos\theta = (a \cdot b) / (\|a\|\,\|b\|)$.

<details>
<summary>Show answer (Week 41)</summary>

$a \cdot b = 2 + 2 + 0 = 4$; $\|a\| = 3$, $\|b\| = \sqrt{5} \approx 2.236$. Cosine $= 4 / 6.708 \approx \mathbf{0.596}$.

</details>

### Week 44 — Weight decay update

A weight $w = 1$ receives data gradient $g = 0.5$. With learning rate $\eta = 0.1$ and weight decay $\lambda = 0.01$, compute the updated weight using $w \leftarrow w - \eta(g + \lambda w)$.

**Hint:** Add the decay term $\lambda w$ to the gradient before the update.

<details>
<summary>Show answer (Week 44)</summary>

$w_1 = 1 - 0.1(0.5 + 0.01 \times 1) = 1 - 0.051 = \mathbf{0.949}$.

</details>

### Week 47 — Attention weights

Attention scores are $[0, 1, 1]$. After softmax, what is the weight of the second position (to three decimal places)?

**Hint:** Denominator is $e^0 + e^1 + e^1 = 1 + 2e$.

<details>
<summary>Show answer (Week 47)</summary>

$e / (1 + 2e) = 2.7183 / 6.4366 \approx \mathbf{0.422}$.

</details>

### Week 50 — Accuracy from a confusion matrix

A classifier evaluated on 100 samples gives TP = 50, TN = 40, FP = 10, and FN = 0. What is its accuracy?

**Hint:** Accuracy $= (TP + TN) / \text{total}$.

<details>
<summary>Show answer (Week 50)</summary>

$(50 + 40)/100 = \mathbf{90\%}$.

</details>

## Mathematics (17 problems)

### Week 3 — Smallest solution to two congruences

Find the smallest positive integer $n$ satisfying $n \equiv 2 \pmod 3$ and $n \equiv 3 \pmod 5$.

**Hint:** List numbers congruent to 2 mod 3: 2, 5, 8, 11, ... and check mod 5.

<details>
<summary>Show answer (Week 3)</summary>

Testing $n = 2, 5, 8$: $8 \equiv 3 \pmod 5$, so $\mathbf{n = 8}$ (unique mod 15).

</details>

### Week 6 — Sum of seven on two dice

Two fair six-sided dice are rolled. What is the probability that their sum is 7?

**Hint:** Count ordered pairs $(a,b)$ with $a+b=7$ out of 36 equally likely outcomes.

<details>
<summary>Show answer (Week 6)</summary>

There are 6 favourable pairs: (1,6), (2,5), (3,4), (4,3), (5,2), (6,1). Probability $= 6/36 = \mathbf{1/6}$.

</details>

### Week 9 — Area of a right triangle

A right triangle has legs of length 9 and 12. What is its area?

**Hint:** Area $= \tfrac{1}{2} \times \text{base} \times \text{height}$; the legs are perpendicular.

<details>
<summary>Show answer (Week 9)</summary>

Area $= \tfrac{1}{2} \times 9 \times 12 = \mathbf{54}$ square units. (Hypotenuse is 15.)

</details>

### Week 12 — Definite integral of a quadratic

Evaluate $\int_0^2 3x^2\,dx$.

**Hint:** An antiderivative of $3x^2$ is $x^3$.

<details>
<summary>Show answer (Week 12)</summary>

$\left[x^3\right]_0^2 = 2^3 - 0^3 = \mathbf{8}$.

</details>

### Week 15 — Larger eigenvalue

Find the larger eigenvalue of the matrix $A = \begin{pmatrix} 4 & 1 \\ 2 & 3 \end{pmatrix}$.

**Hint:** Solve $\det(A - \lambda I) = (4-\lambda)(3-\lambda) - 2 = 0$.

<details>
<summary>Show answer (Week 15)</summary>

$\lambda^2 - 7\lambda + 10 = (\lambda - 5)(\lambda - 2) = 0$, so the larger eigenvalue is $\mathbf{5}$.

</details>

### Week 18 — Arrangements of a word

How many distinct ways are there to arrange the letters of the word GENOA?

**Hint:** All five letters are distinct; use permutations of 5 items.

<details>
<summary>Show answer (Week 18)</summary>

$5! = 5 \times 4 \times 3 \times 2 \times 1 = \mathbf{120}$.

</details>

### Week 21 — Modular exponentiation

Compute $7^{100} \bmod 5$.

**Hint:** Reduce the base modulo 5 and look for the cycle of powers of 2 modulo 5.

<details>
<summary>Show answer (Week 21)</summary>

$7 \equiv 2 \pmod 5$; powers of 2 cycle $2, 4, 3, 1$ with period 4. Since $100 \equiv 0 \pmod 4$, the result is $\mathbf{1}$.

</details>

### Week 24 — Waiting for the first head

A fair coin is tossed until the first head appears. What is the expected number of tosses?

**Hint:** The number of tosses is geometric with success probability $p = 1/2$ and expectation $1/p$.

<details>
<summary>Show answer (Week 24)</summary>

For a geometric distribution with $p = 1/2$, $E[N] = 1/p = \mathbf{2}$.

</details>

### Week 27 — Arc length of a sector

A circular sector has radius 7 cm and central angle $60^\circ$. Find the exact arc length in terms of $\pi$.

**Hint:** Arc length $= r\theta$ with $\theta$ in radians; $60^\circ = \pi/3$.

<details>
<summary>Show answer (Week 27)</summary>

$s = 7 \times \pi/3 = \mathbf{7\pi/3\,cm} \approx 7.33\,\text{cm}$.

</details>

### Week 30 — Derivative at e

If $f(x) = x \ln x$, what is $f'(e)$?

**Hint:** Use the product rule; recall $\ln e = 1$.

<details>
<summary>Show answer (Week 30)</summary>

$f'(x) = \ln x + 1$, so $f'(e) = 1 + 1 = \mathbf{2}$.

</details>

### Week 33 — Infinite geometric series

Evaluate $\sum_{n=0}^{\infty} \left(\tfrac{1}{2}\right)^n$.

**Hint:** $\sum_{n=0}^{\infty} r^n = 1/(1-r)$ for $|r| < 1$.

<details>
<summary>Show answer (Week 33)</summary>

$1 / (1 - 1/2) = \mathbf{2}$.

</details>

### Week 36 — Least common multiple

Find $\operatorname{lcm}(84, 36)$.

**Hint:** Prime factorisations: $84 = 2^2 \cdot 3 \cdot 7$ and $36 = 2^2 \cdot 3^2$.

<details>
<summary>Show answer (Week 36)</summary>

Take the highest powers: $2^2 \cdot 3^2 \cdot 7 = 4 \cdot 9 \cdot 7 = \mathbf{252}$.

</details>

### Week 39 — Bayes' rule for a medical test

A disease has 1% prevalence. A test has 99% sensitivity and 99% specificity. Given a positive test, what is the probability that a person has the disease?

**Hint:** $P(D \mid +) = \frac{P(+ \mid D)P(D)}{P(+ \mid D)P(D) + P(+ \mid \neg D)P(\neg D)}$.

<details>
<summary>Show answer (Week 39)</summary>

Numerator $= 0.99 \times 0.01 = 0.0099$; false-positive term $= 0.01 \times 0.99 = 0.0099$. So $P(D \mid +) = 0.0099 / 0.0198 = \mathbf{0.5}$ (50%).

</details>

### Week 42 — Volume of a sphere

Find the exact volume of a sphere of radius 3, in terms of $\pi$.

**Hint:** $V = \tfrac{4}{3}\pi r^3$.

<details>
<summary>Show answer (Week 42)</summary>

$V = \tfrac{4}{3}\pi (27) = \mathbf{36\pi}$ cubic units ($\approx 113.1$).

</details>

### Week 45 — Solving a linear system

Solve the system $2x + 3y = 12$ and $x - y = 1$ for $(x, y)$.

**Hint:** From the second equation $x = y + 1$; substitute into the first.

<details>
<summary>Show answer (Week 45)</summary>

$2(y+1) + 3y = 12 \Rightarrow 5y = 10 \Rightarrow y = 2$, $x = 3$. So $\mathbf{(x, y) = (3, 2)}$.

</details>

### Week 48 — Minimum of a quadratic

Find the minimum value of $f(x) = x^2 + 4x + 7$.

**Hint:** Complete the square: $x^2 + 4x + 7 = (x+2)^2 + 3$.

<details>
<summary>Show answer (Week 48)</summary>

The minimum occurs at $x = -2$ and equals $\mathbf{3}$.

</details>

### Week 51 — Choosing a committee

How many different 3-person committees can be formed from a group of 7 people?

**Hint:** Order does not matter; use $\binom{7}{3}$.

<details>
<summary>Show answer (Week 51)</summary>

$\binom{7}{3} = \frac{7 \times 6 \times 5}{3 \times 2 \times 1} = \mathbf{35}$.

</details>
