---
title: Unit 2 - Calculus of Finite Differences and Interpolation
tags: [mathematics, mtc-241, unit-2, numerical-techniques, finite-differences, interpolation, newton-gregory, lagrange, divided-differences]
aliases: [Finite Differences, Interpolation, MTC-241 Unit 2]
unit: 2
hours: 10
subject_code: MTC-241MN
semester: SY-Backlog
credits: 2
created: 2026-10-11
updated: 2026-10-11
---

[[00-Dashboard/Home|Home]] | [[03-Backlog/Backlog-Dashboard|Backlog Dashboard]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Mathematics-I-Dashboard|Maths-I Dashboard]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Unit-1|Unit-1]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Unit-2|Unit-2]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Unit-3|Unit-3]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Unit-4|Unit-4]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Formula-Sheet|Formula Sheet]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Solved-Problems|Solved Problems]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Revision|Revision]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/PYQ|PYQ]]

# Unit 2 - Calculus of Finite Differences and Interpolation

> [!important] Unit Overview
> **Hours:** 10 | **Exam Weightage:** ~35% (approx. 14–16 marks)
> **Topics:** Difference Operators ($\Delta, \nabla, \delta, E, \mu, D$), Relations Between Operators, Newton-Gregory Forward/Backward Interpolation, Lagrange Interpolation, Divided Differences & Newton's Divided Difference Formula.

---

## Learning Objectives
By the end of this unit, you should be able to:
- [ ] Construct Forward, Backward, and Divided Difference tables.
- [ ] Prove algebraic relations and operational equivalences among operators $E, \Delta, \nabla, \delta, \mu, D$.
- [ ] Apply **Newton-Gregory Forward Interpolation** for points near the beginning of tabular data.
- [ ] Apply **Newton-Gregory Backward Interpolation** for points near the end of tabular data.
- [ ] Apply **Lagrange's Interpolation Formula** for unequally spaced arguments.
- [ ] Calculate **Divided Differences** and apply **Newton's Divided Difference Formula**.

---

## 2.1 Finite Difference Operators

Consider a function $y = f(x)$ given for equally spaced values of $x$:
$$
x_i = x_0 + i h \quad (i = 0, 1, 2, \ldots, n)
$$
where $h$ is the constant step-length (interval of differencing), and $y_i = f(x_i)$.

### 1. Forward Difference Operator ($\Delta$)
The first forward difference of $y = f(x)$ is defined as:
$$
\Delta f(x) = f(x + h) - f(x) \quad \text{or} \quad \Delta y_i = y_{i+1} - y_i
$$
Higher-order forward differences:
$$
\Delta^2 y_0 = \Delta(\Delta y_0) = \Delta(y_1 - y_0) = \Delta y_1 - \Delta y_0 = (y_2 - y_1) - (y_1 - y_0) = y_2 - 2y_1 + y_0
$$
In general:
$$
\Delta^n y_0 = \sum_{k=0}^n (-1)^k \binom{n}{k} y_{n-k}
$$

#### Forward Difference Table Structure
| $x$ | $y$ | $\Delta y$ | $\Delta^2 y$ | $\Delta^3 y$ |
|:---:|:---:|:---:|:---:|:---:|
| $x_0$ | **$y_0$** | | | |
| | | **$\Delta y_0$** | | |
| $x_1$ | $y_1$ | | **$\Delta^2 y_0$** | |
| | | $\Delta y_1$ | | **$\Delta^3 y_0$** |
| $x_2$ | $y_2$ | | $\Delta^2 y_1$ | |
| | | $\Delta y_2$ | | |
| $x_3$ | $y_3$ | | | |

*(Note: The diagonal containing $y_0, \Delta y_0, \Delta^2 y_0, \Delta^3 y_0$ contains the leading differences used in forward interpolation.)*

---

### 2. Backward Difference Operator ($\nabla$)
The first backward difference of $y = f(x)$ is defined as:
$$
\nabla f(x) = f(x) - f(x - h) \quad \text{or} \quad \nabla y_i = y_i - y_{i-1}
$$
Higher-order backward differences:
$$
\nabla^2 y_2 = \nabla(\nabla y_2) = \nabla(y_2 - y_1) = \nabla y_2 - \nabla y_1 = (y_2 - y_1) - (y_1 - y_0) = y_2 - 2y_1 + y_0
$$
Notice: $\Delta^2 y_0 = \nabla^2 y_2$.

#### Backward Difference Table Structure
| $x$ | $y$ | $\nabla y$ | $\nabla^2 y$ | $\nabla^3 y$ |
|:---:|:---:|:---:|:---:|:---:|
| $x_0$ | $y_0$ | | | |
| | | $\nabla y_1$ | | |
| $x_1$ | $y_1$ | | $\nabla^2 y_2$ | |
| | | $\nabla y_2$ | | **$\nabla^3 y_3$** |
| $x_2$ | $y_2$ | | **$\nabla^2 y_3$** | |
| | | **$\nabla y_3$** | | |
| $x_3$ | **$y_3$** | | | |

---

### 3. Central Difference Operator ($\delta$)
Defined as:
$$
\delta f(x) = f\left(x + \frac{h}{2}\right) - f\left(x - \frac{h}{2}\right) \quad \text{or} \quad \delta y_{1/2} = y_1 - y_0
$$

### 4. Shift Operator ($E$)
The displacement or shift operator increases the argument $x$ by step $h$:
$$
E f(x) = f(x + h) \quad \text{or} \quad E y_n = y_{n+1}
$$
In general:
$$
E^k y_n = y_{n+k} \quad \text{for any real number } k
$$

### 5. Averaging Operator ($\mu$)
Defined as:
$$
\mu f(x) = \frac{1}{2} \left[ f\left(x + \frac{h}{2}\right) + f\left(x - \frac{h}{2}\right) \right]
$$

### 6. Differential Operator ($D$)
The differential operator is the ordinary calculus derivative:
$$
D f(x) = \frac{d}{dx}f(x) = f'(x)
$$

---

## 2.2 Relations Between Operators

> [!important] Core Operator Identities & Proofs
> 
> **1. Relation between $E$ and $\Delta$:**
> $$
> \Delta f(x) = f(x + h) - f(x) = E f(x) - f(x) = (E - 1)f(x)
> $$
> Hence:
> $$
> \Delta = E - 1 \iff E = 1 + \Delta
> $$
> 
> **2. Relation between $E$ and $\nabla$:**
> $$
> \nabla f(x) = f(x) - f(x - h) = f(x) - E^{-1}f(x) = (1 - E^{-1})f(x)
> $$
> Hence:
> $$
> \nabla = 1 - E^{-1} = \frac{E - 1}{E} = \frac{\Delta}{E} = \Delta E^{-1}
> $$
> 
> **3. Relation between $\delta$ and $E$:**
> $$
> \delta f(x) = f\left(x + \frac{h}{2}\right) - f\left(x - \frac{h}{2}\right) = \left( E^{1/2} - E^{-1/2} \right) f(x)
> $$
> Hence:
> $$
> \delta = E^{1/2} - E^{-1/2}
> $$
> 
> **4. Relation between $\mu$ and $E$:**
> $$
> \mu = \frac{1}{2}\left( E^{1/2} + E^{-1/2} \right)
> $$
> 
> **5. Relation between $E$ and $D$ (Exponential Relation):**
> By Taylor's Theorem:
> $$
> f(x + h) = f(x) + h f'(x) + \frac{h^2}{2!} f''(x) + \cdots = \left( 1 + hD + \frac{h^2 D^2}{2!} + \cdots \right) f(x) = e^{hD} f(x)
> $$
> Since $E f(x) = f(x + h)$:
> $$
> E = e^{hD} \iff hD = \ln E = \ln(1 + \Delta)
> $$

> [!tip] Useful Identity: $\Delta \nabla = \Delta - \nabla = \delta^2$
> Proof:
> $$
> \Delta \nabla = (E - 1)(1 - E^{-1}) = E - 1 - 1 + E^{-1} = E - 2 + E^{-1}
> $$
> Also:
> $$
> \delta^2 = (E^{1/2} - E^{-1/2})^2 = E - 2 + E^{-1}
> $$
> And:
> $$
> \Delta - \nabla = (E - 1) - (1 - E^{-1}) = E - 2 + E^{-1}
> $$
> Therefore:
> $$
> \Delta \nabla = \Delta - \nabla = \delta^2
> $$

---

## 2.3 Newton-Gregory Forward Interpolation Formula

Used for estimating $f(x)$ when $x$ lies **near the beginning** of a set of equally spaced tabular values.

### Derivation
Let $x = x_0 + u h$, where $u = \frac{x - x_0}{h}$.
Then:
$$
y(x) = f(x_0 + u h) = E^u f(x_0) = (1 + \Delta)^u y_0
$$
Expanding $(1 + \Delta)^u$ binomially:
$$
(1 + \Delta)^u = 1 + u \Delta + \frac{u(u-1)}{2!} \Delta^2 + \frac{u(u-1)(u-2)}{3!} \Delta^3 + \cdots
$$
Applying this to $y_0$:

> [!important] Newton-Gregory Forward Interpolation Formula
> $$
> y(x) = y_0 + u \Delta y_0 + \frac{u(u-1)}{2!} \Delta^2 y_0 + \frac{u(u-1)(u-2)}{3!} \Delta^3 y_0 + \cdots + \frac{u(u-1)\cdots(u-n+1)}{n!} \Delta^n y_0
> $$
> where:
> $$
> u = \frac{x - x_0}{h}
> $$

---

## 2.4 Newton-Gregory Backward Interpolation Formula

Used for estimating $f(x)$ when $x$ lies **near the end** of a set of equally spaced tabular values.

### Derivation
Let $x = x_n + v h$, where $v = \frac{x - x_n}{h}$.
Since $E = (1 - \nabla)^{-1}$:
$$
y(x) = E^v y_n = (1 - \nabla)^{-v} y_n
$$
Expanding $(1 - \nabla)^{-v}$:
$$
(1 - \nabla)^{-v} = 1 + v \nabla + \frac{v(v+1)}{2!} \nabla^2 + \frac{v(v+1)(v+2)}{3!} \nabla^3 + \cdots
$$

> [!important] Newton-Gregory Backward Interpolation Formula
> $$
> y(x) = y_n + v \nabla y_n + \frac{v(v+1)}{2!} \nabla^2 y_n + \frac{v(v+1)(v+2)}{3!} \nabla^3 y_n + \cdots
> $$
> where:
> $$
> v = \frac{x - x_n}{h}
> $$

---

## 2.5 Lagrange's Interpolation Formula

When the values of the independent variable $x_0, x_1, \ldots, x_n$ are **unequally spaced**, Newton-Gregory formulas cannot be used. Lagrange's formula is applicable for both equally and unequally spaced values.

### Formula
Given $n+1$ distinct points $(x_0, y_0), (x_1, y_1), \ldots, (x_n, y_n)$:

> [!important] Lagrange's Interpolation Formula
> $$
> P_n(x) = \sum_{i=0}^n y_i L_i(x)
> $$
> where the Lagrange basis polynomials $L_i(x)$ are:
> $$
> L_i(x) = \prod_{\substack{j=0 \\ j \neq i}}^n \frac{x - x_j}{x_i - x_j}
> $$

For $n = 3$ (4 points $x_0, x_1, x_2, x_3$):
$$
\begin{aligned}
y(x) &= \frac{(x-x_1)(x-x_2)(x-x_3)}{(x_0-x_1)(x_0-x_2)(x_0-x_3)} y_0 + \frac{(x-x_0)(x-x_2)(x-x_3)}{(x_1-x_0)(x_1-x_2)(x_1-x_3)} y_1 \\
&\quad + \frac{(x-x_0)(x-x_1)(x-x_3)}{(x_2-x_0)(x_2-x_1)(x_2-x_3)} y_2 + \frac{(x-x_0)(x-x_1)(x-x_2)}{(x_3-x_0)(x_3-x_1)(x_3-x_2)} y_3
\end{aligned}
$$

---

## 2.6 Divided Differences

### Definition
Let $(x_0, y_0), (x_1, y_1), \ldots$ be given data points where $x_i$ need not be equally spaced.
- **First Divided Difference:**
  $$
  f[x_0, x_1] = \frac{f(x_1) - f(x_0)}{x_1 - x_0}
  $$
- **Second Divided Difference:**
  $$
  f[x_0, x_1, x_2] = \frac{f[x_1, x_2] - f[x_0, x_1]}{x_2 - x_0}
  $$
- **$n$-th Divided Difference:**
  $$
  f[x_0, x_1, \ldots, x_n] = \frac{f[x_1, x_2, \ldots, x_n] - f[x_0, x_1, \ldots, x_{n-1}]}{x_n - x_0}
  $$

### Key Properties
1. **Symmetric Property:** Divided differences are symmetric functions of their arguments:
   $$
   f[x_0, x_1] = f[x_1, x_0] \quad \text{and} \quad f[x_0, x_1, x_2] = f[x_1, x_0, x_2] = f[x_2, x_1, x_0]
   $$
2. **Relation to Derivatives:** If $f(x)$ is $n$-times differentiable:
   $$
   f[x_0, x_1, \ldots, x_n] = \frac{f^{(n)}(\xi)}{n!} \quad \text{for some } \xi \in (\min x_i, \max x_i)
   $$

---

## 2.7 Newton's Divided Difference Interpolation Formula

> [!important] Newton's Divided Difference Formula
> $$
> f(x) = f(x_0) + (x - x_0)f[x_0, x_1] + (x - x_0)(x - x_1)f[x_0, x_1, x_2] + \cdots + (x - x_0)(x - x_1)\cdots(x - x_{n-1})f[x_0, x_1, \ldots, x_n]
> $$

---

## 2.8 Selection Guide: Which Formula to Use?

| Data Characteristic | Position of Target $x$ | Recommended Method |
|:---|:---|:---|
| Equally spaced ($h$ constant) | Near beginning ($x \approx x_0$) | Newton-Gregory Forward Interpolation |
| Equally spaced ($h$ constant) | Near end ($x \approx x_n$) | Newton-Gregory Backward Interpolation |
| Unequally spaced | Anywhere | Newton's Divided Difference (preferred for polynomials) |
| Unequally spaced | Single value evaluation | Lagrange's Interpolation Formula |
| Inverse interpolation (finding $x$ for given $y$) | Unequally spaced | Lagrange's formula treating $x$ as function of $y$ |
