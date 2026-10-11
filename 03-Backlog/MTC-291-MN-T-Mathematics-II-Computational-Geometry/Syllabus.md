---
title: Syllabus - MTC-291MN Computational Geometry
tags: [syllabus, mtc-291, computational-geometry, mathematics, sy-cs]
aliases: [MTC-291 Syllabus, Computational Geometry Syllabus]
subject_code: MTC-291MN
semester: SY-Backlog
credits: 2
type: syllabus
created: 2026-10-11
updated: 2026-10-11
---

[[00-Dashboard/Home|Home]] | [[03-Backlog/Backlog-Dashboard|Backlog Dashboard]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Mathematics-II-Dashboard|Maths-II Dashboard]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Unit-1|Unit-1]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Unit-2|Unit-2]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Unit-3|Unit-3]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Unit-4|Unit-4]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Formula-Sheet|Formula Sheet]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Solved-Problems|Solved Problems]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Revision|Revision]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/PYQ|PYQ]]

# Syllabus: MTC-291MN Mathematics for Computer Science-II (Computational Geometry)

> [!important] Course Identity
> - **Course Code:** MTC-291MN
> - **Title:** Mathematics for Computer Science-II (Computational Geometry)
> - **Pattern:** NEP-2020 Minor Course
> - **Credits:** 02 (Theory) — 30 Contact Hours
> - **Evaluation:** Continuous Assessment (Internal) + End Semester Examination (SPPU)

---

## Course Outcomes (COs)
Upon successful completion of this course, students will be able to:
1. **Understand fundamental concepts and mathematical representations** of two-dimensional transformations, including translation, rotation, scaling, reflection, and shearing.
2. **Apply transformation matrices** to perform and combine 2D geometric transformations on points, lines, and simple shapes using homogeneous coordinates.
3. **Analyze three-dimensional transformations** such as scaling, shearing, reflection, and rotation about coordinate axes and planes, and their application in object manipulation.
4. **Construct and interpret different types of projections**, including orthographic, axonometric, and oblique projections, for visualizing 3D objects on 2D planes.
5. **Develop parametric representations** of common plane curves such as circles and parabolas, and generate these curves through mathematical methods.
6. **Demonstrate the ability to integrate** multiple transformation techniques and projections to solve basic computer graphics problems involving geometric modeling.

---

## Detailed Course Content

### Unit 1: Two Dimensional Transformations (10 Hours)
- **1.1 Introduction:** Role of geometric transformations in Computer Graphics and CAD.
- **1.2 Representation of Points:**
  - Row vector convention $[x \quad y]$ (Rogers & Adams standard) versus column vector convention.
  - Position vectors of geometric figures represented as matrices.
- **1.3 Transformations and Matrices:**
  - Generalized $2 \times 2$ transformation matrix $[T] = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$.
- **1.4 Transformation of Points:** $[x^* \quad y^*] = [x \quad y] [T]$.
- **1.5 Transformation of Straight Lines:** Line segment preservation; transformation of end-points yields the transformed line.
- **1.6 Midpoint Transformation:** The midpoint of a line segment transforms into the midpoint of the transformed line segment.
- **1.7 Transformation of Parallel Lines:** Parallel lines remain parallel after linear transformation.
- **1.8 Transformation of Intersecting Lines:** The point of intersection transforms into the point of intersection of the transformed lines.
- **1.9 Elementary 2D Transformations:**
  - **Rotation:** Rotation about origin by angle $\theta$ (anticlockwise):
    $$
    [R_\theta] = \begin{bmatrix} \cos\theta & \sin\theta \\ -\sin\theta & \cos\theta \end{bmatrix}
    $$
  - **Reflection:**
    - Reflection through $x$-axis: $\begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}$
    - Reflection through $y$-axis: $\begin{bmatrix} -1 & 0 \\ 0 & 1 \end{bmatrix}$
    - Reflection through line $y = x$: $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$
    - Reflection through line $y = -x$: $\begin{bmatrix} 0 & -1 \\ -1 & 0 \end{bmatrix}$
    - Reflection through origin: $\begin{bmatrix} -1 & 0 \\ 0 & -1 \end{bmatrix}$
  - **Scaling:** Uniform and non-uniform scaling matrix $[S] = \begin{bmatrix} s_x & 0 \\ 0 & s_y \end{bmatrix}$.
  - **Shearing:**
    - Shear in $x$-direction: $[Sh_x] = \begin{bmatrix} 1 & 0 \\ sh_x & 1 \end{bmatrix}$
    - Shear in $y$-direction: $[Sh_y] = \begin{bmatrix} 1 & sh_y \\ 0 & 1 \end{bmatrix}$
- **1.10 Combined Transformations:** Concatenation of matrices; matrix multiplication order $[T] = [T_1][T_2] \neq [T_2][T_1]$.
- **1.11 Transformation of a Unit Square:** Area distortion factor given by the determinant $\det[T] = ad - bc$.
- **1.12 Solid Body Transformations:** Rigid body transformations (rotations and translations); preservation of lengths and angles ($\det[T] = \pm 1$).
- **1.13 Translations and Homogeneous Coordinates:**
  - Introduction of homogeneous coordinates $[x \quad y \quad 1]$.
  - General $3 \times 3$ transformation matrix:
    $$
    [T] = \begin{bmatrix} a & b & 0 \\ c & d & 0 \\ t_x & t_y & 1 \end{bmatrix}
    $$
  - Translation matrix $[T] = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ t_x & t_y & 1 \end{bmatrix}$.
  - Rotation about an arbitrary point $(x_c, y_c)$.

---

### Unit 2: Three Dimensional Transformations (07 Hours)
- **2.1 Introduction:** 3D coordinates, right-handed system, 3D homogeneous coordinates $[x \quad y \quad z \quad 1]$.
- **2.2 3D Elementary Transformations:**
  - **3D Scaling:** $[S] = \operatorname{diag}(s_x, s_y, s_z, 1)$.
  - **3D Shearing:** Shearing in coordinate planes.
  - **3D Rotation About Coordinate Axes:**
    - About $X$-axis:
      $$
      [R_x(\theta)] = \begin{bmatrix} 1 & 0 & 0 & 0 \\ 0 & \cos\theta & \sin\theta & 0 \\ 0 & -\sin\theta & \cos\theta & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}
      $$
    - About $Y$-axis:
      $$
      [R_y(\theta)] = \begin{bmatrix} \cos\theta & 0 & -\sin\theta & 0 \\ 0 & 1 & 0 & 0 \\ \sin\theta & 0 & \cos\theta & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}
      $$
    - About $Z$-axis:
      $$
      [R_z(\theta)] = \begin{bmatrix} \cos\theta & \sin\theta & 0 & 0 \\ -\sin\theta & \cos\theta & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}
      $$
  - **3D Reflection Through Coordinate Planes:**
    - Reflection in $xy$-plane ($z = 0$): $\operatorname{diag}(1, 1, -1, 1)$.
    - Reflection in $yz$-plane ($x = 0$): $\operatorname{diag}(-1, 1, 1, 1)$.
    - Reflection in $zx$-plane ($y = 0$): $\operatorname{diag}(1, -1, 1, 1)$.
  - **3D Translation:**
    $$
    [T] = \begin{bmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ t_x & t_y & t_z & 1 \end{bmatrix}
    $$
- **2.3 Multiple Transformations in 3D:** Order of operations, composite matrix derivation.
- **2.4 Rotation About an Axis Parallel to Coordinate Axes:** Composite steps (Translate to axis $\to$ Rotate $\to$ Inverse Translate).
- **2.5 Reflection Through Coordinate Planes and Arbitrary Planes.**

---

### Unit 3: Projections (07 Hours)
- **3.1 Orthographic Projections:**
  - Definition, projectors perpendicular to the projection plane.
  - Multiview orthographic projections:
    - Front elevation (project on $xz$ or $yz$-plane).
    - Top view / plan (project on $xy$-plane).
    - Side elevation (project on $yz$-plane).
- **3.2 Axonometric Projections:**
  - Characteristics: Object rotated and tilted so multiple principal faces are visible.
  - **Isometric Projection:** All three foreshortening factors equal ($f_x = f_y = f_z = \sqrt{2/3} \approx 0.8165$). Rotation about $Y$-axis by $\pm 45^\circ$ followed by rotation about $X$-axis by $\pm \arcsin(\tan 30^\circ) \approx \pm 35.26^\circ$.
  - **Dimetric Projection:** Exactly two foreshortening factors equal.
  - **Trimetric Projection:** All three foreshortening factors distinct.
- **3.3 Oblique Projections:**
  - Projectors are parallel to each other but oblique (not perpendicular) to the projection plane.
  - Matrix formulation with angle $\alpha$ and foreshortening factor $f$:
    - **Cavalier Projection:** $f = 1$ (full length preserved along receding axis, $\alpha = 45^\circ$).
    - **Cabinet Projection:** $f = 0.5$ (half length along receding axis, $\alpha = 45^\circ$ or $63.4^\circ$).
- **3.4 Applications of Projection:** Technical drawing, architectural CAD, computer games.

---

### Unit 4: Plane Curves (06 Hours)
- **4.1 Introduction to Curves:** Role of curves in geometric modeling.
- **4.2 Curve Representation:**
  - Explicit non-parametric representation: $y = f(x)$.
  - Implicit non-parametric representation: $F(x, y) = 0$.
  - Parametric representation: $P(t) = [x(t) \quad y(t)]$, where $t \in [t_{\min}, t_{\max}]$.
- **4.3 Parametric Curves:**
  - Advantages: Handles vertical tangents (infinite slopes), closed loops, parameter normalization to $t \in [0, 1]$, coordinate system independence.
- **4.4 Parametric Representation and Generation of a Circle:**
  - Standard circle $x^2 + y^2 = r^2$:
    $$
    x(\theta) = r\cos\theta, \quad y(\theta) = r\sin\theta, \quad 0 \leq \theta \leq 2\pi
    $$
  - Incremental generation algorithm using rotation matrix.
- **4.5 Parametric Representation and Generation of a Parabola:**
  - Standard parabola $y^2 = 4ax$:
    $$
    x(t) = a t^2, \quad y(t) = 2at, \quad -\infty < t < \infty
    $$
  - Standard parabola $x^2 = 4ay$:
    $$
    x(t) = 2at, \quad y(t) = a t^2
    $$
  - Point generation and segment plotting algorithms.

---

## Prescribed Textbooks & References

### Prescribed Text Book:
1. **Mathematical Elements for Computer Graphics**, by David F. Rogers and J. Alan Adams, McGraw Hill International Edition.
   - *Chapter 1:* Sections 2-1 to 2.14
   - *Chapter 2:* Sections 3.1 to 3.7
   - *Chapter 3:* Section 3.12 (Projections)
   - *Chapter 4:* Sections 4.1, 4.2, 4.6

### Reference Books:
1. **Computer Graphics (Schaum's Outline Series)**, by Zhigang Xiang and Roy A. Plastock, McGraw-Hill.
2. **Computer Graphics Handbook**, by Michael E. Mortenson, Industrial Press Inc.
