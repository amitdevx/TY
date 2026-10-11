---
title: Mathematics for Computer Science-II (Computational Geometry) - Revision Notes
tags: [revision, mtc-291, computational-geometry, exam-prep, quick-reference]
aliases: [Maths-2 Revision, Computational Geometry Revision, MTC-291 Revision]
subject_code: MTC-291MN
semester: SY-Backlog
credits: 2
type: revision
created: 2026-10-11
updated: 2026-10-11
---

[[00-Dashboard/Home|Home]] | [[03-Backlog/Backlog-Dashboard|Backlog Dashboard]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Mathematics-II-Dashboard|Maths-II Dashboard]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Unit-1|Unit-1]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Unit-2|Unit-2]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Unit-3|Unit-3]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Unit-4|Unit-4]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Formula-Sheet|Formula Sheet]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Solved-Problems|Solved Problems]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Revision|Revision]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/PYQ|PYQ]]

# MTC-291MN Computational Geometry - Lightning Revision Notes

> [!important] Exam Day High-Yield Cram Sheet
> Read this note 2 hours before the exam to lock in all matrix orientations, rotation angle signs, projection foreshortening values, and curve parametric formulas.

---

## ⚡ UNIT 1 LIGHTNING RECAP: 2D Transformations

### Core Concepts in 3 Lines
1. **Row Vector Convention:** Points are row vectors $[x \quad y]$; matrices multiply from the **right**: $[P^*] = [P][T]$.
2. **Invariance Laws:** Midpoint and parallelism are invariant under any linear/affine transformation.
3. **Area Distortion & Determinant:** Transformed Area $= |\det[T]| \times \text{Original Area}$.
   - $\det[T] > 0$: Orientation preserved.
   - $\det[T] < 0$: Orientation reversed (Reflection).
   - $\det[T] = 1$: Area-preserving transformation.

### Common Traps & Exam Pitfalls
- ⚠️ **Sign in 2D Rotation Matrix:**
  $$
  [R_\theta] = \begin{bmatrix} \cos\theta & \sin\theta \\ -\sin\theta & \cos\theta \end{bmatrix}
  $$
  Notice that $-\sin\theta$ is at row 2, col 1! (This is because of row vectors: $x^* = x\cos\theta - y\sin\theta$).
- ⚠️ **Order of Multiplications:** If an operation says "Scale by $S$ followed by rotation $R$ and translation $T$":
  $$
  [T_{\text{composite}}] = [S] [R] [T]
  $$
  Always multiply from left to right in chronological order!

---

## ⚡ UNIT 2 LIGHTNING RECAP: 3D Transformations

### Core Matrix Signatures
- **3D Rotation about $X$:** $x$ unchanged, $\begin{bmatrix}\cos\theta & \sin\theta \\ -\sin\theta & \cos\theta\end{bmatrix}$ in $yz$.
- **3D Rotation about $Y$:** $y$ unchanged, $-\sin\theta$ in row 1, col 3, and $+\sin\theta$ in row 3, col 1!
- **3D Rotation about $Z$:** $z$ unchanged, identical to 2D rotation.
- **Rotation about parallel axis:** Always follow the 3-step sequence:
  1. Translate axis to coordinate axis.
  2. Rotate about coordinate axis.
  3. Translate back to original axis.

---

## ⚡ UNIT 3 LIGHTNING RECAP: Projections

### Quick Comparison Matrix

| Projection Type | Projectors Relative to Plane | Key Parameters & Foreshortening | Primary Feature |
|:---|:---:|:---|:---|
| **Orthographic Multiview** | Perpendicular ($90^\circ$) | $f_x = 1, f_y = 1$ (on $z=0$) | True size on principal planes; loses 3D depth |
| **Isometric (Axonometric)** | Perpendicular ($90^\circ$) | **$f_x = f_y = f_z = \sqrt{\frac{2}{3}} \approx 0.8165$** <br> $\theta = 45^\circ$, $\phi \approx 35.26^\circ$ | All 3 axes equally foreshortened, $120^\circ$ apart |
| **Dimetric** | Perpendicular ($90^\circ$) | Two factors equal ($f_x = f_y \neq f_z$) | Two axes equally foreshortened |
| **Trimetric** | Perpendicular ($90^\circ$) | All three factors distinct | Maximum visual flexibility |
| **Cavalier (Oblique)** | Oblique ($\theta \neq 90^\circ$) | **$f = 1.0$ (Full length)**, $\alpha = 45^\circ$ | Full scale on receding axis; depth elongated |
| **Cabinet (Oblique)** | Oblique ($\theta \neq 90^\circ$) | **$f = 0.5$ (Half length)**, $\alpha = 45^\circ$ | Half scale on receding axis; natural appearance |

### Critical Exam Numbers to Memorize
- Isometric rotation angles: $\theta = \pm 45^\circ$, $\phi = \arcsin\left(\frac{1}{\sqrt{3}}\right) \approx 35.264^\circ = 35^\circ 16'$.
- Isometric foreshortening factor: $\sqrt{2/3} \approx 0.8165$ (or $81.65\%$).

---

## ⚡ UNIT 4 LIGHTNING RECAP: Plane Curves

### Parametric Formulas at a Glance
- **Circle $x^2 + y^2 = r^2$:**
  $$
  x(\theta) = r\cos\theta, \quad y(\theta) = r\sin\theta, \quad \theta \in [0, 2\pi]
  $$
- **Incremental Circle Matrix:**
  $$
  [x_{k+1} \quad y_{k+1}] = [x_k \quad y_k] \begin{bmatrix} \cos\Delta\theta & \sin\Delta\theta \\ -\sin\Delta\theta & \cos\Delta\theta \end{bmatrix}
  $$
- **Parabola $y^2 = 4ax$:**
  $$
  x(t) = a t^2, \quad y(t) = 2at \implies \frac{dy}{dx} = \frac{1}{t}
  $$
- **Parabola $x^2 = 4ay$:**
  $$
  x(t) = 2at, \quad y(t) = a t^2 \implies \frac{dy}{dx} = t
  $$

### Why Parametric? (Quick 3 Points)
1. **No infinite slope breakdown:** Handles vertical tangents where $\frac{dy}{dx} \to \infty$ without division by zero.
2. **Handles closed loops:** Easily represents circles and ellipses with single-valued functions.
3. **Transformation invariance:** Transforming curves only requires transforming control/display points.
