---
title: Mathematics for Computer Science-II (Computational Geometry) - Formula Sheet
tags: [formulas, mtc-291, computational-geometry, quick-reference, matrix-sheet]
aliases: [Maths-2 Formula Sheet, Computational Geometry Formulas, MTC-291 Formulas]
subject_code: MTC-291MN
semester: SY-Backlog
credits: 2
type: formula-sheet
created: 2026-10-11
updated: 2026-10-11
---

[[00-Dashboard/Home|Home]] | [[03-Backlog/Backlog-Dashboard|Backlog Dashboard]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Mathematics-II-Dashboard|Maths-II Dashboard]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Unit-1|Unit-1]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Unit-2|Unit-2]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Unit-3|Unit-3]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Unit-4|Unit-4]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Formula-Sheet|Formula Sheet]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Solved-Problems|Solved Problems]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Revision|Revision]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/PYQ|PYQ]]

# MTC-291MN Computational Geometry - Master Matrix & Formula Sheet

> [!tip] Quick Revision Guide
> All transformation matrices follow the **Rogers & Adams standard**: Row vectors $[P] = \begin{bmatrix} x & y \end{bmatrix}$ multiplied by matrices from the **right**: $[P^*] = [P][T]$.

---

## 1. 2D Transformation Matrices ($2 \times 2$)

### 1.1 Rotation About Origin
- **Counterclockwise (Anticlockwise) by angle $\theta$:**
  $$
  [R_\theta] = \begin{bmatrix} \cos\theta & \sin\theta \\ -\sin\theta & \cos\theta \end{bmatrix}
  $$
- **Clockwise by angle $\theta$:**
  $$
  [R_{-\theta}] = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}
  $$

### 1.2 Reflections

| Reflection Plane / Line | Transformation Matrix $[M]$ | Coordinate Equations |
|:---|:---:|:---|
| **$X$-axis ($y = 0$)** | $\begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}$ | $x^* = x, \; y^* = -y$ |
| **$Y$-axis ($x = 0$)** | $\begin{bmatrix} -1 & 0 \\ 0 & 1 \end{bmatrix}$ | $x^* = -x, \; y^* = y$ |
| **Line $y = x$** | $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ | $x^* = y, \; y^* = x$ |
| **Line $y = -x$** | $\begin{bmatrix} 0 & -1 \\ -1 & 0 \end{bmatrix}$ | $x^* = -y, \; y^* = -x$ |
| **Origin ($0, 0$)** | $\begin{bmatrix} -1 & 0 \\ 0 & -1 \end{bmatrix}$ | $x^* = -x, \; y^* = -y$ |

### 1.3 Scaling and Shearing
- **Scaling:**
  $$
  [S] = \begin{bmatrix} s_x & 0 \\ 0 & s_y \end{bmatrix}
  $$
- **Shearing in $X$-direction (by factor $sh_x$):**
  $$
  [Sh_x] = \begin{bmatrix} 1 & 0 \\ sh_x & 1 \end{bmatrix} \implies x^* = x + sh_x \cdot y, \; y^* = y
  $$
- **Shearing in $Y$-direction (by factor $sh_y$):**
  $$
  [Sh_y] = \begin{bmatrix} 1 & sh_y \\ 0 & 1 \end{bmatrix} \implies x^* = x, \; y^* = y + sh_y \cdot x
  $$

### 1.4 Area Distortion Factor
For any $2 \times 2$ matrix $[T] = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$:
$$
\text{Area Distortion Factor} = |\det[T]| = |ad - bc|
$$
$$
\text{Transformed Area} = |\det[T]| \times \text{Original Area}
$$

---

## 2. 2D Homogeneous Coordinates ($3 \times 3$)

Point representation: $[P] = \begin{bmatrix} x & y & 1 \end{bmatrix}$.

### 2.1 2D Translation Matrix
$$
[T(t_x, t_y)] = \begin{bmatrix}
1 & 0 & 0 \\
0 & 1 & 0 \\
t_x & t_y & 1
\end{bmatrix}
$$

### 2.2 Rotation About Arbitrary Point $(x_c, y_c)$
$$
[T] = [T(-x_c, -y_c)] [R_\theta] [T(x_c, y_c)]
$$
$$
[T] = \begin{bmatrix}
\cos\theta & \sin\theta & 0 \\
-\sin\theta & \cos\theta & 0 \\
-x_c(\cos\theta - 1) + y_c\sin\theta & -x_c\sin\theta - y_c(\cos\theta - 1) & 1
\end{bmatrix}
$$

---

## 3. 3D Transformation Matrices ($4 \times 4$)

Point representation: $[P] = \begin{bmatrix} x & y & z & 1 \end{bmatrix}$.

### 3.1 3D Translation & Scaling
- **Translation:**
  $$
  [T(t_x, t_y, t_z)] = \begin{bmatrix}
  1 & 0 & 0 & 0 \\
  0 & 1 & 0 & 0 \\
  0 & 0 & 1 & 0 \\
  t_x & t_y & t_z & 1
  \end{bmatrix}
  $$
- **Scaling:**
  $$
  [S(s_x, s_y, s_z)] = \begin{bmatrix}
  s_x & 0 & 0 & 0 \\
  0 & s_y & 0 & 0 \\
  0 & 0 & s_z & 0 \\
  0 & 0 & 0 & 1
  \end{bmatrix}
  $$

### 3.2 3D Rotations About Coordinate Axes
- **About $X$-axis by $\theta$:**
  $$
  [R_x(\theta)] = \begin{bmatrix}
  1 & 0 & 0 & 0 \\
  0 & \cos\theta & \sin\theta & 0 \\
  0 & -\sin\theta & \cos\theta & 0 \\
  0 & 0 & 0 & 1
  \end{bmatrix}
  $$
- **About $Y$-axis by $\theta$:**
  $$
  [R_y(\theta)] = \begin{bmatrix}
  \cos\theta & 0 & -\sin\theta & 0 \\
  0 & 1 & 0 & 0 \\
  \sin\theta & 0 & \cos\theta & 0 \\
  0 & 0 & 0 & 1
  \end{bmatrix}
  $$
- **About $Z$-axis by $\theta$:**
  $$
  [R_z(\theta)] = \begin{bmatrix}
  \cos\theta & \sin\theta & 0 & 0 \\
  -\sin\theta & \cos\theta & 0 & 0 \\
  0 & 0 & 1 & 0 \\
  0 & 0 & 0 & 1
  \end{bmatrix}
  $$

### 3.3 3D Reflections Through Coordinate Planes
- **In $xy$-plane ($z = 0$):** $[M_{xy}] = \operatorname{diag}(1, 1, -1, 1)$
- **In $yz$-plane ($x = 0$):** $[M_{yz}] = \operatorname{diag}(-1, 1, 1, 1)$
- **In $zx$-plane ($y = 0$):** $[M_{zx}] = \operatorname{diag}(1, -1, 1, 1)$

---

## 4. Projections

### 4.1 Multiview Orthographic Projections
- **Top View ($z = 0$):** $[P_z] = \operatorname{diag}(1, 1, 0, 1)$
- **Front View ($y = 0$):** $[P_y] = \operatorname{diag}(1, 0, 1, 1)$
- **Side View ($x = 0$):** $[P_x] = \operatorname{diag}(0, 1, 1, 1)$

### 4.2 Axonometric Projections

| Type | Condition on Foreshortening Factors |
|:---|:---|
| **Isometric** | $f_x = f_y = f_z = \sqrt{\frac{2}{3}} \approx 0.8165$ |
| **Dimetric** | Exactly two factors equal ($f_x = f_y \neq f_z$) |
| **Trimetric** | All three factors distinct ($f_x \neq f_y \neq f_z$) |

- **Isometric Transformation Matrix:**
  $$
  [T_{\text{iso}}] = [R_y(45^\circ)] [R_x(-\phi)] [P_z] = \begin{bmatrix}
  \frac{1}{\sqrt{2}} & \frac{1}{\sqrt{6}} & 0 & 0 \\
  0 & \sqrt{\frac{2}{3}} & 0 & 0 \\
  \frac{1}{\sqrt{2}} & -\frac{1}{\sqrt{6}} & 0 & 0 \\
  0 & 0 & 0 & 1
  \end{bmatrix}
  $$
  where $\phi = \arcsin\left(\frac{1}{\sqrt{3}}\right) \approx 35.26^\circ$.

### 4.3 Oblique Projections
- **General Oblique Matrix (on $z = 0$):**
  $$
  [P_{\text{obl}}] = \begin{bmatrix}
  1 & 0 & 0 & 0 \\
  0 & 1 & 0 & 0 \\
  f\cos\alpha & f\sin\alpha & 0 & 0 \\
  0 & 0 & 0 & 1
  \end{bmatrix}
  $$
- **Cavalier Projection:** $f = 1.0$ (Full length)
- **Cabinet Projection:** $f = 0.5$ (Half length)

---

## 5. Plane Curves

### 5.1 Parametric Circle
- **Equations:**
  $$
  x(\theta) = r\cos\theta, \quad y(\theta) = r\sin\theta, \quad \theta \in [0, 2\pi]
  $$
- **Incremental Generation:**
  $$
  \begin{bmatrix} x_{k+1} & y_{k+1} \end{bmatrix} = \begin{bmatrix} x_k & y_k \end{bmatrix} \begin{bmatrix} \cos\Delta\theta & \sin\Delta\theta \\ -\sin\Delta\theta & \cos\Delta\theta \end{bmatrix}
  $$

### 5.2 Parametric Parabolas
- **Parabola $y^2 = 4ax$:**
  $$
  x(t) = a t^2, \quad y(t) = 2at \implies \frac{dy}{dx} = \frac{1}{t}
  $$
- **Parabola $x^2 = 4ay$:**
  $$
  x(t) = 2at, \quad y(t) = a t^2 \implies \frac{dy}{dx} = t
  $$
