---
title: Unit 4 - Plane Curves
tags: [mathematics, mtc-291, unit-4, computational-geometry, plane-curves, parametric-curves, circle-generation, parabola-generation]
aliases: [Plane Curves, Parametric Curves, Circle Generation, Parabola, MTC-291 Unit 4]
unit: 4
hours: 6
subject_code: MTC-291MN
semester: SY-Backlog
credits: 2
created: 2026-10-11
updated: 2026-10-11
---

[[00-Dashboard/Home|Home]] | [[03-Backlog/Backlog-Dashboard|Backlog Dashboard]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Mathematics-II-Dashboard|Maths-II Dashboard]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Unit-1|Unit-1]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Unit-2|Unit-2]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Unit-3|Unit-3]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Unit-4|Unit-4]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Formula-Sheet|Formula Sheet]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Solved-Problems|Solved Problems]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Revision|Revision]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/PYQ|PYQ]]

# Unit 4 - Plane Curves

> [!important] Unit Overview
> **Hours:** 06 | **Exam Weightage:** ~15% (approx. 6–8 marks)
> **Topics:** Curve Representations (Explicit, Implicit, Parametric), Advantages of Parametric Curves, Parametric Representation & Generation of a Circle, Parametric Representation & Generation of a Parabola.

---

## Learning Objectives
By the end of this unit, you should be able to:
- [ ] Distinguish between explicit, implicit, and parametric representations of curves.
- [ ] Explain why **parametric curves** are preferred in computer graphics and CAD systems.
- [ ] Express a circle in parametric coordinates and apply the **incremental rotation algorithm** for circle generation.
- [ ] Express standard parabolas in parametric form ($y^2 = 4ax$ and $x^2 = 4ay$) and generate uniformly spaced points along a curve segment.

---

## 4.1 Representation of Curves

In analytical geometry and computer-aided design, plane curves are mathematically described using three distinct mathematical forms:

### 1. Explicit Non-Parametric Form: $y = f(x)$
The dependent coordinate $y$ is expressed directly as a function of the independent coordinate $x$ (e.g., $y = mx + c$, $y = ax^2 + bx + c$).

**Limitations in Computer Graphics:**
- **Vertical Tangents:** If a curve has a vertical tangent (such as the sides of a circle or vertical lines), the slope $\frac{dy}{dx} \to \infty$, causing arithmetic overflow / division-by-zero errors.
- **Single-Valued Restriction:** For a given $x$, a mathematical function $f(x)$ can return at most one value of $y$. Hence, closed curves (such as circles, ellipses) cannot be represented by a single explicit formula.
- **Coordinate System Dependence:** Rotating the coordinate system changes the mathematical form entirely.

---

### 2. Implicit Non-Parametric Form: $F(x, y) = 0$
The coordinates are related via a combined algebraic function set to zero (e.g., $x^2 + y^2 - r^2 = 0$, $Ax + By + C = 0$).

**Characteristics:**
- **Advantage:** Exceptional for inside/outside tests (if $F(x_0, y_0) < 0$, point is inside; if $F > 0$, point is outside).
- **Limitation:** Extremely difficult to generate sequential, ordered points along the curve for computer display or plotting without iterative numerical equation solving.

---

### 3. Parametric Form: $P(t) = [x(t) \quad y(t)]$
The coordinates $x$ and $y$ are expressed independently as functions of an auxiliary parameter $t$, bounded in an interval:
$$
P(t) = \begin{bmatrix} x(t) & y(t) \end{bmatrix}, \quad t_1 \leq t \leq t_2
$$
Normally, the parameter $t$ is normalized such that $t \in [0, 1]$.

---

## 4.2 Advantages of Parametric Curves in Computer Graphics

Parametric representation is the standard for computer-aided geometric modeling (CAD/CAM, CG) due to five key computational advantages:

> [!important] 5 Key Advantages of Parametric Representation
> 1. **Handles Infinite Slopes Seamlessly:**
>    The slope of the curve is given by:
>    $$
>    \frac{dy}{dx} = \frac{dy/dt}{dx/dt} = \frac{y'(t)}{x'(t)}
>    $$
>    A vertical tangent occurs naturally when $x'(t) = 0$ without mathematical breakdown or undefined coordinate values.
> 2. **Multi-Valued and Closed Curves:**
>    Closed loops, self-intersecting curves, and multi-valued shapes (e.g., circles, ellipses, spirals) are defined by continuous single-valued functions $x(t)$ and $y(t)$.
> 3. **Natural Bounding & Segments:**
>    A curve segment is cleanly bounded between $t = 0$ (starting point) and $t = 1$ (ending point).
> 4. **Invariance Under Geometric Transformations:**
>    Transforming a parametric curve is achieved by directly applying matrix multiplication to its position vector $P^*(t) = P(t)[T]$.
> 5. **Direct Generalization to 3D:**
>    A 3D space curve is represented simply by adding a third parametric coordinate: $P(t) = [x(t) \quad y(t) \quad z(t)]$.

---

## 4.3 Parametric Representation and Generation of a Circle

### Mathematical Model
The implicit equation of a standard circle of radius $r$ centered at the origin is:
$$
x^2 + y^2 = r^2
$$
The parametric representation is defined using the angular parameter $\theta \in [0, 2\pi]$:

> [!important] Parametric Equations of a Circle
> Centered at the origin $(0, 0)$:
> $$
> \begin{aligned}
> x(\theta) &= r \cos\theta \\
> y(\theta) &= r \sin\theta
> \end{aligned}
> \quad \text{for } 0 \leq \theta \leq 2\pi
> $$
> Centered at an arbitrary point $(x_c, y_c)$:
> $$
> \begin{aligned}
> x(\theta) &= x_c + r \cos\theta \\
> y(\theta) &= y_c + r \sin\theta
> \end{aligned}
> $$

---

### Incremental Generation of a Circle (Matrix Method)
Evaluating $\cos\theta$ and $\sin\theta$ for every point on a graphics display is computationally expensive. Rogers & Adams details an **incremental matrix rotation algorithm** that generates consecutive points using fixed-step trigonometric recurrences.

Suppose we divide the circle into $n$ equal segments. The angular increment is:
$$
\Delta\theta = \frac{2\pi}{n}
$$
Given a point $P_k = [x_k \quad y_k]$ on the circle, the next point $P_{k+1}$ is obtained by rotating $P_k$ through angle $\Delta\theta$:
$$
P_{k+1} = P_k [R_{\Delta\theta}] = \begin{bmatrix} x_k & y_k \end{bmatrix} \begin{bmatrix} \cos\Delta\theta & \sin\Delta\theta \\ -\sin\Delta\theta & \cos\Delta\theta \end{bmatrix}
$$
Multiplying out:
$$
\begin{aligned}
x_{k+1} &= x_k \cos\Delta\theta - y_k \sin\Delta\theta \\
y_{k+1} &= x_k \sin\Delta\theta + y_k \cos\Delta\theta
\end{aligned}
$$
- Starting point: $P_0 = [r \quad 0]$ (at $\theta = 0$).
- Constants $\cos\Delta\theta$ and $\sin\Delta\theta$ are computed **only once** at initialization. All subsequent points require only 4 multiplications and 2 additions per step!

---

## 4.4 Parametric Representation and Generation of a Parabola

### 1. Parabola Opening Along the Positive $X$-Axis: $y^2 = 4ax$
Let $y = 2at$ (where $t \in (-\infty, \infty)$ is the parameter).
Substituting into $y^2 = 4ax$:
$$
(2at)^2 = 4ax \implies 4a^2 t^2 = 4ax \implies x = a t^2
$$

> [!important] Parametric Equations for $y^2 = 4ax$
> $$
> \begin{aligned}
> x(t) &= a t^2 \\
> y(t) &= 2at
> \end{aligned}
> \quad \text{for } t_1 \leq t \leq t_2
> $$
> - Vertex is at origin $(0, 0)$ when $t = 0$.
> - Focus is at $(a, 0)$, directrix is $x = -a$.
> - Slope at any point:
>   $$
>   \frac{dy}{dx} = \frac{dy/dt}{dx/dt} = \frac{2a}{2at} = \frac{1}{t}
>   $$
>   (At $t = 0$, slope $\to \infty$, representing the vertical tangent at the vertex!).

---

### 2. Parabola Opening Along the Positive $Y$-Axis: $x^2 = 4ay$
Let $x = 2at$.
Substituting into $x^2 = 4ay$:
$$
(2at)^2 = 4ay \implies 4a^2 t^2 = 4ay \implies y = a t^2
$$

> [!important] Parametric Equations for $x^2 = 4ay$
> $$
> \begin{aligned}
> x(t) &= 2at \\
> y(t) &= a t^2
> \end{aligned}
> \quad \text{for } t_1 \leq t \leq t_2
> $$
> - Slope at any point:
>   $$
>   \frac{dy}{dx} = \frac{dy/dt}{dx/dt} = \frac{2at}{2a} = t
>   $$

---

### Generation of Points Along a Parabolic Arc
To plot a parabolic segment between two given parameter limits $t_{\min}$ and $t_{\max}$ using $N$ display points:
1. Step size:
   $$
   \Delta t = \frac{t_{\max} - t_{\min}}{N - 1}
   $$
2. For $k = 0, 1, 2, \ldots, N - 1$:
   $$
   t_k = t_{\min} + k \cdot \Delta t
   $$
   $$
   x_k = a t_k^2, \quad y_k = 2a t_k
   $$
3. Connect adjacent points $(x_k, y_k)$ and $(x_{k+1}, y_{k+1})$ with straight line segments on the graphics screen.
