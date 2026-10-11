---
title: Mathematics for Computer Science-II (Computational Geometry) - Past Year Questions
tags: [pyq, mtc-291, computational-geometry, exam, question-bank]
aliases: [Maths-2 PYQ, Computational Geometry PYQ, MTC-291 Past Year Questions]
subject_code: MTC-291MN
semester: SY-Backlog
credits: 2
type: exam
created: 2026-10-11
updated: 2026-10-11
---

[[00-Dashboard/Home|Home]] | [[03-Backlog/Backlog-Dashboard|Backlog Dashboard]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Mathematics-II-Dashboard|Maths-II Dashboard]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Unit-1|Unit-1]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Unit-2|Unit-2]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Unit-3|Unit-3]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Unit-4|Unit-4]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Formula-Sheet|Formula Sheet]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Solved-Problems|Solved Problems]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Revision|Revision]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/PYQ|PYQ]]

# Past Year Questions & Model Exam Bank - MTC-291MN

> [!important] Exam Blueprint
> **Total Marks:** 35 / 50 (SPPU Pattern) | **Duration:** 2 Hours
> - **Section A:** Short Answer Questions (2 marks each) — Matrix definitions, projection properties, parametric concepts.
> - **Section B:** Long Answer / Numerical Questions (4 or 6 marks each) — Full matrix multiplications, 2D/3D composite transformations, isometric derivations.

---

## Section A: Short Answer Questions (2 Marks Each)

### Unit 1: 2D Transformations & Homogeneous Coordinates
1. **Q:** Why cannot 2D translation be performed using a $2 \times 2$ matrix?
   - **Answer Hint:** Translation involves adding a constant vector ($x^* = x + t_x$). A $2 \times 2$ matrix multiplication can only represent linear combinations without constant terms.
2. **Q:** State the invariance of the midpoint property under 2D transformations.
   - **Answer Hint:** If $M$ is the midpoint of segment $AB$, then $M^* = M[T]$ is the midpoint of the transformed segment $A^*B^*$.
3. **Q:** What is the area of a transformed figure if the original area is $A$ and the transformation matrix is $[T]$?
   - **Answer Hint:** $\text{Transformed Area} = A \times |\det[T]|$.
4. **Q:** Write the transformation matrix for reflection through the line $y = x$.
   - **Answer Hint:** $[M_{y=x}] = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$.

---

### Unit 2: 3D Transformations
5. **Q:** Write the 3D rotation matrix about the $Y$-axis by angle $\theta$.
   - **Answer Hint:** $[R_y(\theta)] = \begin{bmatrix} \cos\theta & 0 & -\sin\theta & 0 \\ 0 & 1 & 0 & 0 \\ \sin\theta & 0 & \cos\theta & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}$.
6. **Q:** Write the matrix for reflection through the $xy$-plane in 3D.
   - **Answer Hint:** $[M_{xy}] = \operatorname{diag}(1, 1, -1, 1)$.
7. **Q:** What is the volume distortion factor of a 3D transformation matrix $[T]$?
   - **Answer Hint:** $|\det[T]|$.

---

### Unit 3: Projections
8. **Q:** Differentiate between Cavalier and Cabinet projections.
   - **Answer Hint:** In Cavalier projection, the receding axis foreshortening factor is $f = 1$ (full scale); in Cabinet projection, $f = 0.5$ (half scale).
9. **Q:** What is the foreshortening factor in Isometric projection?
   - **Answer Hint:** $f_x = f_y = f_z = \sqrt{\frac{2}{3}} \approx 0.8165$.
10. **Q:** Distinguish between Isometric, Dimetric, and Trimetric projections.
    - **Answer Hint:** Isometric: all 3 foreshortening factors equal; Dimetric: exactly two equal; Trimetric: all three distinct.

---

### Unit 4: Plane Curves
11. **Q:** State any two advantages of parametric representation of curves over non-parametric representation.
    - **Answer Hint:** 1. Naturally handles vertical tangents without infinite slope. 2. Effortlessly represents closed loops and multi-valued curves.
12. **Q:** Write the parametric equations of the parabola $y^2 = 4ax$.
    - **Answer Hint:** $x(t) = at^2, \; y(t) = 2at$.
13. **Q:** Write down the incremental recurrence relation for circle generation using matrix rotation.
    - **Answer Hint:** $[x_{k+1} \quad y_{k+1}] = [x_k \quad y_k] \begin{bmatrix} \cos\Delta\theta & \sin\Delta\theta \\ -\sin\Delta\theta & \cos\Delta\theta \end{bmatrix}$.

---

## Section B: Long Answer / Numerical Questions (4 or 6 Marks Each)

### Unit 1: 2D Transformations
1. **Q (4 Marks):** A triangle has vertices $A(1, 2), B(4, 2), C(4, 6)$. Find its transformed coordinates after:
   1. Scaling by $s_x = 2, s_y = 0.5$.
   2. Reflection through the $y$-axis.
2. **Q (6 Marks):** Find the composite transformation matrix for rotating an object by $45^\circ$ counterclockwise about the point $P(2, 3)$. Apply it to find the new coordinates of $Q(5, 7)$.
3. **Q (4 Marks):** A unit square is transformed by $[T] = \begin{bmatrix} 2 & 1 \\ 3 & 4 \end{bmatrix}$. Find:
   1. The coordinates of the transformed figure.
   2. The area of the transformed figure.
   3. Whether orientation is preserved or reversed.
4. **Q (4 Marks):** Prove that parallel lines remain parallel after any 2D affine transformation.

---

### Unit 2: 3D Transformations
5. **Q (6 Marks):** Derive the composite transformation matrix for rotating a 3D object by angle $\theta$ about a line parallel to the $Z$-axis passing through the point $(x_0, y_0, 0)$.
6. **Q (4 Marks):** A 3D triangle has vertices $A(0, 0, 0), B(1, 1, 1), C(2, 0, 1)$. Find its coordinates after:
   1. Translation by vector $\vec{v} = [1 \quad 2 \quad 3]$.
   2. Followed by reflection through the $yz$-plane.
7. **Q (4 Marks):** Find the coordinates of point $P(1, 2, 3)$ after rotation by $90^\circ$ counterclockwise about the $X$-axis.

---

### Unit 3: Projections
8. **Q (6 Marks):** Derive the transformation matrix for an **Isometric projection** onto the $z = 0$ plane. Show that all three foreshortening factors are equal to $\sqrt{2/3}$.
9. **Q (4 Marks):** A line segment joins $A(2, 3, 4)$ and $B(5, 6, 7)$. Find its oblique projection onto the $z = 0$ plane using:
   1. Cavalier projection with $\alpha = 45^\circ$.
   2. Cabinet projection with $\alpha = 45^\circ$.
10. **Q (4 Marks):** Explain Multiview orthographic projections and state the projection matrices for front, top, and side elevations.

---

### Unit 4: Plane Curves
11. **Q (4 Marks):** Explain the incremental matrix algorithm for generating points along a circle of radius $r$.
12. **Q (4 Marks):** For the parabola $y^2 = 8x$, write the parametric equations and compute 5 uniformly spaced points on the curve for parameter $t \in [0, 2]$. Compute the slope $\frac{dy}{dx}$ at $t = 1$.
13. **Q (4 Marks):** Discuss the limitations of explicit and implicit curve representations in CAD systems.
