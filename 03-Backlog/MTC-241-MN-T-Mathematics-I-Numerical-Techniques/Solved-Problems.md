---
title: Mathematics for Computer Science-I (Numerical Techniques) - Solved Problems
tags: [mathematics, mtc-241, numerical-techniques, solved-problems, exam-prep, practice]
aliases: [Maths-1 Solved Problems, Numerical Techniques Worked Examples, MTC-241 Solved Problems]
subject_code: MTC-241MN
semester: SY-Backlog
credits: 2
type: practice
created: 2026-10-11
updated: 2026-10-11
---

[[00-Dashboard/Home|Home]] | [[03-Backlog/Backlog-Dashboard|Backlog Dashboard]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Mathematics-I-Dashboard|Maths-I Dashboard]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Unit-1|Unit-1]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Unit-2|Unit-2]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Unit-3|Unit-3]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Unit-4|Unit-4]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Formula-Sheet|Formula Sheet]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Solved-Problems|Solved Problems]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Revision|Revision]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/PYQ|PYQ]]

# MTC-241MN Solved Problems - Step-by-Step Worked Numerical Examples

> [!important] Exam Note
> In SPPU examinations, full credit requires demonstrating clean calculation steps: showing table columns, explicit substitution into formulas, and carrying numbers to at least 4 decimal places.

---

## Problem 1: Bisection Method
**Problem:** Find a positive real root of the equation $f(x) = x^3 - 4x - 9 = 0$ lying between $2$ and $3$ using the Bisection method (perform 4 iterations).

### Solution:
**Step 1: Check interval signs:**
- $f(2) = 2^3 - 4(2) - 9 = 8 - 8 - 9 = -9 < 0$
- $f(3) = 3^3 - 4(3) - 9 = 27 - 12 - 9 = +6 > 0$
Since $f(2) \cdot f(3) < 0$, a real root lies in $(2, 3)$. Let $a_1 = 2$, $b_1 = 3$.

**Step 2: Iterations:**
- **Iteration 1:**
  $$
  x_1 = \frac{a_1 + b_1}{2} = \frac{2 + 3}{2} = 2.5
  $$
  $f(2.5) = (2.5)^3 - 4(2.5) - 9 = 15.625 - 10 - 9 = -3.375 < 0$.
  Since $f(2.5) < 0$ and $f(3) > 0$, root lies in $[2.5, 3]$. Set $a_2 = 2.5, b_2 = 3$.

- **Iteration 2:**
  $$
  x_2 = \frac{2.5 + 3}{2} = 2.75
  $$
  $f(2.75) = (2.75)^3 - 4(2.75) - 9 = 20.7969 - 11 - 9 = +0.7969 > 0$.
  Since $f(2.5) < 0$ and $f(2.75) > 0$, root lies in $[2.5, 2.75]$. Set $a_3 = 2.5, b_3 = 2.75$.

- **Iteration 3:**
  $$
  x_3 = \frac{2.5 + 2.75}{2} = 2.625
  $$
  $f(2.625) = (2.625)^3 - 4(2.625) - 9 = 18.0879 - 10.5 - 9 = -1.4121 < 0$.
  Root lies in $[2.625, 2.75]$. Set $a_4 = 2.625, b_4 = 2.75$.

- **Iteration 4:**
  $$
  x_4 = \frac{2.625 + 2.75}{2} = 2.6875
  $$
  $f(2.6875) = (2.6875)^3 - 4(2.6875) - 9 = 19.4104 - 10.75 - 9 = -0.3396 < 0$.

**Conclusion:** After 4 iterations, the approximate root is **$x \approx 2.6875$** (or $2.706$ to 3 decimal places upon further convergence).

---

## Problem 2: Newton-Raphson Method
**Problem:** Use the Newton-Raphson method to find a real root of $x^3 - 2x - 5 = 0$ correct to three decimal places.

### Solution:
**Step 1: Set up functions and initial estimate:**
Let $f(x) = x^3 - 2x - 5$.
Derivative: $f'(x) = 3x^2 - 2$.
Testing values:
- $f(2) = 8 - 4 - 5 = -1 < 0$
- $f(3) = 27 - 6 - 5 = +16 > 0$
Root lies between $2$ and $3$. Since $|f(2)| = 1$ is much closer to $0$ than $f(3) = 16$, choose initial guess $x_0 = 2$.

**Step 2: Newton-Raphson formula:**
$$
x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)} = x_n - \frac{x_n^3 - 2x_n - 5}{3x_n^2 - 2} = \frac{2x_n^3 + 5}{3x_n^2 - 2}
$$

**Step 3: Iteration calculations:**
- **Iteration 1:** ($n = 0, x_0 = 2$)
  $$
  x_1 = \frac{2(2)^3 + 5}{3(2)^2 - 2} = \frac{16 + 5}{12 - 2} = \frac{21}{10} = 2.1
  $$
- **Iteration 2:** ($n = 1, x_1 = 2.1$)
  $$
  f(2.1) = (2.1)^3 - 2(2.1) - 5 = 9.261 - 4.2 - 5 = 0.061
  $$
  $$
  f'(2.1) = 3(2.1)^2 - 2 = 3(4.41) - 2 = 13.23 - 2 = 11.23
  $$
  $$
  x_2 = 2.1 - \frac{0.061}{11.23} = 2.1 - 0.005432 = 2.094568
  $$
- **Iteration 3:** ($n = 2, x_2 = 2.094568$)
  $$
  f(2.094568) = (2.094568)^3 - 2(2.094568) - 5 \approx 0.000185
  $$
  $$
  f'(2.094568) = 3(2.094568)^2 - 2 \approx 11.1615
  $$
  $$
  x_3 = 2.094568 - \frac{0.000185}{11.1615} \approx 2.094551
  $$

Since $x_2$ and $x_3$ agree to four decimal places, the root correct to 3 decimal places is **$x = 2.095$**.

---

## Problem 3: Newton-Gregory Forward Interpolation
**Problem:** The following table gives the values of $y = f(x)$:
| $x$ | 10 | 20 | 30 | 40 | 50 |
|:---:|:---:|:---:|:---:|:---:|:---:|
| $y$ | 46 | 66 | 81 | 93 | 101 |
Estimate the value of $y$ at $x = 15$.

### Solution:
**Step 1: Difference Table Construction:**
Here $h = 10$, $x_0 = 10$, $y_0 = 46$.
Target: $x = 15 \implies u = \frac{x - x_0}{h} = \frac{15 - 10}{10} = 0.5$.

| $x$ | $y$ | $\Delta y$ | $\Delta^2 y$ | $\Delta^3 y$ | $\Delta^4 y$ |
|:---:|:---:|:---:|:---:|:---:|:---:|
| **10** | **46** | | | | |
| | | **20** | | | |
| 20 | 66 | | **-5** | | |
| | | 15 | | **2** | |
| 30 | 81 | | -3 | | **-3** |
| | | 12 | | -1 | |
| 40 | 93 | | -4 | | |
| | | 8 | | | |
| 50 | 101 | | | | |

Leading differences:
$$
y_0 = 46, \quad \Delta y_0 = 20, \quad \Delta^2 y_0 = -5, \quad \Delta^3 y_0 = 2, \quad \Delta^4 y_0 = -3
$$

**Step 2: Formula substitution ($u = 0.5$):**
$$
y(15) = y_0 + u \Delta y_0 + \frac{u(u-1)}{2} \Delta^2 y_0 + \frac{u(u-1)(u-2)}{6} \Delta^3 y_0 + \frac{u(u-1)(u-2)(u-3)}{24} \Delta^4 y_0
$$
- Term 1: $46$
- Term 2: $0.5 \times 20 = 10$
- Term 3: $\frac{0.5(-0.5)}{2} \times (-5) = \frac{-0.25}{2} \times (-5) = +0.625$
- Term 4: $\frac{0.5(-0.5)(-1.5)}{6} \times 2 = \frac{0.375}{6} \times 2 = +0.125$
- Term 5: $\frac{0.5(-0.5)(-1.5)(-2.5)}{24} \times (-3) = \frac{-0.9375}{24} \times (-3) = +0.1172$

**Step 3: Total sum:**
$$
y(15) = 46 + 10 + 0.625 + 0.125 + 0.1172 = \mathbf{56.8672}
$$

---

## Problem 4: Lagrange's Interpolation Formula
**Problem:** Using Lagrange's interpolation formula, find the value of $y$ at $x = 10$ from the following data:
| $x$ | 5 | 6 | 9 | 11 |
|:---:|:---:|:---:|:---:|:---:|
| $y$ | 12 | 13 | 14 | 16 |

### Solution:
Here $x_0 = 5, y_0 = 12$; $x_1 = 6, y_1 = 13$; $x_2 = 9, y_2 = 14$; $x_3 = 11, y_3 = 16$.
Target $x = 10$.

Lagrange formula:
$$
\begin{aligned}
y(10) &= \frac{(10-6)(10-9)(10-11)}{(5-6)(5-9)(5-11)}(12) + \frac{(10-5)(10-9)(10-11)}{(6-5)(6-9)(6-11)}(13) \\
&\quad + \frac{(10-5)(10-6)(10-11)}{(9-5)(9-6)(9-11)}(14) + \frac{(10-5)(10-6)(10-9)}{(11-5)(11-6)(11-9)}(16)
\end{aligned}
$$

Evaluating terms:
1. Term 0: $\frac{(4)(1)(-1)}{(-1)(-4)(-6)}(12) = \frac{-4}{-24}(12) = \frac{1}{6}(12) = 2$
2. Term 1: $\frac{(5)(1)(-1)}{(1)(-3)(-5)}(13) = \frac{-5}{15}(13) = -\frac{1}{3}(13) = -4.3333$
3. Term 2: $\frac{(5)(4)(-1)}{(4)(3)(-2)}(14) = \frac{-20}{-24}(14) = \frac{5}{6}(14) = 11.6667$
4. Term 3: $\frac{(5)(4)(1)}{(6)(5)(2)}(16) = \frac{20}{60}(16) = \frac{1}{3}(16) = 5.3333$

Total:
$$
y(10) = 2 - 4.3333 + 11.6667 + 5.3333 = \mathbf{14.6667}
$$

---

## Problem 5: Trapezoidal and Simpson's Rules
**Problem:** Evaluate $\int_0^6 \frac{dx}{1 + x^2}$ by taking 6 equal subintervals ($h = 1$) using:
1. Trapezoidal Rule
2. Simpson's $\frac{1}{3}$ Rule
3. Simpson's $\frac{3}{8}$ Rule

### Solution:
**Step 1: Compute ordinate table:**
Interval $[0, 6]$ with $n = 6 \implies h = \frac{6 - 0}{6} = 1$.
Function: $y = f(x) = \frac{1}{1 + x^2}$.

| $i$ | $x_i$ | $y_i = \frac{1}{1 + x_i^2}$ | Value (approx) | Category |
|:---:|:---:|:---|:---:|:---:|
| 0 | 0 | $\frac{1}{1} = 1.0000$ | $1.0000$ | First ($y_0$) |
| 1 | 1 | $\frac{1}{2} = 0.5000$ | $0.5000$ | Odd, non-multiple of 3 |
| 2 | 2 | $\frac{1}{5} = 0.2000$ | $0.2000$ | Even, non-multiple of 3 |
| 3 | 3 | $\frac{1}{10} = 0.1000$ | $0.1000$ | Odd, multiple of 3 |
| 4 | 4 | $\frac{1}{17} = 0.0588$ | $0.0588$ | Even, non-multiple of 3 |
| 5 | 5 | $\frac{1}{26} = 0.0385$ | $0.0385$ | Odd, non-multiple of 3 |
| 6 | 6 | $\frac{1}{37} = 0.0270$ | $0.0270$ | Last ($y_6$) |

Sums:
- First + Last: $y_0 + y_6 = 1.0000 + 0.0270 = 1.0270$
- Sum of Odd ($y_1 + y_3 + y_5$): $0.5000 + 0.1000 + 0.0385 = 0.6385$
- Sum of Even ($y_2 + y_4$): $0.2000 + 0.0588 = 0.2588$
- Sum of all intermediate ($y_1 + \cdots + y_5$): $0.6385 + 0.2588 = 0.8973$
- Multiples of 3 ($y_3$): $0.1000$
- Non-multiples of 3 ($y_1 + y_2 + y_4 + y_5$): $0.5000 + 0.2000 + 0.0588 + 0.0385 = 0.7973$

**1. By Trapezoidal Rule:**
$$
I_T = \frac{h}{2} \left[ (y_0 + y_6) + 2(y_1 + y_2 + y_3 + y_4 + y_5) \right] = \frac{1}{2} [1.0270 + 2(0.8973)] = \frac{1}{2}[2.8216] = \mathbf{1.4108}
$$

**2. By Simpson's $\frac{1}{3}$ Rule:**
$$
I_{1/3} = \frac{h}{3} \left[ (y_0 + y_6) + 4(\text{Odd}) + 2(\text{Even}) \right] = \frac{1}{3} [1.0270 + 4(0.6385) + 2(0.2588)] = \frac{1}{3}[1.0270 + 2.5540 + 0.5176] = \frac{4.0986}{3} = \mathbf{1.3662}
$$

**3. By Simpson's $\frac{3}{8}$ Rule:**
$$
I_{3/8} = \frac{3h}{8} \left[ (y_0 + y_6) + 3(y_1 + y_2 + y_4 + y_5) + 2(y_3) \right] = \frac{3}{8}[1.0270 + 3(0.7973) + 2(0.1000)] = \frac{3}{8}[1.0270 + 2.3919 + 0.2000] = \frac{3}{8}[3.6189] = \mathbf{1.3571}
$$

*(Analytical exact value: $\arctan(6) - \arctan(0) \approx 1.4056$)*

---

## Problem 6: Runge-Kutta 4th Order Method
**Problem:** Apply RK-4 to find $y(0.1)$ given $\frac{dy}{dx} = x + y$, $y(0) = 1$ with step size $h = 0.1$.

### Solution:
Here $f(x, y) = x + y$, $x_0 = 0$, $y_0 = 1$, $h = 0.1$. Target $x_1 = 0.1$.

**Step 1: Compute $k_1$:**
$$
k_1 = h f(x_0, y_0) = 0.1(0 + 1) = 0.1000
$$

**Step 2: Compute $k_2$:**
$$
x_0 + \frac{h}{2} = 0 + 0.05 = 0.05, \quad y_0 + \frac{k_1}{2} = 1 + \frac{0.1}{2} = 1.05
$$
$$
k_2 = h f(0.05, 1.05) = 0.1(0.05 + 1.05) = 0.1(1.10) = 0.1100
$$

**Step 3: Compute $k_3$:**
$$
x_0 + \frac{h}{2} = 0.05, \quad y_0 + \frac{k_2}{2} = 1 + \frac{0.11}{2} = 1.055
$$
$$
k_3 = h f(0.05, 1.055) = 0.1(0.05 + 1.055) = 0.1(1.105) = 0.1105
$$

**Step 4: Compute $k_4$:**
$$
x_0 + h = 0 + 0.1 = 0.1, \quad y_0 + k_3 = 1 + 0.1105 = 1.1105
$$
$$
k_4 = h f(0.1, 1.1105) = 0.1(0.1 + 1.1105) = 0.1(1.2105) = 0.12105
$$

**Step 5: Compute final $y(0.1)$:**
$$
y(0.1) = y_0 + \frac{1}{6}(k_1 + 2k_2 + 2k_3 + k_4)
$$
$$
y(0.1) = 1 + \frac{1}{6}\left[ 0.1000 + 2(0.1100) + 2(0.1105) + 0.12105 \right]
$$
$$
y(0.1) = 1 + \frac{1}{6}\left[ 0.1000 + 0.2200 + 0.2210 + 0.12105 \right] = 1 + \frac{0.66205}{6} = 1 + 0.11034 = \mathbf{1.11034}
$$

*(Exact analytical solution: $y = 2e^x - x - 1 \implies 2e^{0.1} - 0.1 - 1 \approx 2(1.10517) - 1.1 = 1.11034$. The RK-4 result matches the exact solution to 5 decimal places!)*
