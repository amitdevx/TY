---
title: Mathematics for Computer Science-II (Computational Geometry) - Solved Problems
tags: [mathematics, mtc-291, computational-geometry, solved-problems, exam-prep, practice]
aliases: [Maths-2 Solved Problems, Computational Geometry Worked Examples, MTC-291 Solved Problems]
subject_code: MTC-291MN
semester: SY-Backlog
credits: 2
type: practice
created: 2026-10-11
updated: 2026-10-11
---

[[00-Dashboard/Home|Home]] | [[03-Backlog/Backlog-Dashboard|Backlog Dashboard]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Mathematics-II-Dashboard|Maths-II Dashboard]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Unit-1|Unit-1]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Unit-2|Unit-2]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Unit-3|Unit-3]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Unit-4|Unit-4]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Formula-Sheet|Formula Sheet]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Solved-Problems|Solved Problems]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Revision|Revision]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/PYQ|PYQ]]

# MTC-291MN Solved Problems - Step-by-Step Worked Matrix Examples

> [!important] Exam Note
> In SPPU examinations, transformation questions require writing out explicit position matrices, multiplying matrices from left to right for composite operations, and stating final transformed coordinates clearly.

---

## Problem 1: 2D Composite Transformation on a Triangle
**Problem:** A triangle has vertices $A(1, 1)$, $B(4, 1)$, and $C(2, 4)$. Find its transformed coordinates after:
1. Scaling by factors $s_x = 2$, $s_y = 3$.
2. Followed by a shear in $x$-direction by $sh_x = 1.5$.
3. Followed by reflection through the $x$-axis.

### Solution:
**Step 1: Write the position matrix $[X]$ of triangle $ABC$:**
$$
[X] = \begin{bmatrix} A \\ B \\ C \end{bmatrix} = \begin{bmatrix} 1 & 1 \\ 4 & 1 \\ 2 & 4 \end{bmatrix}
$$

**Step 2: Formulate individual transformation matrices:**
1. Scaling matrix $[S]$:
   $$
   [S] = \begin{bmatrix} 2 & 0 \\ 0 & 3 \end{bmatrix}
   $$
2. Shear in $x$-direction $[Sh_x]$:
   $$
   [Sh_x] = \begin{bmatrix} 1 & 0 \\ 1.5 & 1 \end{bmatrix}
   $$
3. Reflection in $x$-axis $[M_x]$:
   $$
   [M_x] = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}
   $$

**Step 3: Compute composite transformation matrix $[T] = [S] [Sh_x] [M_x]$:**
First, multiply $[S][Sh_x]$:
$$
[S][Sh_x] = \begin{bmatrix} 2 & 0 \\ 0 & 3 \end{bmatrix} \begin{bmatrix} 1 & 0 \\ 1.5 & 1 \end{bmatrix} = \begin{bmatrix} 2(1) + 0 & 2(0) + 0 \\ 0 + 3(1.5) & 0 + 3(1) \end{bmatrix} = \begin{bmatrix} 2 & 0 \\ 4.5 & 3 \end{bmatrix}
$$
Next, multiply by $[M_x]$:
$$
[T] = \begin{bmatrix} 2 & 0 \\ 4.5 & 3 \end{bmatrix} \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix} = \begin{bmatrix} 2 & 0 \\ 4.5 & -3 \end{bmatrix}
$$

**Step 4: Compute transformed vertices $[X^*] = [X][T]$:**
$$
[X^*] = \begin{bmatrix} 1 & 1 \\ 4 & 1 \\ 2 & 4 \end{bmatrix} \begin{bmatrix} 2 & 0 \\ 4.5 & -3 \end{bmatrix}
$$
- For vertex $A$:
  $$
  A^* = [1(2) + 1(4.5) \quad 1(0) + 1(-3)] = [6.5 \quad -3]
  $$
- For vertex $B$:
  $$
  B^* = [4(2) + 1(4.5) \quad 4(0) + 1(-3)] = [12.5 \quad -3]
  $$
- For vertex $C$:
  $$
  C^* = [2(2) + 4(4.5) \quad 2(0) + 4(-3)] = [4 + 18 \quad -12] = [22 \quad -12]
  $$

**Conclusion:** The transformed vertices are **$A^*(6.5, -3)$**, **$B^*(12.5, -3)$**, and **$C^*(22, -12)$**.

---

## Problem 2: Transformation of a Unit Square & Area Distortion
**Problem:** A unit square with vertices $O(0, 0), A(1, 0), B(1, 1), C(0, 1)$ is transformed by the matrix:
$$
[T] = \begin{bmatrix} 3 & 2 \\ 1 & 4 \end{bmatrix}
$$
Find:
1. The coordinates of the transformed figure.
2. The area of the transformed figure.

### Solution:
**Step 1: Write position matrix of unit square:**
$$
[X] = \begin{bmatrix} 0 & 0 \\ 1 & 0 \\ 1 & 1 \\ 0 & 1 \end{bmatrix}
$$

**Step 2: Multiply by $[T]$:**
$$
[X^*] = [X][T] = \begin{bmatrix} 0 & 0 \\ 1 & 0 \\ 1 & 1 \\ 0 & 1 \end{bmatrix} \begin{bmatrix} 3 & 2 \\ 1 & 4 \end{bmatrix} = \begin{bmatrix} 0 & 0 \\ 3 & 2 \\ 4 & 6 \\ 1 & 4 \end{bmatrix}
$$
The transformed vertices are:
- $O^*(0, 0)$
- $A^*(3, 2)$
- $B^*(4, 6)$
- $C^*(1, 4)$

**Step 3: Area calculation:**
The area distortion factor is $|\det[T]|$:
$$
\det[T] = ad - bc = (3)(4) - (2)(1) = 12 - 2 = 10
$$
Since original area of unit square $= 1$:
$$
\text{Area of Transformed Figure} = |\det[T]| \times 1 = \mathbf{10} \text{ sq units}
$$

---

## Problem 3: Rotation About an Arbitrary Point $(x_c, y_c)$
**Problem:** Rotate the line segment joining $P(2, 3)$ and $Q(6, 5)$ by $90^\circ$ counterclockwise about the point $C(1, 2)$.

### Solution:
**Step 1: Identify parameters:**
Arbitrary center: $(x_c, y_c) = (1, 2)$. Angle $\theta = 90^\circ$.
Trigonometric values: $\cos 90^\circ = 0$, $\sin 90^\circ = 1$.

**Step 2: Construct the $3 \times 3$ transformation matrix:**
Using the 3-step composite transformation $[T] = [T(-1, -2)] [R_{90^\circ}] [T(1, 2)]$:
1. Translation to origin:
   $$
   [T_1] = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ -1 & -2 & 1 \end{bmatrix}
   $$
2. Rotation by $90^\circ$:
   $$
   [T_2] = \begin{bmatrix} 0 & 1 & 0 \\ -1 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}
   $$
3. Translation back:
   $$
   [T_3] = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 1 & 2 & 1 \end{bmatrix}
   $$

Multiplying $[T_1][T_2]$:
$$
[T_1][T_2] = \begin{bmatrix} 0 & 1 & 0 \\ -1 & 0 & 0 \\ 2 & -1 & 1 \end{bmatrix}
$$
Multiplying by $[T_3]$:
$$
[T] = \begin{bmatrix} 0 & 1 & 0 \\ -1 & 0 & 0 \\ 2 & -1 & 1 \end{bmatrix} \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 1 & 2 & 1 \end{bmatrix} = \begin{bmatrix} 0 & 1 & 0 \\ -1 & 0 & 0 \\ 3 & 1 & 1 \end{bmatrix}
$$

**Step 3: Transform points $P$ and $Q$ in homogeneous coordinates:**
$$
[P] = \begin{bmatrix} 2 & 3 & 1 \end{bmatrix}, \quad [Q] = \begin{bmatrix} 6 & 5 & 1 \end{bmatrix}
$$
- For $P^*$:
  $$
  [P^*] = \begin{bmatrix} 2 & 3 & 1 \end{bmatrix} \begin{bmatrix} 0 & 1 & 0 \\ -1 & 0 & 0 \\ 3 & 1 & 1 \end{bmatrix} = [2(0) + 3(-1) + 3 \quad 2(1) + 3(0) + 1 \quad 1] = [0 \quad 3 \quad 1]
  $$
- For $Q^*$:
  $$
  [Q^*] = \begin{bmatrix} 6 & 5 & 1 \end{bmatrix} \begin{bmatrix} 0 & 1 & 0 \\ -1 & 0 & 0 \\ 3 & 1 & 1 \end{bmatrix} = [6(0) + 5(-1) + 3 \quad 6(1) + 5(0) + 1 \quad 1] = [-2 \quad 7 \quad 1]
  $$

**Conclusion:** The rotated points are **$P^*(0, 3)$** and **$Q^*(-2, 7)$**.

---

## Problem 4: 3D Rotation About Coordinate Axes
**Problem:** A 3D point $P(2, 3, 4)$ is rotated by $90^\circ$ counterclockwise about the $Y$-axis. Find its new position.

### Solution:
**Step 1: Write $P$ in homogeneous coordinates:**
$$
[P] = \begin{bmatrix} 2 & 3 & 4 & 1 \end{bmatrix}
$$

**Step 2: Write 3D rotation matrix about $Y$-axis ($R_y(90^\circ)$):**
With $\theta = 90^\circ$, $\cos 90^\circ = 0$, $\sin 90^\circ = 1$:
$$
[R_y(90^\circ)] = \begin{bmatrix}
\cos 90^\circ & 0 & -\sin 90^\circ & 0 \\
0 & 1 & 0 & 0 \\
\sin 90^\circ & 0 & \cos 90^\circ & 0 \\
0 & 0 & 0 & 1
\end{bmatrix} = \begin{bmatrix}
0 & 0 & -1 & 0 \\
0 & 1 & 0 & 0 \\
1 & 0 & 0 & 0 \\
0 & 0 & 0 & 1
\end{bmatrix}
$$

**Step 3: Multiply $[P][R_y(90^\circ)]$:**
$$
[P^*] = \begin{bmatrix} 2 & 3 & 4 & 1 \end{bmatrix} \begin{bmatrix} 0 & 0 & -1 & 0 \\ 0 & 1 & 0 & 0 \\ 1 & 0 & 0 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}
$$
$$
x^* = 2(0) + 3(0) + 4(1) + 0 = 4
$$
$$
y^* = 2(0) + 3(1) + 4(0) + 0 = 3
$$
$$
z^* = 2(-1) + 3(0) + 4(0) + 0 = -2
$$
$$
W^* = 1
$$

**Conclusion:** Transformed point is **$P^*(4, 3, -2)$**.

---

## Problem 5: Oblique Cavalier and Cabinet Projections
**Problem:** A line segment joins $A(1, 2, 3)$ and $B(4, 5, 6)$. Find its projection on the $z = 0$ plane using:
1. Cavalier projection with $\alpha = 45^\circ$.
2. Cabinet projection with $\alpha = 45^\circ$.

### Solution:
Given $\alpha = 45^\circ \implies \cos 45^\circ = \sin 45^\circ = \frac{1}{\sqrt{2}} \approx 0.7071$.

**1. Cavalier Projection ($f = 1.0$):**
$$
[P_{\text{cav}}] = \begin{bmatrix}
1 & 0 & 0 & 0 \\
0 & 1 & 0 & 0 \\
\frac{1}{\sqrt{2}} & \frac{1}{\sqrt{2}} & 0 & 0 \\
0 & 0 & 0 & 1
\end{bmatrix}
$$
- For $A(1, 2, 3)$:
  $$
  x^* = 1 + 3\left(\frac{1}{\sqrt{2}}\right) = 1 + 2.1213 = 3.1213
  $$
  $$
  y^* = 2 + 3\left(\frac{1}{\sqrt{2}}\right) = 2 + 2.1213 = 4.1213
  $$
  $$
  A^* = (3.1213, 4.1213, 0)
  $$
- For $B(4, 5, 6)$:
  $$
  x^* = 4 + 6\left(\frac{1}{\sqrt{2}}\right) = 4 + 4.2426 = 8.2426
  $$
  $$
  y^* = 5 + 6\left(\frac{1}{\sqrt{2}}\right) = 5 + 4.2426 = 9.2426
  $$
  $$
  B^* = (8.2426, 9.2426, 0)
  $$

**2. Cabinet Projection ($f = 0.5$):**
$$
[P_{\text{cab}}] = \begin{bmatrix}
1 & 0 & 0 & 0 \\
0 & 1 & 0 & 0 \\
\frac{0.5}{\sqrt{2}} & \frac{0.5}{\sqrt{2}} & 0 & 0 \\
0 & 0 & 0 & 1
\end{bmatrix}
$$
- For $A(1, 2, 3)$:
  $$
  x^* = 1 + 3(0.5)(0.7071) = 1 + 1.0607 = 2.0607
  $$
  $$
  y^* = 2 + 1.0607 = 3.0607
  $$
  $$
  A^* = (2.0607, 3.0607, 0)
  $$
- For $B(4, 5, 6)$:
  $$
  x^* = 4 + 6(0.5)(0.7071) = 4 + 2.1213 = 6.1213
  $$
  $$
  y^* = 5 + 2.1213 = 7.1213
  $$
  $$
  B^* = (6.1213, 7.1213, 0)
  $$

---

## Problem 6: Incremental Circle Generation
**Problem:** Using the incremental rotation algorithm, compute the first three points on a circle of radius $r = 10$ centered at the origin, with angular increment $\Delta\theta = 30^\circ$.

### Solution:
**Step 1: Trigonometric constants:**
$\Delta\theta = 30^\circ \implies \cos 30^\circ = \frac{\sqrt{3}}{2} \approx 0.8660$, $\sin 30^\circ = 0.5$.
Rotation matrix:
$$
[R_{30^\circ}] = \begin{bmatrix} 0.8660 & 0.5 \\ -0.5 & 0.8660 \end{bmatrix}
$$

**Step 2: Incremental step calculation:**
- **Point 0 ($k = 0$):** Starting at $\theta = 0^\circ$:
  $$
  P_0 = [r \quad 0] = \mathbf{[10 \quad 0]}
  $$
- **Point 1 ($k = 1$):**
  $$
  P_1 = P_0 [R_{30^\circ}] = [10 \quad 0] \begin{bmatrix} 0.8660 & 0.5 \\ -0.5 & 0.8660 \end{bmatrix} = \mathbf{[8.660 \quad 5.000]}
  $$
- **Point 2 ($k = 2$):**
  $$
  P_2 = P_1 [R_{30^\circ}] = [8.660 \quad 5.000] \begin{bmatrix} 0.8660 & 0.5 \\ -0.5 & 0.8660 \end{bmatrix}
  $$
  $$
  x_2 = 8.660(0.8660) - 5.000(0.5) = 7.500 - 2.500 = 5.000
  $$
  $$
  y_2 = 8.660(0.5) + 5.000(0.8660) = 4.330 + 4.330 = 8.660
  $$
  $$
  P_2 = \mathbf{[5.000 \quad 8.660]}
  $$

*(Matches exact analytical coordinates $10\cos 60^\circ = 5$, $10\sin 60^\circ = 8.660$ exactly!)*
