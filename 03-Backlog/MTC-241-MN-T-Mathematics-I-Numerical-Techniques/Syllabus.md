---
title: Syllabus - MTC-241MN Numerical Techniques
tags: [syllabus, mtc-241, numerical-techniques, mathematics, sy-cs]
aliases: [MTC-241 Syllabus, Numerical Techniques Syllabus]
subject_code: MTC-241MN
semester: SY-Backlog
credits: 2
type: syllabus
created: 2026-10-11
updated: 2026-10-11
---

[[00-Dashboard/Home|Home]] | [[03-Backlog/Backlog-Dashboard|Backlog Dashboard]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Mathematics-I-Dashboard|Maths-I Dashboard]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Unit-1|Unit-1]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Unit-2|Unit-2]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Unit-3|Unit-3]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Unit-4|Unit-4]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Formula-Sheet|Formula Sheet]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Solved-Problems|Solved Problems]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/Revision|Revision]] | [[03-Backlog/MTC-241-MN-T-Mathematics-I-Numerical-Techniques/PYQ|PYQ]]

# Syllabus: MTC-241MN Mathematics for Computer Science-I (Numerical Techniques)

> [!important] Course Identity
> - **Course Code:** MTC-241MN
> - **Title:** Mathematics for Computer Science-I (Numerical Techniques)
> - **Pattern:** NEP-2020 Minor Course
> - **Credits:** 02 (Theory) — 30 Contact Hours
> - **Evaluation:** Continuous Assessment (Internal) + End Semester Examination (SPPU)

---

## Course Outcomes (COs)
Upon successful completion of this course, students will be able to:
1. **Understand and apply numerical methods** to solve algebraic and transcendental equations, including bisection, false position, and Newton-Raphson methods, with an emphasis on error analysis and convergence.
2. **Develop a strong foundation in finite difference concepts**, including forward, backward, central, and other difference operators, and understand their roles in numerical approximation.
3. **Apply interpolation techniques** for estimating intermediate values, using Newton's Gregory formulas, Lagrange's interpolation, and divided differences.
4. **Utilize numerical integration methods** such as the trapezoidal rule, Simpson's one-third rule, and Simpson's three-eighth rule to approximate definite integrals.
5. **Solve ordinary differential equations numerically** using Euler's method, Euler's modified method, and Runge-Kutta methods, understanding their accuracy and applicability.
6. **Analyze efficiency, accuracy, and limitations** of various numerical methods, enabling selection of appropriate techniques for solving real-world mathematical problems.

---

## Detailed Course Content

### Unit 1: Algebraic and Transcendental Equations (06 Hours)
- **1.1 Errors:**
  - Significant digits, rounding-off rules
  - Inherent errors, truncation errors, round-off errors
  - Absolute error ($E_a = |x - x^*|$), Relative error ($E_r = \frac{|x - x^*|}{|x|}$), Percentage error ($E_p = E_r \times 100\%$)
- **1.2 Bisection Method:**
  - Intermediate Value Theorem foundation ($f(a) \cdot f(b) < 0$)
  - Iteration scheme $x_{n} = \frac{a_n + b_n}{2}$
  - Convergence guarantees, rate of convergence (order 1)
- **1.3 False Position Method (Regula-Falsi):**
  - Linear chord approximation formula:
    $$
    x = \frac{a f(b) - b f(a)}{f(b) - f(a)}
    $$
  - Comparison with Bisection method, order of convergence
- **1.4 Newton-Raphson Method:**
  - Taylor series derivation, tangent line approximation:
    $$
    x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}
    $$
  - Condition of convergence: $|f(x) \cdot f''(x)| < [f'(x)]^2$
  - Order of convergence: Quadratic (Order 2)
  - Failure criteria (when $f'(x_n) \approx 0$, oscillation, local extrema)

---

### Unit 2: Calculus of Finite Differences and Interpolation (10 Hours)
- **2.1 Differences:**
  - **Forward Differences:** $\Delta y_0 = y_1 - y_0$, $\Delta^n y_0 = \Delta^{n-1}y_1 - \Delta^{n-1}y_0$
  - **Backward Differences:** $\nabla y_1 = y_1 - y_0$, $\nabla^n y_n = \nabla^{n-1}y_n - \nabla^{n-1}y_{n-1}$
  - **Central Differences:** $\delta y_{1/2} = y_1 - y_0 = y_{1/2+1/2} - y_{1/2-1/2}$
  - **Other Differences:** Shift operator $E$, Averaging operator $\mu$, Differential operator $D$
- **2.2 Relations Between Operators:**
  - $E = 1 + \Delta$
  - $\nabla = 1 - E^{-1} = \frac{\Delta}{E}$
  - $\delta = E^{1/2} - E^{-1/2}$
  - $\mu = \frac{1}{2}(E^{1/2} + E^{-1/2})$
  - $E = e^{hD}$, $\Delta = e^{hD} - 1$, $hD = \ln(1 + \Delta)$
  - Standard identity proofs
- **2.3 Newton's Gregory Formula for Forward Interpolation:**
  - Formula for equally spaced values near the start of the table:
    $$
    y(x) = y_0 + u \Delta y_0 + \frac{u(u-1)}{2!} \Delta^2 y_0 + \frac{u(u-1)(u-2)}{3!} \Delta^3 y_0 + \cdots
    $$
    where $u = \frac{x - x_0}{h}$
- **2.4 Newton's Gregory Formula for Backward Interpolation:**
  - Formula for equally spaced values near the end of the table:
    $$
    y(x) = y_n + v \nabla y_n + \frac{v(v+1)}{2!} \nabla^2 y_n + \frac{v(v+1)(v+2)}{3!} \nabla^3 y_n + \cdots
    $$
    where $v = \frac{x - x_n}{h}$
- **2.5 Lagrange's Interpolation Formula:**
  - Formula for unequally spaced or equally spaced data points:
    $$
    P(x) = \sum_{i=0}^n y_i \prod_{j \neq i} \frac{x - x_j}{x_i - x_j}
    $$
- **2.6 Divided Differences:**
  - Definition: $f[x_0, x_1] = \frac{f(x_1) - f(x_0)}{x_1 - x_0}$
  - Higher order: $f[x_0, x_1, x_2] = \frac{f[x_1, x_2] - f[x_0, x_1]}{x_2 - x_0}$
  - Properties: Symmetry with respect to arguments
- **2.7 Newton's Divided Difference Formula:**
  $$
  f(x) = f(x_0) + (x - x_0)f[x_0, x_1] + (x - x_0)(x - x_1)f[x_0, x_1, x_2] + \cdots
  $$

---

### Unit 3: Numerical Integration (06 Hours)
- **3.1 General Quadrature Formula:**
  - Derivation by integrating Newton's forward interpolation polynomial over $[x_0, x_0 + nh]$:
    $$
    I = \int_{x_0}^{x_0+nh} y \, dx = h \left[ n y_0 + \frac{n^2}{2}\Delta y_0 + \left(\frac{n^3}{3} - \frac{n^2}{2}\right)\frac{\Delta^2 y_0}{2!} + \left(\frac{n^4}{4} - n^3 + n^2\right)\frac{\Delta^3 y_0}{3!} + \cdots \right]
    $$
- **3.2 Trapezoidal Rule:**
  - Putting $n=1$, neglecting second and higher order differences:
    $$
    \int_{x_0}^{x_n} y \, dx = \frac{h}{2} \left[ (y_0 + y_n) + 2(y_1 + y_2 + \cdots + y_{n-1}) \right]
    $$
  - Error: $E = -\frac{(b-a)h^2}{12} y''(\xi) = O(h^2)$
- **3.3 Simpson's One-Third Rule:**
  - Putting $n=2$, neglecting third and higher order differences (requires even number of subintervals):
    $$
    \int_{x_0}^{x_n} y \, dx = \frac{h}{3} \left[ (y_0 + y_n) + 4(y_1 + y_3 + \cdots) + 2(y_2 + y_4 + \cdots) \right]
    $$
  - Error: $E = -\frac{(b-a)h^4}{180} y^{(4)}(\xi) = O(h^4)$
- **3.4 Simpson's Three-Eighth Rule:**
  - Putting $n=3$, neglecting fourth and higher order differences (requires subintervals as multiples of 3):
    $$
    \int_{x_0}^{x_n} y \, dx = \frac{3h}{8} \left[ (y_0 + y_n) + 3(y_1 + y_2 + y_4 + y_5 + \cdots) + 2(y_3 + y_6 + \cdots) \right]
    $$
  - Error: $E = -\frac{3(b-a)h^4}{80} y^{(4)}(\xi) = O(h^4)$

---

### Unit 4: Numerical Solution of Ordinary Differential Equations (08 Hours)
- **4.1 Euler's Method:**
  - First-order Taylor series truncation:
    $$
    y_{n+1} = y_n + h f(x_n, y_n)
    $$
  - Local truncation error: $O(h^2)$, Global error: $O(h)$
- **4.2 Euler's Modified Method (Heun's Predictor-Corrector):**
  - Predictor: $y_{n+1}^{(0)} = y_n + h f(x_n, y_n)$
  - Corrector:
    $$
    y_{n+1}^{(k+1)} = y_n + \frac{h}{2} \left[ f(x_n, y_n) + f(x_{n+1}, y_{n+1}^{(k)}) \right]
    $$
  - Error: $O(h^2)$
- **4.3 Runge-Kutta Second Order Method (RK-2):**
  - Formulas:
    $$
    \begin{aligned}
    k_1 &= h f(x_n, y_n) \\
    k_2 &= h f(x_n + h, y_n + k_1) \\
    y_{n+1} &= y_n + \frac{1}{2}(k_1 + k_2)
    \end{aligned}
    $$
- **4.4 Runge-Kutta Fourth Order Method (RK-4) (Without Proof):**
  - Formulas:
    $$
    \begin{aligned}
    k_1 &= h f(x_n, y_n) \\
    k_2 &= h f\left(x_n + \frac{h}{2}, y_n + \frac{k_1}{2}\right) \\
    k_3 &= h f\left(x_n + \frac{h}{2}, y_n + \frac{k_2}{2}\right) \\
    k_4 &= h f(x_n + h, y_n + k_3) \\
    y_{n+1} &= y_n + \frac{1}{6}(k_1 + 2k_2 + 2k_3 + k_4)
    \end{aligned}
    $$
  - Global error order: $O(h^4)$

---

## Prescribed Textbooks & References

### Prescribed Text Book:
1. **A Textbook of Computer Based Numerical and Statistical Techniques**, by A. K. Jaiswal and Anju Khandelwal, New Age International Publishers.
   - *Chapter 1:* Sections 2.1, 2.4, 2.5, 2.7
   - *Chapter 2:* Sections 3.1, 3.2, 3.4, 3.5, 4.1, 4.2, 4.3, 5.1, 5.2, 5.4, 5.5
   - *Chapter 3:* Sections 6.1, 6.3, 6.4, 6.5, 6.6, 6.7
   - *Chapter 4:* Sections 7.1, 7.4, 7.5, 7.6

### Reference Books:
1. **Introductory Methods of Numerical Analysis**, 3rd Edition, by S. S. Sastry, Prentice Hall of India, 1999.
2. **Finite Differences and Numerical Analysis**, by H. C. Saxena, S. Chand and Company.
3. **An Introduction to Numerical Analysis**, by K. E. Atkinson, Wiley Publications.
4. **Numerical Methods**, by E. Balaguruswamy, Tata McGraw-Hill.
