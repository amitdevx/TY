---
title: Unit 3 - Numerical Integration
tags: [mathematics, mtc-241, unit-3, numerical-techniques, numerical-integration, trapezoidal-rule, simpson-rule, quadrature]
aliases: [Numerical Integration, Quadrature, MTC-241 Unit 3]
unit: 3
hours: 6
subject_code: MTC-241MN
semester: SY-Backlog
credits: 2
created: 2026-10-11
updated: 2026-10-11
---

[[00-Dashboard/Home|Home]] | [[03-Backlog/Backlog-Dashboard|Backlog Dashboard]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Mathematics-I-Dashboard|Maths-I Dashboard]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Unit-1|Unit-1]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Unit-2|Unit-2]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Unit-3|Unit-3]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Unit-4|Unit-4]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Formula-Sheet|Formula Sheet]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Solved-Problems|Solved Problems]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Revision|Revision]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/PYQ|PYQ]]

# Unit 3 - Numerical Integration

> [!important] Unit Overview
> **Hours:** 06 | **Exam Weightage:** ~20% (approx. 8–10 marks)
> **Topics:** General Quadrature Formula (Derivation), Trapezoidal Rule, Simpson's $\frac{1}{3}$ Rule, Simpson's $\frac{3}{8}$ Rule.

---

## Learning Objectives
By the end of this unit, you should be able to:
- [ ] Derive the **General Quadrature Formula** by integrating Newton's forward difference interpolating polynomial.
- [ ] Deduce the **Trapezoidal Rule** ($n = 1$) and understand its geometric meaning and truncation error $O(h^2)$.
- [ ] Deduce **Simpson's $\frac{1}{3}$ Rule** ($n = 2$) and remember that the number of intervals must be **even**.
- [ ] Deduce **Simpson's $\frac{3}{8}$ Rule** ($n = 3$) and remember that the number of intervals must be a **multiple of 3**.
- [ ] Compute definite integrals numerically and analyze errors and interval selection.

---

## 3.1 General Quadrature Formula

Numerical integration (numerical quadrature) evaluates the definite integral:
$$
I = \int_a^b f(x) \, dx
$$
when the integrand $f(x)$ is known only at discrete points or cannot be integrated analytically.

Let the interval $[a, b]$ be divided into $n$ equal subintervals of width $h = \frac{b - a}{n}$, with division points:
$$
x_0 = a, \quad x_1 = x_0 + h, \quad x_2 = x_0 + 2h, \quad \ldots, \quad x_n = x_0 + nh = b
$$
Let $y_i = f(x_i)$.

### Derivation
Using Newton's Gregory Forward Interpolation formula with $x = x_0 + uh$, where $dx = h \, du$:
$$
y(x) = y_0 + u \Delta y_0 + \frac{u(u-1)}{2!} \Delta^2 y_0 + \frac{u(u-1)(u-2)}{3!} \Delta^3 y_0 + \cdots
$$
Integrating from $x_0$ to $x_n = x_0 + nh$ (where $u$ ranges from $0$ to $n$):
$$
I = \int_{x_0}^{x_0+nh} y \, dx = h \int_0^n \left[ y_0 + u \Delta y_0 + \frac{u^2 - u}{2} \Delta^2 y_0 + \frac{u^3 - 3u^2 + 2u}{6} \Delta^3 y_0 + \cdots \right] du
$$
Evaluating the term-by-term integrals:
- $\int_0^n du = n$
- $\int_0^n u \, du = \left[ \frac{u^2}{2} \right]_0^n = \frac{n^2}{2}$
- $\int_0^n (u^2 - u) \, du = \left[ \frac{u^3}{3} - \frac{u^2}{2} \right]_0^n = \frac{n^3}{3} - \frac{n^2}{2}$
- $\int_0^n (u^3 - 3u^2 + 2u) \, du = \left[ \frac{u^4}{4} - u^3 + u^2 \right]_0^n = \frac{n^4}{4} - n^3 + n^2$

> [!important] General Quadrature Formula
> $$
> \int_{x_0}^{x_0+nh} y \, dx = h \left[ n y_0 + \frac{n^2}{2}\Delta y_0 + \left(\frac{n^3}{3} - \frac{n^2}{2}\right)\frac{\Delta^2 y_0}{2!} + \left(\frac{n^4}{4} - n^3 + n^2\right)\frac{\Delta^3 y_0}{3!} + \cdots \right]
> $$

All standard Newton-Cotes closed quadrature rules are obtained directly by setting specific values for $n$.

---

## 3.2 Trapezoidal Rule

### Deduction from General Quadrature
Substitute $n = 1$ in the General Quadrature formula and neglect second and higher-order differences:
$$
\int_{x_0}^{x_1} y \, dx = h \left[ y_0 + \frac{1}{2}\Delta y_0 \right] = h \left[ y_0 + \frac{1}{2}(y_1 - y_0) \right] = \frac{h}{2}(y_0 + y_1)
$$
Similarly, for consecutive subintervals:
$$
\int_{x_1}^{x_2} y \, dx = \frac{h}{2}(y_1 + y_2), \quad \ldots, \quad \int_{x_{n-1}}^{x_n} y \, dx = \frac{h}{2}(y_{n-1} + y_n)
$$
Summing across all $n$ intervals:

> [!important] Composite Trapezoidal Rule
> $$
> \int_{x_0}^{x_n} y \, dx = \frac{h}{2} \left[ (y_0 + y_n) + 2(y_1 + y_2 + y_3 + \cdots + y_{n-1}) \right]
> $$
> $$
> \text{Area} = \frac{h}{2} \left[ (\text{First} + \text{Last}) + 2 \times (\text{Sum of Remaining Ordinates}) \right]
> $$

### Key Properties
- **Geometrical Meaning:** Approximates the curve in each subinterval with a straight line (chord), forming a series of trapezoids.
- **Interval Constraint:** $n$ can be **any integer** ($\geq 1$).
- **Degree of Precision:** Exact for polynomials of degree $\leq 1$.
- **Truncation Error:**
  $$
  E_T = -\frac{(b - a)h^2}{12} y''(\xi) = O(h^2)
  $$

---

## 3.3 Simpson's One-Third Rule

### Deduction from General Quadrature
Substitute $n = 2$ in the General Quadrature formula and neglect differences of order 3 and higher:
$$
\int_{x_0}^{x_2} y \, dx = h \left[ 2 y_0 + \frac{4}{2}\Delta y_0 + \left(\frac{8}{3} - \frac{4}{2}\right)\frac{\Delta^2 y_0}{2} \right] = h \left[ 2 y_0 + 2\Delta y_0 + \frac{1}{3}\Delta^2 y_0 \right]
$$
Expressing differences in terms of ordinates ($\Delta y_0 = y_1 - y_0$, $\Delta^2 y_0 = y_2 - 2y_1 + y_0$):
$$
\int_{x_0}^{x_2} y \, dx = h \left[ 2y_0 + 2(y_1 - y_0) + \frac{1}{3}(y_2 - 2y_1 + y_0) \right] = \frac{h}{3}(y_0 + 4y_1 + y_2)
$$
Applying over pairs of subintervals ($[x_0, x_2], [x_2, x_4], \ldots$):
$$
\int_{x_2}^{x_4} y \, dx = \frac{h}{3}(y_2 + 4y_3 + y_4), \quad \ldots
$$
Summing all terms:

> [!important] Composite Simpson's $\frac{1}{3}$ Rule
> $$
> \int_{x_0}^{x_n} y \, dx = \frac{h}{3} \left[ (y_0 + y_n) + 4(y_1 + y_3 + y_5 + \cdots + y_{n-1}) + 2(y_2 + y_4 + y_6 + \cdots + y_{n-2}) \right]
> $$
> $$
> \text{Area} = \frac{h}{3} \left[ (\text{First} + \text{Last}) + 4 \times (\text{Sum of Odd Ordinates}) + 2 \times (\text{Sum of Even Ordinates}) \right]
> $$

### Key Properties
- **Geometrical Meaning:** Approximates the curve across each pair of subintervals with a parabola (second-degree polynomial).
- **Interval Constraint:** The number of subintervals $n$ **MUST be even** (number of ordinates must be odd).
- **Degree of Precision:** Exact for polynomials up to degree **3** (cubic), even though derived from degree 2 (the third-difference term vanishes due to symmetry).
- **Truncation Error:**
  $$
  E_{S1/3} = -\frac{(b - a)h^4}{180} y^{(4)}(\xi) = O(h^4)
  $$

---

## 3.4 Simpson's Three-Eighth Rule

### Deduction from General Quadrature
Substitute $n = 3$ in the General Quadrature formula and neglect fourth and higher-order differences:
$$
\int_{x_0}^{x_3} y \, dx = h \left[ 3y_0 + \frac{9}{2}\Delta y_0 + \left(\frac{27}{3} - \frac{9}{2}\right)\frac{\Delta^2 y_0}{2} + \left(\frac{81}{4} - 27 + 9\right)\frac{\Delta^3 y_0}{6} \right]
$$
Simplifying algebraic coefficients yields:
$$
\int_{x_0}^{x_3} y \, dx = \frac{3h}{8} \left[ y_0 + 3y_1 + 3y_2 + y_3 \right]
$$
Applying across groups of three subintervals and summing:

> [!important] Composite Simpson's $\frac{3}{8}$ Rule
> $$
> \int_{x_0}^{x_n} y \, dx = \frac{3h}{8} \left[ (y_0 + y_n) + 3(y_1 + y_2 + y_4 + y_5 + \cdots) + 2(y_3 + y_6 + y_9 + \cdots) \right]
> $$
> $$
> \text{Area} = \frac{3h}{8} \left[ (\text{First} + \text{Last}) + 3 \times (\text{Non-multiples of 3}) + 2 \times (\text{Multiples of 3}) \right]
> $$

### Key Properties
- **Geometrical Meaning:** Approximates the curve across each triplet of intervals with a cubic polynomial.
- **Interval Constraint:** The number of subintervals $n$ **MUST be a multiple of 3** ($n = 3, 6, 9, 12, \ldots$).
- **Degree of Precision:** Exact for polynomials up to degree **3**.
- **Truncation Error:**
  $$
  E_{S3/8} = -\frac{3(b - a)h^4}{80} y^{(4)}(\xi) = O(h^4)
  $$

---

## 3.5 Comparative Analysis Table

| Characteristic | Trapezoidal Rule | Simpson's $\frac{1}{3}$ Rule | Simpson's $\frac{3}{8}$ Rule |
|:---|:---:|:---:|:---:|
| **Value of $n$ in Quadrature** | $n = 1$ | $n = 2$ | $n = 3$ |
| **Approximating Curve** | Straight Line (degree 1) | Parabola (degree 2) | Cubic (degree 3) |
| **Constraint on Subintervals ($n$)** | Any integer ($n \geq 1$) | **Must be Even** | **Must be Multiple of 3** |
| **Multiplier Factor** | $\frac{h}{2}$ | $\frac{h}{3}$ | $\frac{3h}{8}$ |
| **Pattern of Coefficients** | $1, 2, 2, \ldots, 2, 1$ | $1, 4, 2, 4, 2, \ldots, 4, 1$ | $1, 3, 3, 2, 3, 3, 2, \ldots, 3, 3, 1$ |
| **Truncation Error Order** | $O(h^2)$ | $O(h^4)$ | $O(h^4)$ |
| **Exact for Polynomials of Degree** | $\leq 1$ | $\leq 3$ | $\leq 3$ |
| **Accuracy** | Good | Excellent | Excellent |
