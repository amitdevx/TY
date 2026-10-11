---
title: Unit 4 - Numerical Solution of Ordinary Differential Equations
tags: [mathematics, mtc-241, unit-4, numerical-techniques, ode, euler-method, modified-euler, runge-kutta, rk4]
aliases: [Numerical ODE, Initial Value Problems, Runge-Kutta Methods, MTC-241 Unit 4]
unit: 4
hours: 8
subject_code: MTC-241MN
semester: SY-Backlog
credits: 2
created: 2026-10-11
updated: 2026-10-11
---

[[00-Dashboard/Home|Home]] | [[03-Backlog/Backlog-Dashboard|Backlog Dashboard]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Mathematics-I-Dashboard|Maths-I Dashboard]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Unit-1|Unit-1]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Unit-2|Unit-2]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Unit-3|Unit-3]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Unit-4|Unit-4]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Formula-Sheet|Formula Sheet]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Solved-Problems|Solved Problems]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Revision|Revision]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/PYQ|PYQ]]

# Unit 4 - Numerical Solution of Ordinary Differential Equations

> [!important] Unit Overview
> **Hours:** 08 | **Exam Weightage:** ~25% (approx. 10–12 marks)
> **Topics:** Initial Value Problems, Euler's Method, Euler's Modified Method (Predictor-Corrector), Runge-Kutta Second Order Method (RK-2), Runge-Kutta Fourth Order Method (RK-4).

---

## Learning Objectives
By the end of this unit, you should be able to:
- [ ] Formulate first-order initial value problems (IVP): $\frac{dy}{dx} = f(x, y)$ with $y(x_0) = y_0$.
- [ ] Apply **Euler's Method** and analyze its step truncation error.
- [ ] Apply **Euler's Modified Method** using the predictor-corrector iterative scheme.
- [ ] Apply the **Runge-Kutta 2nd Order Method (RK-2)**.
- [ ] Implement the **Runge-Kutta 4th Order Method (RK-4)** and compute intermediate slopes $k_1, k_2, k_3, k_4$.
- [ ] Compare accuracy, order of convergence, and computational cost across differential equation solvers.

---

## 4.1 Initial Value Problems (IVPs)

We consider first-order ordinary differential equations of the form:
$$
\frac{dy}{dx} = f(x, y), \quad \text{subject to } y(x_0) = y_0
$$
where $y(x)$ is to be evaluated at discrete equidistant points $x_n = x_0 + n h$ ($n = 1, 2, \ldots$), and $h$ is the step size.

---

## 4.2 Euler's Method

Euler's method is the simplest single-step numerical method for solving IVPs.

### Derivation from Taylor Series
Expanding $y(x_n + h)$ in a Taylor series about $x_n$:
$$
y(x_n + h) = y(x_n) + h y'(x_n) + \frac{h^2}{2!} y''(x_n) + \cdots
$$
Since $y'(x_n) = f(x_n, y_n)$, truncating after the first derivative term gives:

> [!important] Euler's Iteration Formula
> $$
> y_{n+1} = y_n + h f(x_n, y_n)
> $$
> for $n = 0, 1, 2, \ldots$

### Geometric Interpretation
At $(x_n, y_n)$, the slope of the solution curve is $f(x_n, y_n)$. Euler's method moves along the tangent line for a distance $h$ in the $x$-direction to reach the next approximate point $(x_{n+1}, y_{n+1})$.

### Error Analysis
- **Local Truncation Error:** The omitted term is $\frac{h^2}{2} y''(\xi) = O(h^2)$.
- **Global Truncation Error:** Accumulated over $N = \frac{b - a}{h}$ steps: $N \times O(h^2) = O(h)$ (First-order method).
- **Limitation:** Requires an extremely small step size $h$ to achieve reasonable accuracy, which dramatically increases cumulative round-off error.

---

## 4.3 Euler's Modified Method (Heun's Method)

Euler's Modified method improves upon standard Euler's method by approximating the average slope across the interval $[x_n, x_{n+1}]$ using the trapezoidal formula.

### Derivation
Integrating $y' = f(x, y)$ over $[x_n, x_{n+1}]$:
$$
y_{n+1} - y_n = \int_{x_n}^{x_{n+1}} f(x, y) \, dx
$$
Approximating the integral with the trapezoidal rule:
$$
y_{n+1} = y_n + \frac{h}{2} \left[ f(x_n, y_n) + f(x_{n+1}, y_{n+1}) \right]
$$
Since $y_{n+1}$ appears on both sides (implicit equation), we use an iterative **Predictor-Corrector** scheme:

> [!important] Euler's Modified Predictor-Corrector Algorithm
> 1. **Predictor Step (Euler's Initial Estimate):**
>    $$
>    y_{n+1}^{(0)} = y_n + h f(x_n, y_n)
>    $$
> 2. **Corrector Step (Successive Refinements):**
>    $$
>    y_{n+1}^{(k+1)} = y_n + \frac{h}{2} \left[ f(x_n, y_n) + f\left(x_{n+1}, y_{n+1}^{(k)}\right) \right], \quad k = 0, 1, 2, \ldots
>    $$
>    Repeat corrector until $|y_{n+1}^{(k+1)} - y_{n+1}^{(k)}| < \text{tolerance}$.

### Properties
- **Order of Accuracy:** Local error $O(h^3)$, Global error $O(h^2)$ (Second-order method).
- Significantly more accurate and stable than simple Euler's method.

---

## 4.4 Runge-Kutta Methods

Runge-Kutta (RK) methods are an important class of single-step explicit methods that achieve high-order accuracy of Taylor series expansions without requiring explicit analytical evaluations of higher derivatives of $f(x, y)$.

### Runge-Kutta Second Order Method (RK-2)
The second-order Runge-Kutta formula calculates slopes at two points:

> [!important] RK-2 Algorithm & Formulas
> For step from $x_n$ to $x_{n+1} = x_n + h$:
> $$
> \begin{aligned}
> k_1 &= h f(x_n, y_n) \\
> k_2 &= h f(x_n + h, y_n + k_1) \\
> y_{n+1} &= y_n + \frac{1}{2}(k_1 + k_2)
> \end{aligned}
> $$
- **Accuracy:** Second order, $O(h^2)$. Matches the Taylor series up to $h^2$ terms.

---

### Runge-Kutta Fourth Order Method (RK-4)
The RK-4 method is the industry-standard "workhorse" of numerical ODE solving due to its exceptional balance of high accuracy and numerical stability.

### The Algorithm (Without Proof)
To compute $y_{n+1}$ from $(x_n, y_n)$:

> [!important] Runge-Kutta 4th Order Formulas
> Compute four intermediate increments:
> $$
> \begin{aligned}
> k_1 &= h f(x_n, y_n) \\
> k_2 &= h f\left(x_n + \frac{h}{2}, \; y_n + \frac{k_1}{2}\right) \\
> k_3 &= h f\left(x_n + \frac{h}{2}, \; y_n + \frac{k_2}{2}\right) \\
> k_4 &= h f(x_n + h, \; y_n + k_3)
> \end{aligned}
> $$
> Then update the solution:
> $$
> y_{n+1} = y_n + \frac{1}{6}(k_1 + 2k_2 + 2k_3 + k_4)
> $$

### Physical / Geometric Interpretation of $k_1, k_2, k_3, k_4$
1. $k_1$ is the increment based on the slope at the **beginning** of the interval ($x_n$).
2. $k_2$ is the increment based on the estimated slope at the **midpoint** ($x_n + \frac{h}{2}$), using slope $k_1$.
3. $k_3$ is an improved increment based on the slope at the **midpoint**, using slope $k_2$.
4. $k_4$ is the increment based on the estimated slope at the **end** of the interval ($x_n + h$), using slope $k_3$.
5. The final increment is a weighted average following Simpson's rule:
   $$
   \Delta y = \frac{k_1 + 2k_2 + 2k_3 + k_4}{6}
   $$

### Properties of RK-4
- **Order of Accuracy:** Global truncation error is $O(h^4)$.
- **Self-Starting:** Needs only the initial point $(x_0, y_0)$; does not require multi-step prior history.
- **No Derivatives:** Evaluates only the function $f(x, y)$ four times per step.

---

## 4.5 Comparative Summary of ODE Solvers

| Method | Evaluations of $f$ per step | Local Truncation Error | Global Error Order | Self-Starting? | Recommended Use |
|:---|:---:|:---:|:---:|:---:|:---|
| **Euler's Method** | 1 | $O(h^2)$ | $O(h)$ | Yes | Conceptual learning only |
| **Euler's Modified** | $1 + \text{iterations}$ | $O(h^3)$ | $O(h^2)$ | Yes | Simple manual computations |
| **Runge-Kutta 2nd (RK-2)** | 2 | $O(h^3)$ | $O(h^2)$ | Yes | Moderate precision tasks |
| **Runge-Kutta 4th (RK-4)** | 4 | $O(h^5)$ | $O(h^4)$ | Yes | **Standard practical benchmark** |
