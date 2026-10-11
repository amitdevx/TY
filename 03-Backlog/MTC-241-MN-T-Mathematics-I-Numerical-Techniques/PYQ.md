---
title: Mathematics for Computer Science-I (Numerical Techniques) - Past Year Questions
tags: [pyq, mtc-241, numerical-techniques, exam, question-bank]
aliases: [Maths-1 PYQ, Numerical Techniques PYQ, MTC-241 Past Year Questions]
subject_code: MTC-241MN
semester: SY-Backlog
credits: 2
type: exam
created: 2026-10-11
updated: 2026-10-11
---

[[00-Dashboard/Home|Home]] | [[03-Backlog/Backlog-Dashboard|Backlog Dashboard]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Mathematics-I-Dashboard|Maths-I Dashboard]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Unit-1|Unit-1]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Unit-2|Unit-2]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Unit-3|Unit-3]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Unit-4|Unit-4]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Formula-Sheet|Formula Sheet]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Solved-Problems|Solved Problems]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Revision|Revision]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/PYQ|PYQ]]

# Past Year Questions & Model Exam Bank - MTC-241MN

> [!important] Exam Blueprint
> **Total Marks:** 35 / 50 (SPPU Pattern) | **Duration:** 2 Hours
> - **Section A:** Short Answer Questions (2 marks each) — Definitions, order of convergence, operator identities.
> - **Section B:** Long Answer / Numerical Questions (4 or 6 marks each) — Full numerical derivations and iterations.

---

## Section A: Short Answer Questions (2 Marks Each)

### Unit 1: Roots & Errors
1. **Q:** Define Absolute Error and Relative Error. Give an example.
   - **Answer Hint:** If $x$ is exact and $x^*$ is approximate, $E_a = |x - x^*|$ and $E_r = \frac{|x - x^*|}{|x|}$.
2. **Q:** State the condition of convergence for the Newton-Raphson method.
   - **Answer Hint:** $|f(x) \cdot f''(x)| < [f'(x)]^2$ in the interval containing the root.
3. **Q:** What is the order of convergence of the Newton-Raphson method and the Bisection method?
   - **Answer Hint:** Newton-Raphson has quadratic convergence ($p = 2$); Bisection has linear convergence ($p = 1$).
4. **Q:** Write down the iterative formula for the False Position (Regula-Falsi) method.
   - **Answer Hint:** $x_{n+1} = \frac{a_n f(b_n) - b_n f(a_n)}{f(b_n) - f(a_n)}$.

---

### Unit 2: Finite Differences & Interpolation
5. **Q:** Prove that $E = 1 + \Delta$ and $\nabla = 1 - E^{-1}$.
   - **Answer Hint:** $\Delta f(x) = f(x+h) - f(x) = (E - 1)f(x) \implies \Delta = E - 1$; $\nabla f(x) = f(x) - f(x-h) = (1 - E^{-1})f(x)$.
6. **Q:** Prove that $\Delta \nabla = \Delta - \nabla = \delta^2$.
   - **Answer Hint:** Expand in terms of $E$: $(E - 1)(1 - E^{-1}) = E - 2 + E^{-1} = \delta^2$.
7. **Q:** State the symmetry property of divided differences.
   - **Answer Hint:** Divided differences are symmetric functions of their arguments, i.e., $f[x_0, x_1] = f[x_1, x_0]$.
8. **Q:** When is Lagrange's interpolation formula preferred over Newton-Gregory forward interpolation?
   - **Answer Hint:** When the arguments ($x$ values) are unequally spaced.

---

### Unit 3: Numerical Integration
9. **Q:** State the condition on the number of subintervals $n$ for Simpson's $\frac{1}{3}$ rule and Simpson's $\frac{3}{8}$ rule.
   - **Answer Hint:** For Simpson's $\frac{1}{3}$ rule, $n$ must be **even**; for Simpson's $\frac{3}{8}$ rule, $n$ must be a **multiple of 3**.
10. **Q:** What is the degree of precision of the Trapezoidal rule and Simpson's $\frac{1}{3}$ rule?
    - **Answer Hint:** Trapezoidal rule is exact for polynomials of degree $\leq 1$; Simpson's $\frac{1}{3}$ rule is exact for degree $\leq 3$.
11. **Q:** Write the truncation error of the Trapezoidal rule.
    - **Answer Hint:** $E_T = -\frac{(b - a)h^2}{12} f''(\xi) = O(h^2)$.

---

### Unit 4: Numerical ODEs
12. **Q:** Write Euler's iteration formula for solving $\frac{dy}{dx} = f(x, y)$ with $y(x_0) = y_0$.
    - **Answer Hint:** $y_{n+1} = y_n + h f(x_n, y_n)$.
13. **Q:** State the global truncation error order of Euler's method and RK-4 method.
    - **Answer Hint:** Euler's method is $O(h)$ (first order); RK-4 is $O(h^4)$ (fourth order).
14. **Q:** What are the predictor and corrector equations in Euler's Modified method?
    - **Answer Hint:** Predictor: $y_{n+1}^{(0)} = y_n + h f(x_n, y_n)$; Corrector: $y_{n+1}^{(1)} = y_n + \frac{h}{2}[f(x_n, y_n) + f(x_{n+1}, y_{n+1}^{(0)})]$.

---

## Section B: Long Answer / Numerical Questions (4 or 6 Marks Each)

### Unit 1: Roots & Errors
1. **Q (4 Marks):** Find the real root of $x^3 - 4x - 9 = 0$ correct to 3 decimal places using the Newton-Raphson method taking $x_0 = 2.7$.
2. **Q (4 Marks):** Using the Bisection method, find a real root of $x^3 - x - 1 = 0$ lying between $1$ and $2$ perform 4 iterations.
3. **Q (4 Marks):** Find a real root of $x e^x - 3 = 0$ using the Regula-Falsi method correct to three decimal places.
4. **Q (6 Marks):** Prove that the Newton-Raphson method has a quadratic order of convergence ($p = 2$). Discuss any two conditions where the method fails.

---

### Unit 2: Finite Differences & Interpolation
5. **Q (4 Marks):** From the following table, find $y(1.4)$ using Newton's forward interpolation formula:
   | $x$ | 1.0 | 1.2 | 1.4 | 1.6 | 1.8 |
   |:---:|:---:|:---:|:---:|:---:|:---:|
   | $y$ | 0.0 | 0.128 | 0.544 | 1.296 | 2.432 |
6. **Q (4 Marks):** Given the data:
   | $x$ | 1 | 3 | 4 | 6 |
   |:---:|:---:|:---:|:---:|:---:|
   | $y$ | 4 | 12 | 19 | 39 |
   Find the interpolating polynomial and evaluate $y(5)$ using Newton's Divided Difference formula.
7. **Q (4 Marks):** Using Lagrange's interpolation formula, find the value of $y$ at $x = 2$ given:
   | $x$ | 0 | 1 | 3 | 4 |
   |:---:|:---:|:---:|:---:|:---:|
   | $y$ | -12 | 0 | 6 | 12 |
8. **Q (6 Marks):** Prove the operational relations:
   1. $E = e^{hD}$
   2. $\mu = \sqrt{1 + \frac{1}{4}\delta^2}$
   3. $\Delta - \nabla = \Delta \nabla$

---

### Unit 3: Numerical Integration
9. **Q (6 Marks):** State and derive the **General Quadrature Formula** for equidistant ordinates. From it, deduce **Simpson's $\frac{1}{3}$ Rule**.
10. **Q (4 Marks):** Evaluate $\int_0^1 \frac{dx}{1 + x}$ with $h = 0.25$ using:
    1. Trapezoidal Rule
    2. Simpson's $\frac{1}{3}$ Rule
    Hence estimate $\ln 2$.
11. **Q (6 Marks):** A river is 80 meters wide. The depth $d$ in meters at a distance $x$ meters from one bank is given by:
    | $x$ | 0 | 10 | 20 | 30 | 40 | 50 | 60 | 70 | 80 |
    |:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
    | $d$ | 0 | 4 | 7 | 9 | 12 | 15 | 14 | 8 | 3 |
    Find approximately the cross-sectional area of the river using Simpson's $\frac{1}{3}$ rule.

---

### Unit 4: Numerical ODEs
12. **Q (4 Marks):** Given $\frac{dy}{dx} = x - y^2$, $y(0) = 1$. Find $y(0.1)$ using Euler's Modified method with $h = 0.1$ (perform 2 corrector iterations).
13. **Q (6 Marks):** Using the Runge-Kutta 4th Order method, find $y(0.2)$ for the initial value problem:
    $$
    \frac{dy}{dx} = \frac{y - x}{y + x}, \quad y(0) = 1, \quad h = 0.2
    $$
14. **Q (4 Marks):** Solve $\frac{dy}{dx} = y - x$, $y(0) = 2$ at $x = 0.1$ and $x = 0.2$ using the Runge-Kutta 2nd Order method ($h = 0.1$).
