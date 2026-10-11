---
title: Unit 3 - Projections
tags: [mathematics, mtc-291, unit-3, computational-geometry, projections, orthographic, axonometric, isometric, oblique, cavalier, cabinet]
aliases: [Projections, Axonometric Projections, Isometric Projection, MTC-291 Unit 3]
unit: 3
hours: 7
subject_code: MTC-291MN
semester: SY-Backlog
credits: 2
created: 2026-10-11
updated: 2026-10-11
---

[[00-Dashboard/Home|Home]] | [[03-Backlog/Backlog-Dashboard|Backlog Dashboard]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Mathematics-II-Dashboard|Maths-II Dashboard]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Unit-1|Unit-1]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Unit-2|Unit-2]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Unit-3|Unit-3]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Unit-4|Unit-4]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Formula-Sheet|Formula Sheet]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Solved-Problems|Solved Problems]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/Revision|Revision]] | [[03-Backlog/MTC-291-MN-T-Mathematics-II-Computational-Geometry/PYQ|PYQ]]

# Unit 3 - Projections

> [!important] Unit Overview
> **Hours:** 07 | **Exam Weightage:** ~25% (approx. 10–12 marks)
> **Topics:** Taxonomy of Projections, Orthographic Projections (Multiview: Top, Front, Side), Axonometric Projections (Isometric, Dimetric, Trimetric), Oblique Projections (Cavalier, Cabinet), Foreshortening Factors, and Practical Applications.

---

## Learning Objectives
By the end of this unit, you should be able to:
- [ ] Classify parallel vs perspective projections and identify projection components (center of projection, projectors, projection plane).
- [ ] Derive transformation matrices for **multiview orthographic projections** on principal coordinate planes.
- [ ] Explain **axonometric projections** and derive the rotation angles and foreshortening factor for **Isometric projection** ($f = \sqrt{2/3} \approx 0.8165$).
- [ ] Differentiate between **Isometric, Dimetric, and Trimetric** projections based on foreshortening factors.
- [ ] Construct transformation matrices for **Oblique projections**, identifying **Cavalier ($f = 1$)** and **Cabinet ($f = 0.5$)** variations.

---

## 3.1 Taxonomy of Graphic Projections

A projection maps a 3-dimensional geometric object defined in coordinate space $(x, y, z)$ onto a 2-dimensional planar display surface (projection plane or view plane).

```mermaid
graph TD
    P["Graphic Projections"] --> PP["Perspective Projection<br>(Center of Projection at finite distance)"]
    P --> PL["Parallel Projection<br>(Center of Projection at infinity)"]
    
    PL --> OR["Orthographic Projection<br>(Projectors ⊥ View Plane)"]
    PL --> OB["Oblique Projection<br>(Projectors oblique to View Plane)"]
    
    OR --> MV["Multiview Orthographic<br>(Front, Top, Side Views)"]
    OR --> AX["Axonometric<br>(Tilted/Rotated Views)"]
    
    AX --> ISO["Isometric (f_x = f_y = f_z)"]
    AX --> DIM["Dimetric (two f equal)"]
    AX --> TRI["Trimetric (all three f distinct)"]
    
    OB --> CAV["Cavalier (f = 1.0)"]
    OB --> CAB["Cabinet (f = 0.5)"]
```

---

## 3.2 Orthographic Projections

In an **Orthographic Projection**, the projectors (lines of projection) are parallel to each other and **perpendicular (orthogonal)** to the projection plane.

### Multiview Orthographic Projections
When the projection plane is parallel to one of the principal coordinate planes, the projection produces standard architectural/engineering views:

1. **Top View (Plan) — Projection onto the $xy$-plane ($z = 0$):**
   $$
   [P_{z=0}] = \begin{bmatrix}
   1 & 0 & 0 & 0 \\
   0 & 1 & 0 & 0 \\
   0 & 0 & 0 & 0 \\
   0 & 0 & 0 & 1
   \end{bmatrix} \implies [x \quad y \quad z \quad 1][P_{z=0}] = [x \quad y \quad 0 \quad 1]
   $$

2. **Front View (Elevation) — Projection onto the $xz$-plane ($y = 0$):**
   $$
   [P_{y=0}] = \begin{bmatrix}
   1 & 0 & 0 & 0 \\
   0 & 0 & 0 & 0 \\
   0 & 0 & 1 & 0 \\
   0 & 0 & 0 & 1
   \end{bmatrix} \implies [x \quad y \quad z \quad 1][P_{y=0}] = [x \quad 0 \quad z \quad 1]
   $$

3. **Side View (Elevation) — Projection onto the $yz$-plane ($x = 0$):**
   $$
   [P_{x=0}] = \begin{bmatrix}
   0 & 0 & 0 & 0 \\
   0 & 1 & 0 & 0 \\
   0 & 0 & 1 & 0 \\
   0 & 0 & 0 & 1
   \end{bmatrix} \implies [x \quad y \quad z \quad 1][P_{x=0}] = [0 \quad y \quad z \quad 1]
   $$

---

## 3.3 Axonometric Projections

An **Axonometric Projection** is an orthographic parallel projection where the object is rotated and tilted relative to the projection plane so that **three adjacent principal faces are displayed simultaneously**.

### Foreshortening Factors
When a line parallel to a principal axis is projected, its projected length is shorter than its true length. The ratio of projected length to true length is called the **foreshortening factor** ($f_x, f_y, f_z$).

Axonometric projections are classified into three types based on these factors:
- **Isometric Projection:** All three foreshortening factors are equal:
  $$
  f_x = f_y = f_z
  $$
- **Dimetric Projection:** Exactly two foreshortening factors are equal:
  $$
  f_x = f_y \neq f_z \quad \text{or} \quad f_x = f_z \neq f_y
  $$
- **Trimetric Projection:** All three foreshortening factors are distinct:
  $$
  f_x \neq f_y \neq f_z
  $$

---

## 3.4 Isometric Projection (Detailed Derivation)

Isometric (meaning "equal measure") projection is the most commonly used axonometric projection. All three coordinate axes appear equally foreshortened and spaced at $120^\circ$ angles relative to each other on the 2D plane.

### Two-Step Rotation Derivation
To project onto the $xy$-plane ($z = 0$) isometrically:

```mermaid
graph LR
    Step1["1. Rotate about Y-axis by θ = 45° (R_y(45°))"] --> Step2["2. Rotate about X-axis by φ ≈ -35.26° (R_x(φ))"]
    Step2 --> Step3["3. Orthographic projection onto z = 0 (P_z)"]
```

#### Step 1: Rotation about $Y$-axis by $\theta = 45^\circ$
$$
[R_y(45^\circ)] = \begin{bmatrix}
\cos 45^\circ & 0 & -\sin 45^\circ & 0 \\
0 & 1 & 0 & 0 \\
\sin 45^\circ & 0 & \cos 45^\circ & 0 \\
0 & 0 & 0 & 1
\end{bmatrix} = \begin{bmatrix}
\frac{1}{\sqrt{2}} & 0 & -\frac{1}{\sqrt{2}} & 0 \\
0 & 1 & 0 & 0 \\
\frac{1}{\sqrt{2}} & 0 & \frac{1}{\sqrt{2}} & 0 \\
0 & 0 & 0 & 1
\end{bmatrix}
$$

#### Step 2: Rotation about $X$-axis by angle $\phi$
To make the three axes equally foreshortened, the angle $\phi$ must satisfy:
$$
\sin^2\phi = \frac{1}{3} \iff \sin\phi = \frac{1}{\sqrt{3}} \implies \phi = \arcsin\left(\frac{1}{\sqrt{3}}\right) \approx 35.264^\circ = 35^\circ 16'
$$
Hence:
$$
\cos\phi = \sqrt{1 - \sin^2\phi} = \sqrt{\frac{2}{3}}
$$
Rotation matrix (tilting by $-\phi$):
$$
[R_x(-\phi)] = \begin{bmatrix}
1 & 0 & 0 & 0 \\
0 & \sqrt{\frac{2}{3}} & -\frac{1}{\sqrt{3}} & 0 \\
0 & \frac{1}{\sqrt{3}} & \sqrt{\frac{2}{3}} & 0 \\
0 & 0 & 0 & 1
\end{bmatrix}
$$

#### Step 3: Orthographic Projection on $z = 0$
$$
[P_z] = \begin{bmatrix}
1 & 0 & 0 & 0 \\
0 & 1 & 0 & 0 \\
0 & 0 & 0 & 0 \\
0 & 0 & 0 & 1
\end{bmatrix}
$$

#### Composite Isometric Transformation Matrix
Multiplying $[T_{\text{iso}}] = [R_y(45^\circ)] [R_x(-\phi)] [P_z]$:

> [!important] Isometric Projection Matrix
> $$
> [T_{\text{iso}}] = \begin{bmatrix}
> \frac{1}{\sqrt{2}} & \frac{1}{\sqrt{6}} & 0 & 0 \\
> 0 & \sqrt{\frac{2}{3}} & 0 & 0 \\
> \frac{1}{\sqrt{2}} & -\frac{1}{\sqrt{6}} & 0 & 0 \\
> 0 & 0 & 0 & 1
> \end{bmatrix}
> $$

### Foreshortening Factor in Isometric Projection
Transforming unit vectors along the coordinate axes:
- Unit vector along $X$: $\begin{bmatrix} 1 & 0 & 0 & 0 \end{bmatrix} [T_{\text{iso}}] = \begin{bmatrix} \frac{1}{\sqrt{2}} & \frac{1}{\sqrt{6}} & 0 & 0 \end{bmatrix}$
  Length: $\sqrt{\left(\frac{1}{\sqrt{2}}\right)^2 + \left(\frac{1}{\sqrt{6}}\right)^2} = \sqrt{\frac{1}{2} + \frac{1}{6}} = \sqrt{\frac{4}{6}} = \sqrt{\frac{2}{3}} \approx 0.8165$
- Unit vector along $Y$: $\begin{bmatrix} 0 & 1 & 0 & 0 \end{bmatrix} [T_{\text{iso}}] = \begin{bmatrix} 0 & \sqrt{\frac{2}{3}} & 0 & 0 \end{bmatrix}$
  Length: $\sqrt{\frac{2}{3}} \approx 0.8165$
- Unit vector along $Z$: $\begin{bmatrix} 0 & 0 & 1 & 0 \end{bmatrix} [T_{\text{iso}}] = \begin{bmatrix} \frac{1}{\sqrt{2}} & -\frac{1}{\sqrt{6}} & 0 & 0 \end{bmatrix}$
  Length: $\sqrt{\frac{1}{2} + \frac{1}{6}} = \sqrt{\frac{2}{3}} \approx 0.8165$

> [!tip] Isometric Scale Ratio
> $$
> f_x = f_y = f_z = \sqrt{\frac{2}{3}} \approx 0.8165 \quad (\approx 81.65\%)
> $$

---

## 3.5 Oblique Projections

In an **Oblique Projection**, the projectors are parallel to each other, but make an **oblique angle $\theta \neq 90^\circ$** with the projection plane.

Faces parallel to the projection plane are rendered in **true size and shape** without distortion. Only the receding depth dimension is distorted.

### Oblique Projection Matrix Formulation
Projecting onto the plane $z = 0$, the $x$ and $y$ coordinates are shifted proportionally to $z$:
$$
\begin{aligned}
x^* &= x + z \cdot f \cos\alpha \\
y^* &= y + z \cdot f \sin\alpha \\
z^* &= 0
\end{aligned}
$$
where:
- $\alpha$ is the angle that the receding axis makes with the horizontal ($x$-axis) in the projection plane (commonly $30^\circ$ or $45^\circ$).
- $f$ is the **foreshortening factor** along the receding axis.

> [!important] General Oblique Projection Matrix
> $$
> [P_{\text{oblique}}] = \begin{bmatrix}
> 1 & 0 & 0 & 0 \\
> 0 & 1 & 0 & 0 \\
> f\cos\alpha & f\sin\alpha & 0 & 0 \\
> 0 & 0 & 0 & 1
> \end{bmatrix}
> $$

### Special Cases: Cavalier vs Cabinet Projections

| Parameter | Cavalier Projection | Cabinet Projection |
|:---|:---|:---|
| **Foreshortening Factor ($f$)** | **$f = 1.0$ (Full length)** | **$f = 0.5$ (Half length)** |
| **Receding Angle ($\alpha$)** | Commonly $45^\circ$ or $30^\circ$ | Commonly $45^\circ$ or $63.4^\circ$ |
| **Visual Appearance** | Appears unnaturally elongated in depth | Appears more realistic and natural |
| **Matrix ($\alpha = 45^\circ$)** | $\begin{bmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ \frac{\sqrt{2}}{2} & \frac{\sqrt{2}}{2} & 0 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}$ | $\begin{bmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ \frac{\sqrt{2}}{4} & \frac{\sqrt{2}}{4} & 0 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}$ |
| **Ease of Measurement** | Full scale along all three axes | Requires scaling receding dimensions by $2$ |

---

## 3.6 Applications of Projections

- **Engineering Drawings & Blueprints:** Multiview orthographic projections ensure precise dimensional measurements without perspective distortion.
- **Architectural Drawings:** Axonometric and isometric projections provide visual clarity of 3D spatial arrangements while maintaining measurable scale ratios.
- **CAD Software & Video Games:** Oblique and isometric projections allow rendering 3D worlds on 2D screens without vanishing point perspective recalculations.
