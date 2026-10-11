---
title: Unit 2 - Three Dimensional Transformations
tags: [mathematics, mtc-291, unit-2, computational-geometry, 3d-transformations, 3d-rotation, 3d-scaling, 3d-reflection, 3d-translation]
aliases: [3D Transformations, 3D Rotation Matrices, MTC-291 Unit 2]
unit: 2
hours: 7
subject_code: MTC-291MN
semester: SY-Backlog
credits: 2
created: 2026-10-11
updated: 2026-10-11
---

[[00-Dashboard/Home|Home]] | [[03-Backlog/Backlog-Dashboard|Backlog Dashboard]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Mathematics-II-Dashboard|Maths-II Dashboard]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Unit-1|Unit-1]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Unit-2|Unit-2]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Unit-3|Unit-3]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Unit-4|Unit-4]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Formula-Sheet|Formula Sheet]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Solved-Problems|Solved Problems]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Revision|Revision]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/PYQ|PYQ]]

# Unit 2 - Three Dimensional Transformations

> [!important] Unit Overview
> **Hours:** 07 | **Exam Weightage:** ~25% (approx. 10–12 marks)
> **Topics:** 3D Homogeneous Coordinates, $4 \times 4$ Transformation Matrices, 3D Scaling, Shearing, Rotations about $X, Y, Z$ Axes, Reflections through Coordinate Planes, 3D Translations, Composite Transformations, Rotation about an Axis Parallel to Coordinate Axes.

---

## Learning Objectives
By the end of this unit, you should be able to:
- [ ] Represent 3D points in homogeneous coordinates $[x \quad y \quad z \quad 1]$.
- [ ] Construct $4 \times 4$ transformation matrices for 3D translation, scaling, shearing, rotation, and reflection.
- [ ] Differentiate rotations about the $X$, $Y$, and $Z$ axes with exact sign conventions for row vectors.
- [ ] Determine reflections across principal coordinate planes ($xy, yz, zx$).
- [ ] Derive composite transformation matrices for rotation about an axis parallel to coordinate axes.

---

## 2.1 3D Homogeneous Coordinates & General Matrix

In 3D space, a point $P(x, y, z)$ is represented in homogeneous coordinates as a $1 \times 4$ row vector:
$$
P = \begin{bmatrix} x & y & z & 1 \end{bmatrix}
$$
A 3D object with $n$ vertices is represented as an $n \times 4$ matrix $[X]$.

### General $4 \times 4$ Transformation Matrix
$$
[T] = \begin{bmatrix}
a_{11} & a_{12} & a_{13} & 0 \\
a_{21} & a_{22} & a_{23} & 0 \\
a_{31} & a_{32} & a_{33} & 0 \\
t_x & t_y & t_z & 1
\end{bmatrix}
$$
- The upper-left $3 \times 3$ submatrix controls **scaling, shearing, rotation, and reflection**.
- The row vector $\begin{bmatrix} t_x & t_y & t_z \end{bmatrix}$ controls **3D translation**.

The transformed coordinates are computed by:
$$
[P^*] = [P][T]
$$

---

## 2.2 3D Elementary Transformations

### 1. 3D Translation
A translation shifts an object by distances $t_x, t_y, t_z$ along the $x, y, z$ axes:
$$
[T(t_x, t_y, t_z)] = \begin{bmatrix}
1 & 0 & 0 & 0 \\
0 & 1 & 0 & 0 \\
0 & 0 & 1 & 0 \\
t_x & t_y & t_z & 1
\end{bmatrix}
$$
Multiplying $[x \quad y \quad z \quad 1][T]$ yields $[x + t_x \quad y + t_y \quad z + t_z \quad 1]$.

---

### 2. 3D Scaling
Scaling alters the dimensions along coordinate directions:
$$
[S(s_x, s_y, s_z)] = \begin{bmatrix}
s_x & 0 & 0 & 0 \\
0 & s_y & 0 & 0 \\
0 & 0 & s_z & 0 \\
0 & 0 & 0 & 1
\end{bmatrix}
$$
- If $s_x = s_y = s_z$, scaling is **uniform**.
- The volume distortion factor of the transformed object is:
  $$
  \text{Volume Ratio} = |\det[T]| = |s_x \cdot s_y \cdot s_z|
  $$

---

### 3. 3D Shearing
Shearing distorts an object along coordinate planes.
- **Shearing along $z$-axis (dependent on $x$ and $y$):**
  $$
  [Sh_z(sh_x, sh_y)] = \begin{bmatrix}
  1 & 0 & sh_x & 0 \\
  0 & 1 & sh_y & 0 \\
  0 & 0 & 1 & 0 \\
  0 & 0 & 0 & 1
  \end{bmatrix}
  $$
- The cross-sectional volume is preserved ($\det[Sh] = 1$).

---

### 4. 3D Rotations About Coordinate Axes
A positive angle of rotation $\theta$ is defined as counterclockwise when looking along the positive axis toward the origin (Right-hand rule).

> [!important] 3D Rotation Matrices (Row Vector Convention)
> 
> **1. Rotation about $X$-axis by angle $\theta$ ($R_x(\theta)$):**
> ($x$ coordinate is unchanged; $y$ and $z$ rotate in $yz$-plane):
> $$
> [R_x(\theta)] = \begin{bmatrix}
> 1 & 0 & 0 & 0 \\
> 0 & \cos\theta & \sin\theta & 0 \\
> 0 & -\sin\theta & \cos\theta & 0 \\
> 0 & 0 & 0 & 1
> \end{bmatrix}
> $$
> 
> **2. Rotation about $Y$-axis by angle $\theta$ ($R_y(\theta)$):**
> ($y$ coordinate is unchanged; cyclic order $z \to x$):
> $$
> [R_y(\theta)] = \begin{bmatrix}
> \cos\theta & 0 & -\sin\theta & 0 \\
> 0 & 1 & 0 & 0 \\
> \sin\theta & 0 & \cos\theta & 0 \\
> 0 & 0 & 0 & 1
> \end{bmatrix}
> $$
> *(Notice the sign placement: for row vectors, $-\sin\theta$ is at row 1, col 3, and $+\sin\theta$ is at row 3, col 1).*
> 
> **3. Rotation about $Z$-axis by angle $\theta$ ($R_z(\theta)$):**
> ($z$ coordinate is unchanged; identical to 2D rotation):
> $$
> [R_z(\theta)] = \begin{bmatrix}
> \cos\theta & \sin\theta & 0 & 0 \\
> -\sin\theta & \cos\theta & 0 & 0 \\
> 0 & 0 & 1 & 0 \\
> 0 & 0 & 0 & 1
> \end{bmatrix}
> $$

---

### 5. 3D Reflections Through Coordinate Planes
Reflections invert the coordinate orthogonal to the reflection plane:

> [!important] 3D Coordinate Plane Reflection Matrices
> 1. **Reflection through $xy$-plane ($z = 0$):**
>    $$
>    [M_{xy}] = \begin{bmatrix}
>    1 & 0 & 0 & 0 \\
>    0 & 1 & 0 & 0 \\
>    0 & 0 & -1 & 0 \\
>    0 & 0 & 0 & 1
>    \end{bmatrix} \quad (x^* = x, \; y^* = y, \; z^* = -z)
>    $$
> 2. **Reflection through $yz$-plane ($x = 0$):**
>    $$
>    [M_{yz}] = \begin{bmatrix}
>    -1 & 0 & 0 & 0 \\
>    0 & 1 & 0 & 0 \\
>    0 & 0 & 1 & 0 \\
>    0 & 0 & 0 & 1
>    \end{bmatrix} \quad (x^* = -x, \; y^* = y, \; z^* = z)
>    $$
> 3. **Reflection through $zx$-plane ($y = 0$):**
>    $$
>    [M_{zx}] = \begin{bmatrix}
>    1 & 0 & 0 & 0 \\
>    0 & -1 & 0 & 0 \\
>    0 & 0 & 1 & 0 \\
>    0 & 0 & 0 & 1
>    \end{bmatrix} \quad (x^* = x, \; y^* = -y, \; z^* = z)
>    $$

---

## 2.3 Multiple / Composite Transformations in 3D

Multiple transformations are applied by sequentially multiplying their matrices from left to right:
$$
[T] = [T_1] [T_2] [T_3] \cdots [T_k]
$$
Because matrix multiplication is **non-commutative**, the order of operations is critical:
$$
[T_1][T_2] \neq [T_2][T_1]
$$
- Translating and then rotating produces a completely different result than rotating and then translating!

---

## 2.4 Rotation About an Axis Parallel to Coordinate Axes

Suppose we want to rotate an object by angle $\theta$ about a line $L$ that is parallel to the $Z$-axis, passing through the point $(x_0, y_0, 0)$.

```mermaid
graph LR
    A["1. Translate axis to coincide with Z-axis: T(-x_0, -y_0, 0)"] --> B["2. Rotate about Z-axis by θ: R_z(θ)"]
    B --> C["3. Translate back to original position: T(x_0, y_0, 0)"]
```

### Derivation
1. **Translation to origin:**
   $$
   [T_1] = \begin{bmatrix}
   1 & 0 & 0 & 0 \\
   0 & 1 & 0 & 0 \\
   0 & 0 & 1 & 0 \\
   -x_0 & -y_0 & 0 & 1
   \end{bmatrix}
   $$
2. **Rotation about $Z$-axis:**
   $$
   [T_2] = [R_z(\theta)] = \begin{bmatrix}
   \cos\theta & \sin\theta & 0 & 0 \\
   -\sin\theta & \cos\theta & 0 & 0 \\
   0 & 0 & 1 & 0 \\
   0 & 0 & 0 & 1
   \end{bmatrix}
   $$
3. **Inverse translation:**
   $$
   [T_3] = \begin{bmatrix}
   1 & 0 & 0 & 0 \\
   0 & 1 & 0 & 0 \\
   0 & 0 & 1 & 0 \\
   x_0 & y_0 & 0 & 1
   \end{bmatrix}
   $$

The composite transformation matrix is:
$$
[T] = [T_1] [R_z(\theta)] [T_3]
$$
Multiplying the matrices yields:
$$
[T] = \begin{bmatrix}
\cos\theta & \sin\theta & 0 & 0 \\
-\sin\theta & \cos\theta & 0 & 0 \\
0 & 0 & 1 & 0 \\
-x_0(\cos\theta - 1) + y_0\sin\theta & -x_0\sin\theta - y_0(\cos\theta - 1) & 0 & 1
\end{bmatrix}
$$
*(Note: Analogous composite transformations apply for rotation about axes parallel to the $X$-axis or $Y$-axis).*
