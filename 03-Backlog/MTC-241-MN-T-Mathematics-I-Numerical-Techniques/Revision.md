---
title: Mathematics for Computer Science-I (Numerical Techniques) - Revision Notes
tags: [revision, mtc-241, numerical-techniques, exam-prep, quick-reference]
aliases: [Maths-1 Revision, Numerical Techniques Revision, MTC-241 Revision]
subject_code: MTC-241MN
semester: SY-Backlog
credits: 2
type: revision
created: 2026-10-11
updated: 2026-10-11
---

[[00-Dashboard/Home|Home]] | [[03-Backlog/Backlog-Dashboard|Backlog Dashboard]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Mathematics-I-Dashboard|Maths-I Dashboard]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Unit-1|Unit-1]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Unit-2|Unit-2]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Unit-3|Unit-3]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Unit-4|Unit-4]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Formula-Sheet|Formula Sheet]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Solved-Problems|Solved Problems]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Revision|Revision]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/PYQ|PYQ]]

# MTC-241MN Numerical Techniques - Lightning Revision Notes

> [!important] Exam Day High-Yield Cram Sheet
> Read this note 2 hours before the exam to lock in all formulas, operator identities, convergence orders, and common trap alerts.

---

## ⚡ UNIT 1 LIGHTNING RECAP: Roots & Errors

### Core Concepts in 3 Lines
1. **Errors:** Absolute $E_a = |x - x^*|$, Relative $E_r = \frac{E_a}{|x|}$, Percentage $E_p = E_r \times 100\%$.
2. **Bisection & Regula-Falsi:** Both require $f(a) \cdot f(b) < 0$. Bisection cuts the interval in half ($x = \frac{a+b}{2}$); Regula-Falsi draws a straight line chord ($x = \frac{af(b) - bf(a)}{f(b) - f(a)}$).
3. **Newton-Raphson:** $x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}$ with **quadratic convergence ($p = 2$)**, provided $f'(x) \neq 0$ and $|f(x)f''(x)| < [f'(x)]^2$.

### Common Traps & Exam Pitfalls
- ⚠️ **Radian vs Degree Mode:** In transcendental equations containing trigonometric terms (like $\cos x - x = 0$ or $\sin x = x - 1$), **always switch your calculator to RADIAN mode!** Using degree mode will give 0 marks.
- ⚠️ **Newton-Raphson Division by Zero:** If $f'(x_n) = 0$, the tangent is horizontal and does not intersect the $x$-axis; choose an alternative starting point.
- ⚠️ **Bisection Sign Update:** Remember to replace the endpoint that has the *same* sign as $f(x_n)$, keeping the root strictly bracketed between opposite signs.

---

## ⚡ UNIT 2 LIGHTNING RECAP: Finite Differences & Interpolation

### Core Operator Identities
- $\Delta = E - 1 \iff E = 1 + \Delta$
- $\nabla = 1 - E^{-1} = \frac{\Delta}{E}$
- $\delta = E^{1/2} - E^{-1/2}$
- $\mu = \frac{1}{2}(E^{1/2} + E^{-1/2})$
- $E = e^{hD} \iff hD = \ln(1 + \Delta)$
- **Key Identity:** $\Delta \nabla = \nabla \Delta = \Delta - \nabla = \delta^2$

### When to Use Which Formula?
- **Newton-Gregory Forward:** Equal $h$, target $x$ near top. Parameter $u = \frac{x - x_0}{h}$.
  $$
  y = y_0 + u\Delta y_0 + \frac{u(u-1)}{2!}\Delta^2 y_0 + \cdots
  $$
- **Newton-Gregory Backward:** Equal $h$, target $x$ near bottom. Parameter $v = \frac{x - x_n}{h}$.
  $$
  y = y_n + v\nabla y_n + \frac{v(v+1)}{2!}\nabla^2 y_n + \cdots
  $$
- **Lagrange's Formula:** Unequal intervals. No difference table needed.
- **Newton's Divided Difference:** Unequal intervals with polynomial construction.

---

## ⚡ UNIT 3 LIGHTNING RECAP: Numerical Integration

### Quadrature Selection Matrix

| Rule | Value of $n$ | Required Number of Subintervals ($n$) | Formula Multiplier | Interior Ordinates Pattern | Error Order |
|:---|:---:|:---:|:---:|:---|:---:|
| **Trapezoidal** | 1 | Any integer ($n \geq 1$) | $\frac{h}{2}$ | $2 \times (\text{all middle ordinates})$ | $O(h^2)$ |
| **Simpson's $\frac{1}{3}$** | 2 | **Must be EVEN** | $\frac{h}{3}$ | $4 \times (\text{odd}) + 2 \times (\text{even})$ | $O(h^4)$ |
| **Simpson's $\frac{3}{8}$** | 3 | **Must be MULTIPLE OF 3** | $\frac{3h}{8}$ | $3 \times (\text{non-multiples}) + 2 \times (\text{multiples of 3})$ | $O(h^4)$ |

### Critical Exam Checkpoints
- ⚠️ **Number of Subintervals vs Number of Points:**
  - $n$ subintervals means $n + 1$ data points (ordinates $y_0, y_1, \ldots, y_n$).
  - For Simpson's $\frac{1}{3}$ rule, $n$ must be even (so number of points is odd: 3, 5, 7, 9, etc.).
  - If a problem specifies 7 ordinates, then $n = 6$ (which is both even and a multiple of 3, meaning BOTH Simpson rules are applicable!).

---

## ⚡ UNIT 4 LIGHTNING RECAP: Numerical ODEs

### Comparison & Workflow
- **Euler:**
  $$
  y_{n+1} = y_n + h f(x_n, y_n) \quad [\text{Error } O(h)]
  $$
- **Euler Modified (Predictor-Corrector):**
  $$
  y_{n+1}^{(0)} = y_n + h f(x_n, y_n) \implies y_{n+1} = y_n + \frac{h}{2}[f(x_n, y_n) + f(x_{n+1}, y_{n+1}^{(0)})] \quad [\text{Error } O(h^2)]
  $$
- **Runge-Kutta 2nd Order:**
  $$
  k_1 = h f(x_n, y_n), \quad k_2 = h f(x_n + h, y_n + k_1), \quad y_{n+1} = y_n + \frac{1}{2}(k_1 + k_2)
  $$
- **Runge-Kutta 4th Order:**
  $$
  \begin{aligned}
  k_1 &= h f(x_n, y_n) \\
  k_2 &= h f\left(x_n + \frac{h}{2}, y_n + \frac{k_1}{2}\right) \\
  k_3 &= h f\left(x_n + \frac{h}{2}, y_n + \frac{k_2}{2}\right) \\
  k_4 &= h f(x_n + h, y_n + k_3) \\
  y_{n+1} &= y_n + \frac{1}{6}(k_1 + 2k_2 + 2k_3 + k_4) \quad [\text{Error } O(h^4)]
  \end{aligned}
  $$

> [!tip] Memory Trick for RK-4 Weights
> The slopes are weighted as **1 : 2 : 2 : 1** and divided by **6**:
> $$
> \frac{1 + 2 + 2 + 1}{6} = \frac{6}{6} = 1
> $$
> Exactly matches Simpson's rule weighting!
