---
title: Mathematics for Computer Science-I (Numerical Techniques) - Formula Sheet
tags: [formulas, mtc-241, numerical-techniques, quick-reference, revision]
aliases: [Maths-1 Formula Sheet, Numerical Techniques Formulas, MTC-241 Formulas]
subject_code: MTC-241MN
semester: SY-Backlog
credits: 2
type: formula-sheet
created: 2026-10-11
updated: 2026-10-11
---

[[00-Dashboard/Home|Home]] | [[03-Backlog/Backlog-Dashboard|Backlog Dashboard]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Mathematics-I-Dashboard|Maths-I Dashboard]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Unit-1|Unit-1]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Unit-2|Unit-2]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Unit-3|Unit-3]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Unit-4|Unit-4]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Formula-Sheet|Formula Sheet]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Solved-Problems|Solved Problems]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Revision|Revision]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/PYQ|PYQ]]

# MTC-241MN Numerical Techniques - Comprehensive Formula Sheet

> [!tip] Quick Revision Guide
> Keep this note pinned during revision. Every formula required for the SPPU examination is compiled here with conditions, parameter constraints, and error orders.

---

## 1. Errors and Root-Finding

### 1.1 Error Formulas
- **Absolute Error:**
  $$
  E_a = |x - x^*|
  $$
- **Relative Error:**
  $$
  E_r = \frac{|x - x^*|}{|x|}
  $$
- **Percentage Error:**
  $$
  E_p = E_r \times 100\% = \frac{|x - x^*|}{|x|} \times 100\%
  $$

### 1.2 Root-Finding Algorithms

| Method | Iteration Formula | Conditions / Constraints | Order of Convergence |
|:---|:---|:---|:---:|
| **Bisection Method** | $x_n = \frac{a_n + b_n}{2}$ | $f(a) \cdot f(b) < 0$ | $p = 1$ (Linear) |
| **False Position (Regula-Falsi)** | $x_{n+1} = \frac{a_n f(b_n) - b_n f(a_n)}{f(b_n) - f(a_n)}$ | $f(a) \cdot f(b) < 0$ | $p = 1$ |
| **Newton-Raphson Method** | $x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}$ | $f'(x_n) \neq 0$ <br> Convergence criterion: $\|f(x)f''(x)\| < [f'(x)]^2$ | $p = 2$ (Quadratic) |

---

## 2. Calculus of Finite Differences & Interpolation

### 2.1 Basic Difference Operators
- **Forward Difference:** $\Delta y_0 = y_1 - y_0$, $\Delta^2 y_0 = y_2 - 2y_1 + y_0$
- **Backward Difference:** $\nabla y_1 = y_1 - y_0$, $\nabla^2 y_2 = y_2 - 2y_1 + y_0$
- **Central Difference:** $\delta y_{1/2} = y_1 - y_0 = E^{1/2} - E^{-1/2}$
- **Shift Operator:** $E y_n = y_{n+1}$, $E^k y_n = y_{n+k}$
- **Averaging Operator:** $\mu = \frac{1}{2}(E^{1/2} + E^{-1/2})$
- **Differential Operator:** $D = \frac{d}{dx}$

### 2.2 Operator Interrelations
- $E = 1 + \Delta \iff \Delta = E - 1$
- $\nabla = 1 - E^{-1} = \frac{\Delta}{E} = \Delta E^{-1}$
- $\delta = E^{1/2} - E^{-1/2}$
- $\mu = \frac{1}{2}(E^{1/2} + E^{-1/2})$
- $E = e^{hD} \implies hD = \ln E = \ln(1 + \Delta) = -\ln(1 - \nabla)$
- $\Delta \nabla = \nabla \Delta = \Delta - \nabla = \delta^2$
- $\mu^2 = 1 + \frac{1}{4}\delta^2$

---

### 2.3 Interpolation Formulas

#### Newton-Gregory Forward Interpolation Formula
*Condition: Equal intervals $h$, target $x$ near the top of the table.*
$$
y(x) = y_0 + u \Delta y_0 + \frac{u(u-1)}{2!} \Delta^2 y_0 + \frac{u(u-1)(u-2)}{3!} \Delta^3 y_0 + \cdots
$$
where:
$$
u = \frac{x - x_0}{h}
$$

#### Newton-Gregory Backward Interpolation Formula
*Condition: Equal intervals $h$, target $x$ near the bottom of the table.*
$$
y(x) = y_n + v \nabla y_n + \frac{v(v+1)}{2!} \nabla^2 y_n + \frac{v(v+1)(v+2)}{3!} \nabla^3 y_n + \cdots
$$
where:
$$
v = \frac{x - x_n}{h}
$$

#### Lagrange's Interpolation Formula
*Condition: Applicable for both unequal and equal intervals.*
$$
y(x) = \sum_{i=0}^n y_i \prod_{\substack{j=0 \\ j \neq i}}^n \frac{x - x_j}{x_i - x_j}
$$

#### Divided Differences
- $f[x_0, x_1] = \frac{f(x_1) - f(x_0)}{x_1 - x_0}$
- $f[x_0, x_1, x_2] = \frac{f[x_1, x_2] - f[x_0, x_1]}{x_2 - x_0}$

#### Newton's Divided Difference Formula
$$
f(x) = f(x_0) + (x - x_0)f[x_0, x_1] + (x - x_0)(x - x_1)f[x_0, x_1, x_2] + \cdots
$$

---

## 3. Numerical Integration (Quadrature)

Let interval $[a, b]$ be divided into $n$ equal parts of width $h = \frac{b - a}{n}$.

### 3.1 General Quadrature Formula
$$
I = \int_{x_0}^{x_0+nh} y \, dx = h \left[ n y_0 + \frac{n^2}{2}\Delta y_0 + \left(\frac{n^3}{3} - \frac{n^2}{2}\right)\frac{\Delta^2 y_0}{2!} + \left(\frac{n^4}{4} - n^3 + n^2\right)\frac{\Delta^3 y_0}{3!} + \cdots \right]
$$

### 3.2 Integration Rules Summary

| Rule | Subinterval Constraint ($n$) | Formula | Truncation Error | Exact For |
|:---|:---:|:---|:---:|:---:|
| **Trapezoidal Rule** | Any integer $n \geq 1$ | $\frac{h}{2} \left[ (y_0 + y_n) + 2 \sum_{i=1}^{n-1} y_i \right]$ | $-\frac{(b-a)h^2}{12} y''(\xi) = O(h^2)$ | Degree $\leq 1$ |
| **Simpson's $\frac{1}{3}$ Rule** | **$n$ must be EVEN** | $\frac{h}{3} \left[ (y_0 + y_n) + 4 \sum y_{\text{odd}} + 2 \sum y_{\text{even}} \right]$ | $-\frac{(b-a)h^4}{180} y^{(4)}(\xi) = O(h^4)$ | Degree $\leq 3$ |
| **Simpson's $\frac{3}{8}$ Rule** | **$n$ must be MULTIPLE OF 3** | $\frac{3h}{8} \left[ (y_0 + y_n) + 3 \sum y_{\text{non-mult of 3}} + 2 \sum y_{\text{mult of 3}} \right]$ | $-\frac{3(b-a)h^4}{80} y^{(4)}(\xi) = O(h^4)$ | Degree $\leq 3$ |

---

## 4. Numerical Ordinary Differential Equations (ODEs)

Initial Value Problem: $\frac{dy}{dx} = f(x, y)$ with $y(x_0) = y_0$, step size $h$.

### 4.1 Euler's Method
$$
y_{n+1} = y_n + h f(x_n, y_n)
$$
- **Global Error:** $O(h)$ (Order 1)

### 4.2 Euler's Modified Method (Heun's Predictor-Corrector)
- **Predictor:**
  $$
  y_{n+1}^{(0)} = y_n + h f(x_n, y_n)
  $$
- **Corrector:**
  $$
  y_{n+1}^{(k+1)} = y_n + \frac{h}{2} \left[ f(x_n, y_n) + f\left(x_{n+1}, y_{n+1}^{(k)}\right) \right]
  $$
- **Global Error:** $O(h^2)$ (Order 2)

### 4.3 Runge-Kutta 2nd Order Method (RK-2)
$$
\begin{aligned}
k_1 &= h f(x_n, y_n) \\
k_2 &= h f(x_n + h, y_n + k_1) \\
y_{n+1} &= y_n + \frac{1}{2}(k_1 + k_2)
\end{aligned}
$$
- **Global Error:** $O(h^2)$ (Order 2)

### 4.4 Runge-Kutta 4th Order Method (RK-4)
$$
\begin{aligned}
k_1 &= h f(x_n, y_n) \\
k_2 &= h f\left(x_n + \frac{h}{2}, \; y_n + \frac{k_1}{2}\right) \\
k_3 &= h f\left(x_n + \frac{h}{2}, \; y_n + \frac{k_2}{2}\right) \\
k_4 &= h f(x_n + h, \; y_n + k_3) \\
y_{n+1} &= y_n + \frac{1}{6}(k_1 + 2k_2 + 2k_3 + k_4)
\end{aligned}
$$
- **Global Error:** $O(h^4)$ (Order 4)
