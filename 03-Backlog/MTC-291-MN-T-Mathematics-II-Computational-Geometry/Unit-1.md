---
title: Unit 1 - Two Dimensional Transformations
tags: [mathematics, mtc-291, unit-1, computational-geometry, 2d-transformations, rotation, reflection, scaling, shearing, homogeneous-coordinates]
aliases: [2D Transformations, Homogeneous Coordinates, MTC-291 Unit 1]
unit: 1
hours: 10
subject_code: MTC-291MN
semester: SY-Backlog
credits: 2
created: 2026-10-11
updated: 2026-10-11
---

[[00-Dashboard/Home|Home]] | [[03-Backlog/Backlog-Dashboard|Backlog Dashboard]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Mathematics-II-Dashboard|Maths-II Dashboard]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Unit-1|Unit-1]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Unit-2|Unit-2]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Unit-3|Unit-3]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Unit-4|Unit-4]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Formula-Sheet|Formula Sheet]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Solved-Problems|Solved Problems]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Revision|Revision]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/PYQ|PYQ]]

# Unit 1 - Two Dimensional Transformations

> [!important] Unit Overview
> **Hours:** 10 | **Exam Weightage:** ~35% (approx. 14–16 marks)
> **Topics:** Representation of Points, $2 \times 2$ Transformations, Invariance Properties (Lines, Midpoints, Parallelism), Rotations, Reflections, Scaling, Shearing, Combined Transformations, Unit Square & Area Distortion, Solid Body Transformations, Homogeneous Coordinates & Arbitrary Point Rotations.

---

## Learning Objectives
By the end of this unit, you should be able to:
- [ ] Understand row vector notation $[x \quad y]$ (Rogers & Adams convention) vs column vector notation.
- [ ] Formulate transformation matrices for rotation, reflection, scaling, and shearing.
- [ ] Prove that midpoints and parallelism are invariant under 2D affine transformations.
- [ ] Calculate transformed vertices and the area distortion factor ($\det[T]$) of a unit square.
- [ ] Express transformations in $3 \times 3$ **homogeneous coordinates**.
- [ ] Execute composite transformations including rotation about an arbitrary point $(x_c, y_c)$.

---

## 1.1 Representation of Points and Objects

In computer graphics, geometric entities (points, lines, polygons) are represented numerically.

### Row Vector Convention (Rogers & Adams Standard)
A point $P(x, y)$ in the Cartesian plane is represented as a $1 \times 2$ row vector:
$$
P = \begin{bmatrix} x & y \end{bmatrix}
$$
A polygon or set of $n$ points is represented by an $n \times 2$ position matrix:
$$
[X] = \begin{bmatrix} x_1 & y_1 \\ x_2 & y_2 \\ \vdots & \vdots \\ x_n & y_n \end{bmatrix}
$$
When transformed by a $2 \times 2$ matrix $[T]$, the transformed coordinates $[X^*]$ are obtained via post-multiplication:
$$
[X^*] = [X] [T]
$$

> [!note] Matrix Orientation Warning
> In the prescribed textbook (*Rogers & Adams*), points are row vectors and matrices multiply from the **right**: $[P^*] = [P][T]$.
> (In column vector notation, $[P^*] = [T][P]$, which is the transpose of the row-vector transformation).

---

## 1.2 Transformations and Matrices

A linear transformation maps a point $[x \quad y]$ to a new point $[x^* \quad y^*]$ through linear equations:
$$
\begin{aligned}
x^* &= ax + cy \\
y^* &= bx + dy
\end{aligned}
$$
In matrix notation:
$$
\begin{bmatrix} x^* & y^* \end{bmatrix} = \begin{bmatrix} x & y \end{bmatrix} \begin{bmatrix} a & b \\ c & d \end{bmatrix} = \begin{bmatrix} x & y \end{bmatrix} [T]
$$
where:
$$
[T] = \begin{bmatrix} a & b \\ c & d \end{bmatrix}
$$

---

## 1.3 Properties of 2D Linear Transformations

### 1. Transformation of Straight Lines
A straight line segment between $A[x_1 \quad y_1]$ and $B[x_2 \quad y_2]$ is represented parametrically as:
$$
P(t) = (1 - t) A + t B, \quad t \in [0, 1]
$$
Applying transformation $[T]$:
$$
P^*(t) = P(t) [T] = [(1 - t) A + t B] [T] = (1 - t) (A [T]) + t (B [T]) = (1 - t) A^* + t B^*
$$
**Conclusion:** A line segment transforms into another line segment connecting the transformed endpoints $A^*$ and $B^*$. To transform a polygon, we need only transform its vertices!

### 2. Invariance of the Midpoint (Proof)
Let $M$ be the midpoint of segment $AB$:
$$
M = \frac{A + B}{2} = \begin{bmatrix} \frac{x_1 + x_2}{2} & \frac{y_1 + y_2}{2} \end{bmatrix}
$$
Transforming $M$ by $[T]$:
$$
M^* = M [T] = \left( \frac{A + B}{2} \right) [T] = \frac{1}{2} (A [T] + B [T]) = \frac{A^* + B^*}{2}
$$
**Conclusion:** The midpoint of a line segment transforms into the midpoint of the transformed line segment.

### 3. Invariance of Parallel Lines (Proof)
Let two lines $L_1$ and $L_2$ have directions given by vector $\vec{v}$.
Any point on $L_1$ is $P_1(t) = A_1 + t \vec{v}$, and on $L_2$ is $P_2(s) = A_2 + s \vec{v}$.
Under transformation $[T]$:
$$
P_1^*(t) = A_1 [T] + t (\vec{v} [T]) = A_1^* + t \vec{v}^*
$$
$$
P_2^*(s) = A_2 [T] + s (\vec{v} [T]) = A_2^* + s \vec{v}^*
$$
Both transformed lines have the identical direction vector $\vec{v}^* = \vec{v} [T]$.
**Conclusion:** Parallel lines remain parallel after any linear transformation.

### 4. Transformation of Intersecting Lines
If two lines intersect at a point $P$, then $P$ lies on both lines. Its transform $P^* = P[T]$ lies on both transformed lines. Hence, the point of intersection maps directly to the intersection of the transformed lines.

---

## 1.4 Elementary 2D Transformations

### 1. Rotation About the Origin
To rotate a point $[x \quad y]$ counterclockwise (anticlockwise) through an angle $\theta$ about the origin:
Let $x = r \cos \phi$, $y = r \sin \phi$.
After rotation by $\theta$:
$$
\begin{aligned}
x^* &= r \cos(\phi + \theta) = r(\cos\phi \cos\theta - \sin\phi \sin\theta) = x \cos\theta - y \sin\theta \\
y^* &= r \sin(\phi + \theta) = r(\sin\phi \cos\theta + \cos\phi \sin\theta) = x \sin\theta + y \cos\theta
\end{aligned}
$$
In row vector matrix form:

> [!important] 2D Rotation Matrix (Counterclockwise)
> $$
> [R_\theta] = \begin{bmatrix} \cos\theta & \sin\theta \\ -\sin\theta & \cos\theta \end{bmatrix}
> $$
> *(For clockwise rotation by angle $\theta$, replace $\theta$ with $-\theta$):*
> $$
> [R_{-\theta}] = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}
> $$

---

### 2. Reflection
Reflection produces a mirror image of an object across a specified line or point.

> [!important] 2D Reflection Matrices Summary
> 1. **Reflection through $x$-axis ($y = 0$):**
>    $$
>    [M_x] = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix} \quad (x^* = x, \; y^* = -y)
>    $$
> 2. **Reflection through $y$-axis ($x = 0$):**
>    $$
>    [M_y] = \begin{bmatrix} -1 & 0 \\ 0 & 1 \end{bmatrix} \quad (x^* = -x, \; y^* = y)
>    $$
> 3. **Reflection through line $y = x$:**
>    $$
>    [M_{y=x}] = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix} \quad (x^* = y, \; y^* = x)
>    $$
> 4. **Reflection through line $y = -x$:**
>    $$
>    [M_{y=-x}] = \begin{bmatrix} 0 & -1 \\ -1 & 0 \end{bmatrix} \quad (x^* = -y, \; y^* = -x)
>    $$
> 5. **Reflection through the origin ($0, 0$):**
>    $$
>    [M_{\text{origin}}] = \begin{bmatrix} -1 & 0 \\ 0 & -1 \end{bmatrix} \quad (x^* = -x, \; y^* = -y)
>    $$

---

### 3. Scaling
Scaling alters the size of an object:
$$
x^* = s_x \cdot x, \quad y^* = s_y \cdot y
$$

> [!important] 2D Scaling Matrix
> $$
> [S] = \begin{bmatrix} s_x & 0 \\ 0 & s_y \end{bmatrix}
> $$
> - If $s_x = s_y$, the scaling is **Uniform** (preserves aspect ratio/shape).
> - If $s_x \neq s_y$, the scaling is **Non-uniform** (distorts proportions).
> - If $s_x > 1, s_y > 1$, it is an **Enlargement / Expansion**.
> - If $0 < s_x, s_y < 1$, it is a **Reduction / Compression**.

---

### 4. Shearing
Shearing distorts the shape of an object along one coordinate axis proportional to the other coordinate.

> [!important] 2D Shearing Matrices
> 1. **Shear in $x$-direction ($y$ remains constant):**
>    $$
>    [Sh_x] = \begin{bmatrix} 1 & 0 \\ sh_x & 1 \end{bmatrix} \implies x^* = x + sh_x \cdot y, \quad y^* = y
>    $$
> 2. **Shear in $y$-direction ($x$ remains constant):**
>    $$
>    [Sh_y] = \begin{bmatrix} 1 & sh_y \\ 0 & 1 \end{bmatrix} \implies x^* = x, \quad y^* = y + sh_y \cdot x
>    $$

---

## 1.5 Transformation of a Unit Square & Area Distortion

Consider a unit square with vertices:
$$
[X] = \begin{bmatrix} O \\ A \\ B \\ C \end{bmatrix} = \begin{bmatrix} 0 & 0 \\ 1 & 0 \\ 1 & 1 \\ 0 & 1 \end{bmatrix}
$$
Applying a general transformation $[T] = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$:
$$
[X^*] = [X][T] = \begin{bmatrix} 0 & 0 \\ 1 & 0 \\ 1 & 1 \\ 0 & 1 \end{bmatrix} \begin{bmatrix} a & b \\ c & d \end{bmatrix} = \begin{bmatrix} 0 & 0 \\ a & b \\ a+c & b+d \\ c & d \end{bmatrix}
$$
The unit square transforms into a parallelogram with vertices $(0,0)$, $(a,b)$, $(a+c, b+d)$, and $(c,d)$.

### Area Distortion Factor
The area of the transformed parallelogram is given by:
$$
\text{Area} = |ad - bc| = |\det[T]|
$$
Since the original area of the unit square is $1$:
$$
\frac{\text{Area of Transformed Figure}}{\text{Area of Original Figure}} = |\det[T]|
$$

> [!note] Physical Interpretation of $\det[T]$
> - **$|\det[T]| > 1$:** Figure expands in area.
> - **$|\det[T]| < 1$:** Figure shrinks in area.
> - **$|\det[T]| = 1$:** Area is preserved (Area-preserving transformation, e.g., pure rotation, reflection, or shear).
> - **$\det[T] > 0$:** Orientation is preserved (Right-handedness preserved).
> - **$\det[T] < 0$:** Orientation is reversed (Reflection occurs).
> - **$\det[T] = 0$:** Degenerate transformation (Collapses the 2D plane into a 1D line or point; transformation is non-invertible).

---

## 1.6 Solid Body Transformations (Rigid Transformations)

A **Solid Body Transformation** (or Rigid Motion) is a transformation that preserves distances between points and angles between lines. The object moves as a rigid body without changing shape or size.
- **Condition:** $[T]$ is an orthogonal matrix:
  $$
  [T][T]^T = [I] \implies \det[T] = \pm 1
  $$
- If $\det[T] = +1$: Pure rigid motion (Rotation + Translation).
- If $\det[T] = -1$: Rigid motion with reflection (Improper rotation).

---

## 1.7 Homogeneous Coordinates and Translations

### Why do we need Homogeneous Coordinates?
A translation shifts a point by distances $t_x$ and $t_y$:
$$
x^* = x + t_x, \quad y^* = y + t_y
$$
This is an addition of constants, **which cannot be represented as a $2 \times 2$ matrix multiplication** ($[x \quad y]\begin{bmatrix}a&b\\c&d\end{bmatrix} = [ax+cy \quad bx+dy]$ cannot generate an additive constant).

To combine translation with rotation, scaling, and reflection under a single unified matrix multiplication framework, we introduce **Homogeneous Coordinates**.

### Definition of Homogeneous Coordinates
A 2D Cartesian point $(x, y)$ is represented in 3D projective space by a triple $[X \quad Y \quad W]$ where:
$$
x = \frac{X}{W}, \quad y = \frac{Y}{W} \quad (W \neq 0)
$$
Setting the scale factor $W = 1$, the standard homogeneous coordinates of point $(x, y)$ are:
$$
P_h = \begin{bmatrix} x & y & 1 \end{bmatrix}
$$

### General $3 \times 3$ Transformation Matrix
$$
[T] = \begin{bmatrix}
a & b & 0 \\
c & d & 0 \\
t_x & t_y & 1
\end{bmatrix}
$$
- The $2 \times 2$ submatrix $\begin{bmatrix} a & b \\ c & d \end{bmatrix}$ produces rotation, reflection, scaling, and shearing.
- The row $\begin{bmatrix} t_x & t_y \end{bmatrix}$ produces translation.

### 2D Translation Matrix
$$
[T(t_x, t_y)] = \begin{bmatrix}
1 & 0 & 0 \\
0 & 1 & 0 \\
t_x & t_y & 1
\end{bmatrix}
$$
Verification:
$$
\begin{bmatrix} x & y & 1 \end{bmatrix} \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ t_x & t_y & 1 \end{bmatrix} = \begin{bmatrix} x + t_x & y + t_y & 1 \end{bmatrix}
$$

---

## 1.8 Rotation About an Arbitrary Point $(x_c, y_c)$

To rotate an object by angle $\theta$ about an arbitrary point $C(x_c, y_c)$ rather than the origin:

```mermaid
graph LR
    Step1["1. Translate C(x_c, y_c) to Origin (T(-x_c, -y_c))"] --> Step2["2. Rotate about Origin by θ (R_θ)"]
    Step2 --> Step3["3. Translate Origin back to C (T(x_c, y_c))"]
```

### Composite Matrix Derivation
1. Translate center to origin:
   $$
   [T_1] = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ -x_c & -y_c & 1 \end{bmatrix}
   $$
2. Rotate about origin by angle $\theta$:
   $$
   [T_2] = \begin{bmatrix} \cos\theta & \sin\theta & 0 \\ -\sin\theta & \cos\theta & 0 \\ 0 & 0 & 1 \end{bmatrix}
   $$
3. Translate back to center:
   $$
   [T_3] = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ x_c & y_c & 1 \end{bmatrix}
   $$

The overall composite transformation matrix is:
$$
[T] = [T_1] [T_2] [T_3]
$$
Multiplying $[T_1]$ and $[T_2]$:
$$
[T_1][T_2] = \begin{bmatrix}
\cos\theta & \sin\theta & 0 \\
-\sin\theta & \cos\theta & 0 \\
-x_c\cos\theta + y_c\sin\theta & -x_c\sin\theta - y_c\cos\theta & 1
\end{bmatrix}
$$
Multiplying by $[T_3]$:

> [!important] Rotation About Arbitrary Point $(x_c, y_c)$
> $$
> [T] = \begin{bmatrix}
> \cos\theta & \sin\theta & 0 \\
> -\sin\theta & \cos\theta & 0 \\
> -x_c(\cos\theta - 1) + y_c\sin\theta & -x_c\sin\theta - y_c(\cos\theta - 1) & 1
> \end{bmatrix}
> $$
