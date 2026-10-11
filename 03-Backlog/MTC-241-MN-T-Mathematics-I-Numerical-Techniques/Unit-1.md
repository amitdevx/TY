---
title: Unit 1 - Algebraic and Transcendental Equations
tags: [mathematics, mtc-241, unit-1, numerical-techniques, bisection, regula-falsi, newton-raphson, errors]
aliases: [Roots of Equations, Unit 1 Numerical Techniques, MTC-241 Unit 1]
unit: 1
hours: 6
subject_code: MTC-241MN
semester: SY-Backlog
credits: 2
created: 2026-10-11
updated: 2026-10-11
---

[[00-Dashboard/Home|Home]] | [[03-Backlog/Backlog-Dashboard|Backlog Dashboard]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Mathematics-I-Dashboard|Maths-I Dashboard]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Unit-1|Unit-1]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Unit-2|Unit-2]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Unit-3|Unit-3]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Unit-4|Unit-4]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Formula-Sheet|Formula Sheet]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Solved-Problems|Solved Problems]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Revision|Revision]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/PYQ|PYQ]]

# Unit 1 - Algebraic and Transcendental Equations

> [!important] Unit Overview
> **Hours:** 06 | **Exam Weightage:** ~20% (approx. 8–10 marks)
> **Topics:** Errors in Numerical Computation, Bisection Method, False Position (Regula-Falsi) Method, Newton-Raphson Method.

---

## Learning Objectives
By the end of this unit, you should be able to:
- [ ] Calculate Absolute, Relative, and Percentage errors with appropriate rounding.
- [ ] Understand the Intermediate Value Theorem for bracket intervals $[a, b]$.
- [ ] Implement and compute roots using the **Bisection Method**.
- [ ] Apply the **False Position (Regula-Falsi) Method** using linear interpolation chords.
- [ ] Derive and apply the **Newton-Raphson Method** and verify its quadratic convergence ($p = 2$).
- [ ] Identify the conditions for convergence and breakdown cases of Newton-Raphson.

---

## 1.1 Errors in Numerical Computation

In scientific computing, analytical exact solutions are rarely attainable. Numerical methods approximate exact solutions within a desired tolerance.

### Definitions and Classifications of Errors
1. **Inherent Errors (Input Errors):** Errors present in the statement of the physical problem itself due to inaccurate measurements or simplified assumptions.
2. **Truncation Errors:** Errors caused by replacing an infinite mathematical process with a finite approximation (e.g., truncating an infinite Taylor series expansion after a few terms).
3. **Round-off Errors:** Errors arising from computing hardware's inability to represent real numbers beyond fixed precision (finite floating-point representation).

### Quantitative Measures of Error
Let $x$ denote the true (exact) value, and $x^*$ denote the approximate value.

> [!note] Fundamental Error Formulas
> 1. **Absolute Error ($E_a$):**
>    $$
>    E_a = |x - x^*|
>    $$
> 2. **Relative Error ($E_r$):**
>    $$
>    E_r = \frac{|x - x^*|}{|x|} = \frac{E_a}{|x|}
>    $$
> 3. **Percentage Error ($E_p$):**
>    $$
>    E_p = E_r \times 100\% = \frac{|x - x^*|}{|x|} \times 100\%
>    $$

> [!example] Worked Example: Error Calculation
> **Problem:** An exact value is $x = \frac{1}{3} \approx 0.333333$, and an approximation is $x^* = 0.333$. Find $E_a$, $E_r$, and $E_p$.
> 
> **Solution:**
> - $E_a = \left|\frac{1}{3} - 0.333\right| = \left|\frac{1 - 0.999}{3}\right| = \frac{0.001}{3} \approx 0.000333$
> - $E_r = \frac{E_a}{|x|} = \frac{0.001 / 3}{1 / 3} = 0.001$
> - $E_p = 0.001 \times 100\% = 0.1\%$

---

## 1.2 Algebraic and Transcendental Equations

- **Algebraic Equation:** An equation of the form $f(x) = a_n x^n + a_{n-1} x^{n-1} + \cdots + a_1 x + a_0 = 0$, where $f(x)$ is purely polynomial in $x$ (e.g., $x^3 - 4x - 9 = 0$).
- **Transcendental Equation:** An equation containing non-algebraic functions such as trigonometric, exponential, or logarithmic terms (e.g., $x e^x - 1 = 0$, $x \log_{10} x - 1.2 = 0$, $\cos x - x = 0$).

### Intermediate Value Property (Bolzano's Theorem)
If $f(x)$ is continuous on the closed interval $[a, b]$, and $f(a) \cdot f(b) < 0$ (meaning $f(a)$ and $f(b)$ have opposite signs), then there exists at least one real root $\xi \in (a, b)$ such that $f(\xi) = 0$.

---

## 1.3 Bisection Method (Interval Halving)

The Bisection method is a bracketed, bracketing-based root-finding algorithm that repeatedly bisects an interval and selects a subinterval in which a root must lie.

```mermaid
graph TD
    Start["Given interval [a, b] with f(a)*f(b) < 0"] --> Mid["Compute midpoint m = (a + b)/2"]
    Mid --> Check{"f(m) == 0 or |b - a| < tolerance?"}
    Check -->|Yes| Done["Root found = m"]
    Check -->|No| Sign{"f(a) * f(m) < 0?"}
    Sign -->|Yes| Left["Root in [a, m] -> Set b = m"]
    Sign -->|No| Right["Root in [m, b] -> Set a = m"]
    Left --> Mid
    Right --> Mid
```

### Mathematical Formula
In the $n$-th iteration:
$$
x_n = \frac{a_n + b_n}{2}
$$

### Convergence Characteristics
- **Order of Convergence:** $p = 1$ (Linear convergence).
- **Rate of Error Reduction:** The interval width at step $n$ is:
  $$
  |b_n - a_n| = \frac{b - a}{2^n}
  $$
  To obtain an accuracy $\epsilon$, the minimum number of iterations $n$ required is:
  $$
  n \geq \frac{\ln(b - a) - \ln(\epsilon)}{\ln 2} = \frac{\log_{10}(b - a) - \log_{10}(\epsilon)}{\log_{10} 2}
  $$
- **Advantages:** Guaranteed to converge if $f(x)$ is continuous and $f(a)f(b) < 0$.
- **Disadvantages:** Very slow convergence rate compared to open methods.

---

## 1.4 False Position Method (Regula-Falsi)

The Regula-Falsi method replaces the straight midpoint halving with a straight secant line (chord) connecting points $(a, f(a))$ and $(b, f(b))$. The point where this chord intersects the $x$-axis is taken as the next approximation.

### Derivation of the Formula
The equation of the line joining $(a, f(a))$ and $(b, f(b))$ is:
$$
y - f(a) = \frac{f(b) - f(a)}{b - a}(x - a)
$$
Setting $y = 0$ to find the $x$-intercept:
$$
-f(a) = \frac{f(b) - f(a)}{b - a}(x - a)
$$
$$
x - a = -\frac{(b - a)f(a)}{f(b) - f(a)}
$$
$$
x = a - \frac{(b - a)f(a)}{f(b) - f(a)} = \frac{a f(b) - b f(a)}{f(b) - f(a)}
$$

> [!tip] Regula-Falsi Standard Formula
> $$
> x_{n+1} = \frac{a_n f(b_n) - b_n f(a_n)}{f(b_n) - f(a_n)}
> $$

### Convergence
- **Order of Convergence:** Approximately $p = 1$ (Linear, but faster in practice than bisection because it accounts for the magnitude of function values).
- Unlike bisection, one of the interval endpoints may remain fixed for multiple iterations if the curve has significant convexity.

---

## 1.5 Newton-Raphson Method

The Newton-Raphson method (also called the Newton method) is an open iterative method based on replacing the curve $y = f(x)$ locally with its tangent line at an estimate $x_n$.

### Derivation from Taylor Series Expansion
Let $x_0$ be an initial guess and $h$ be a small correction such that $x_0 + h$ is an exact root: $f(x_0 + h) = 0$.
Expanding $f(x_0 + h)$ in a Taylor series about $x_0$:
$$
f(x_0 + h) = f(x_0) + h f'(x_0) + \frac{h^2}{2!} f''(x_0) + \cdots = 0
$$
Neglecting terms of degree 2 and higher:
$$
f(x_0) + h f'(x_0) \approx 0 \implies h \approx -\frac{f(x_0)}{f'(x_0)}
$$
Thus, the improved approximation is:
$$
x_1 = x_0 + h = x_0 - \frac{f(x_0)}{f'(x_0)}
$$

> [!important] Newton-Raphson Iteration Formula
> In general, for $n = 0, 1, 2, \ldots$:
> $$
> x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}
> $$
> provided $f'(x_n) \neq 0$.

### Proof of Quadratic Convergence ($p = 2$)
Let $\alpha$ be the exact root so that $f(\alpha) = 0$.
Let $\epsilon_n = x_n - \alpha$ be the error in the $n$-th iteration, so $x_n = \alpha + \epsilon_n$.
Substituting into the formula:
$$
\epsilon_{n+1} + \alpha = \alpha + \epsilon_n - \frac{f(\alpha + \epsilon_n)}{f'(\alpha + \epsilon_n)}
$$
$$
\epsilon_{n+1} = \epsilon_n - \frac{f(\alpha) + \epsilon_n f'(\alpha) + \frac{\epsilon_n^2}{2!} f''(\alpha) + O(\epsilon_n^3)}{f'(\alpha) + \epsilon_n f''(\alpha) + O(\epsilon_n^2)}
$$
Since $f(\alpha) = 0$:
$$
\epsilon_{n+1} = \epsilon_n - \frac{\epsilon_n f'(\alpha) + \frac{\epsilon_n^2}{2} f''(\alpha)}{f'(\alpha) \left[ 1 + \epsilon_n \frac{f''(\alpha)}{f'(\alpha)} \right]}
$$
Using the binomial expansion $(1 + z)^{-1} \approx 1 - z$:
$$
\epsilon_{n+1} \approx \epsilon_n - \left( \epsilon_n + \frac{\epsilon_n^2}{2} \frac{f''(\alpha)}{f'(\alpha)} \right) \left( 1 - \epsilon_n \frac{f''(\alpha)}{f'(\alpha)} \right)
$$
$$
\epsilon_{n+1} \approx \epsilon_n - \left[ \epsilon_n - \epsilon_n^2 \frac{f''(\alpha)}{f'(\alpha)} + \frac{\epsilon_n^2}{2} \frac{f''(\alpha)}{f'(\alpha)} \right] = \frac{f''(\alpha)}{2 f'(\alpha)} \epsilon_n^2
$$
$$
\epsilon_{n+1} = C \cdot \epsilon_n^2 \quad \text{where} \quad C = \frac{f''(\alpha)}{2 f'(\alpha)}
$$
This establishes that **Newton-Raphson has quadratic convergence (Order 2)**. The number of correct decimal places roughly doubles at each iteration!

### Condition for Convergence
The iteration scheme $x_{n+1} = \phi(x_n)$ converges if $|\phi'(x)| < 1$ in the vicinity of the root.
Here:
$$
\phi(x) = x - \frac{f(x)}{f'(x)} \implies \phi'(x) = 1 - \frac{[f'(x)]^2 - f(x)f''(x)}{[f'(x)]^2} = \frac{f(x) f''(x)}{[f'(x)]^2}
$$
Therefore, the condition of convergence is:
$$
\left| \frac{f(x) f''(x)}{[f'(x)]^2} \right| < 1 \iff |f(x) f''(x)| < [f'(x)]^2
$$

### Breakdown Cases of Newton-Raphson
1. **Stationary Point ($f'(x_n) = 0$):** Tangent is parallel to the $x$-axis, division by zero occurs.
2. **Cycle / Oscillation:** If the iterations bounce between two values without converging.
3. **Inflection Points:** When $f''(x) = 0$ near root, method may overshoot and diverge.

---

## 1.6 Comparison Summary Table

| Parameter | Bisection Method | Regula-Falsi Method | Newton-Raphson Method |
|:---|:---|:---|:---|
| **Type** | Bracketing (Closed) | Bracketing (Closed) | Open Method |
| **Number of Guesses** | Two ($a, b$ with $f(a)f(b)<0$) | Two ($a, b$ with $f(a)f(b)<0$) | One ($x_0$ close to root) |
| **Derivative Needed?** | No | No | Yes ($f'(x)$ required) |
| **Formula** | $x = \frac{a+b}{2}$ | $x = \frac{a f(b) - b f(a)}{f(b) - f(a)}$ | $x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}$ |
| **Order of Convergence** | $1$ (Linear) | $1$ (Linear) | $2$ (Quadratic) |
| **Convergence Guarantee** | Always converges | Always converges | Fast, but can diverge |
| **Computational Effort** | 1 evaluation/step | 1 evaluation/step | 2 evaluations ($f, f'$)/step |
