@chapter eng.mock.maths2
@title Practice ESAT module: Mathematics 2
@level mock
@paper ESAT Mathematics 2
@time 40 min
@summary 27 original multiple-choice questions in the style of the test, 40 minutes, no calculator, with a quick solution and the main trap for each.

:::exam Instructions
- 27 questions in 40 minutes. No calculator. Use rough paper.
- Each question is worth 1 mark. No marks are lost for wrong answers, so answer every question.
- Choose one answer for each question.
- Figures marked "not to scale" must not be measured.
- Glance at the clock at question 9 (13 minutes at the latest) and question 18 (26 minutes at the latest).

These are original questions in the style of the test. The strategy is in the [ESAT guide](#eng.exam.esat).
:::

:::try
Q: [1 mark] (#math.f.powers) Solve \(\dfrac{9^{x+1}}{27^{x-1}} = \dfrac13\).

**A** \(x = -6\)

**B** \(x = 0\)

**C** \(x = 4\)

**D** \(x = 5\)

**E** \(x = 6\)
A: **E**

Write everything as a power of 3: \(\dfrac{3^{2x+2}}{3^{3x-3}} = 3^{-1}\).

Subtract the powers: \((2x + 2) - (3x - 3) = -1\), so \(5 - x = -1\) and \(x = 6\).

Trap: \(\tfrac13\) is \(3^{-1}\), not \(3^1\). The minus sign in front of \(3x - 3\) changes both signs. [B1]
:::

:::try
Q: [1 mark] (#math.p1.series) The third term of an arithmetic series is 11 and the eighth term is 31. What is the sum of the first 20 terms?

**A** \(79\)

**B** \(740\)

**C** \(820\)

**D** \(860\)

**E** \(980\)

**F** \(1640\)
A: **C**

Five steps take 11 to 31, so \(d = 4\). The first term is \(11 - 2 \times 4 = 3\).

\(S_{20} = \dfrac{20}{2}\,(2 \times 3 + 19 \times 4) = 10 \times 82 = 820\).

Trap: from the third term to the first is two steps, not three. \(79\) is the 20th term, not the sum. [B1]
:::

:::try
Q: [1 mark] (#math.p1.coord) The line through \((4, -1)\) that is perpendicular to \(3x + 2y = 7\) crosses the \(y\)-axis at \((0, k)\). What is \(k\)?

**A** \(-\dfrac{11}{3}\)

**B** \(\dfrac53\)

**C** \(\dfrac{14}{3}\)

**D** \(5\)

**E** \(\dfrac{11}{2}\)
A: **A**

The given line has gradient \(-\tfrac32\), so the perpendicular has gradient \(\tfrac23\).

Then \(y + 1 = \tfrac23(x - 4)\). At \(x = 0\): \(y = -1 - \tfrac83 = -\tfrac{11}{3}\).

Trap: turn the gradient over **and** change its sign. Using \(-\tfrac23\) gives \(\tfrac53\). [B1]
:::

:::try
Q: [1 mark] (#math.p3.algebra) \(\mathrm f(x) = 2x^3 + ax^2 + bx - 6\). It is given that \((x - 2)\) is a factor of \(\mathrm f(x)\), and that the remainder when \(\mathrm f(x)\) is divided by \((x + 1)\) is \(-12\). What is the value of \(b\)?

**A** \(-15\)

**B** \(-11\)

**C** \(-3\)

**D** \(1\)

**E** \(19\)
A: **D**

\(\mathrm f(2) = 0\) gives \(10 + 4a + 2b = 0\), so \(2a + b = -5\).

\(\mathrm f(-1) = -12\) gives \(a - b - 8 = -12\), so \(a - b = -4\).

Add the two: \(3a = -9\), so \(a = -3\) and \(b = 1\).

Trap: dividing by \((x + 1)\) means substituting \(-1\). \(-3\) is \(a\), not \(b\). [B1]
:::

:::try
Q: [1 mark] (#math.p1.circular) A sector of a circle has perimeter 20 cm and area \(16\,\mathrm{cm^2}\). Its angle is \(\theta\) radians, where \(\theta \lt 2\pi\). What is \(\theta\)?

**A** \(\dfrac14\)

**B** \(\dfrac12\)

**C** \(2\)

**D** \(4\)

**E** \(8\)
A: **B**

\(2r + r\theta = 20\) and \(\tfrac12 r^2\theta = 16\), so \(r\theta = 20 - 2r\) and \(\tfrac12 r(20 - 2r) = 16\).

This is \(r^2 - 10r + 16 = 0\), so \(r = 2\) or \(8\). Then \(\theta = \dfrac{32}{r^2}\) is \(8\) or \(\tfrac12\). Only \(\tfrac12\) is below \(2\pi\).

Trap: the perimeter has two radii as well as the arc. \(8\) radians is more than a full turn. [B1]
:::

:::try
Q: [1 mark] (#math.p1.diff) \(y = \dfrac{x^2 - 8}{\sqrt x}\) for \(x \gt 0\). What is the value of \(\dfrac{\mathrm dy}{\mathrm dx}\) when \(x = 4\)?

**A** \(1\)

**B** \(\dfrac52\)

**C** \(\dfrac72\)

**D** \(4\)

**E** \(5\)

**F** \(32\)
A: **C**

Split the fraction first: \(y = x^{3/2} - 8x^{-1/2}\).

Then \(\dfrac{\mathrm dy}{\mathrm dx} = \tfrac32 x^{1/2} + 4x^{-3/2} = 3 + \tfrac48 = \tfrac72\).

Trap: you cannot differentiate the top and bottom separately (that gives 32). Watch the two minus signs in the second term. [B1]
:::

:::try
Q: [1 mark] (#math.p3.logs) Solve \(\log_3(x + 6) - \log_3(x - 2) = 2\).

**A** \(x = 3\)

**B** \(x = \dfrac{22}{7}\)

**C** \(x = \dfrac{18}{5}\)

**D** \(x = \dfrac{14}{3}\)

**E** \(x = 10\)
A: **A**

A difference of logarithms is the logarithm of a quotient: \(\dfrac{x + 6}{x - 2} = 3^2 = 9\).

So \(x + 6 = 9x - 18\) and \(x = 3\). Check: \(\log_3 9 - \log_3 1 = 2\).

Trap: the right-hand side becomes \(3^2\), not 2, 6 or 8. [B1]
:::

:::try
Q: [1 mark] (#math.p1.integ) The curve \(y = x^2 - 3x\), the \(x\)-axis and the line \(x = 4\) enclose two regions between \(x = 0\) and \(x = 4\). What is the total area of the two regions?

**A** \(-\dfrac83\)

**B** \(\dfrac{11}{6}\)

**C** \(\dfrac83\)

**D** \(\dfrac92\)

**E** \(\dfrac{19}{3}\)
A: **E**

The curve is below the axis from 0 to 3 and above it from 3 to 4. Use \(F = \dfrac{x^3}{3} - \dfrac{3x^2}{2}\).

\(F(0) = 0\), \(F(3) = -\tfrac92\), \(F(4) = -\tfrac83\). So the integrals are \(-\tfrac92\) and \(\tfrac{11}{6}\).

Area \(= \tfrac92 + \tfrac{11}{6} = \tfrac{19}{3}\).

Trap: integrating straight from 0 to 4 lets the two parts cancel. Split at the crossing point. [B1]
:::

:::try
Q: [1 mark] (#math.p1.trig) The angle \(\theta\) is obtuse and \(\sin\theta = \dfrac13\). What is \(\tan\theta\)?

**A** \(-2\sqrt2\)

**B** \(-\dfrac12\)

**C** \(-\dfrac{\sqrt2}{4}\)

**D** \(\dfrac{\sqrt2}{4}\)

**E** \(\dfrac12\)
A: **C**

\(\cos^2\theta = 1 - \tfrac19 = \tfrac89\). The angle is obtuse, so \(\cos\theta = -\dfrac{2\sqrt2}{3}\).

\(\tan\theta = \dfrac{\sin\theta}{\cos\theta} = -\dfrac{1}{2\sqrt2} = -\dfrac{\sqrt2}{4}\).

Trap: the square root has two signs. In the second quadrant the cosine is negative. [B1]
:::

:::try
Q: [1 mark] (#math.p1.quadratics) For how many integer values of \(k\) does \(kx^2 + 4x + k - 3 = 0\) have two different real roots?

**A** \(2\)

**B** \(3\)

**C** \(4\)

**D** \(5\)

**E** \(6\)
A: **B**

The discriminant is positive: \(16 - 4k(k - 3) \gt 0\), so \(k^2 - 3k - 4 \lt 0\) and \(-1 \lt k \lt 4\).

The integers are 0, 1, 2 and 3. But \(k = 0\) leaves a linear equation with only one root. That leaves three.

Trap: check that the equation is still a quadratic for each value you count. [B1]
:::

:::try
Q: [1 mark] (#math.p1.coord) The circle \(x^2 + y^2 - 6x + 4y - 12 = 0\) passes through \((7, 1)\). The tangent to the circle at this point crosses the \(x\)-axis where \(x\) equals

**A** \(\dfrac{17}{3}\)

**B** \(\dfrac{25}{4}\)

**C** \(\dfrac{69}{10}\)

**D** \(\dfrac{31}{4}\)

**E** \(\dfrac{25}{3}\)
A: **D**

The centre is \((3, -2)\), so the radius to \((7, 1)\) has gradient \(\tfrac34\). The tangent has gradient \(-\tfrac43\).

\(y - 1 = -\tfrac43(x - 7)\). At \(y = 0\): \(x = 7 + \tfrac34 = \tfrac{31}{4}\).

Trap: the tangent is at right angles to the radius. Using the radius itself gives \(\tfrac{17}{3}\). [B1]
:::

:::try
Q: [1 mark] (#math.p3.logs) What is the sum of the solutions of \(4^x - 5 \times 2^{x+1} + 16 = 0\)?

**A** \(4\)

**B** \(5\)

**C** \(8\)

**D** \(10\)

**E** \(16\)
A: **A**

Let \(u = 2^x\). Then \(4^x = u^2\) and \(2^{x+1} = 2u\), so \(u^2 - 10u + 16 = 0\).

\(u = 2\) or \(8\), so \(x = 1\) or \(3\). The sum is 4.

Trap: the question asks for the values of \(x\), not of \(2^x\), which add to 10. [B1]
:::

:::try
Q: [1 mark] (#math.p3.integ) The trapezium rule with three strips of equal width is used to estimate \(\displaystyle\int_1^4 \frac{12}{x}\,\mathrm dx\). What is the estimate, and how does it compare with the true value?

**A** \(12.5\), an over-estimate

**B** \(13.125\), an over-estimate

**C** \(17.5\), an under-estimate

**D** \(17.5\), an over-estimate

**E** \(35\), an over-estimate
A: **D**

The width is 1 and the heights are 12, 6, 4 and 3.

Estimate \(= \tfrac12(12 + 3 + 2 \times 10) = 17.5\).

The curve bends upwards, so every chord lies above it: an over-estimate.

Trap: three strips need four heights, and the two middle ones are counted twice. [B1]
:::

:::try
Q: [1 mark] (#math.p1.series) A geometric series has second term 6 and sum to infinity 27. Its common ratio is greater than \(\tfrac12\). What is its third term?

**A** \(2\)

**B** \(\dfrac83\)

**C** \(4\)

**D** \(9\)

**E** \(18\)
A: **C**

\(a = \dfrac6r\) and \(\dfrac{a}{1 - r} = 27\), so \(6 = 27r(1 - r)\), which is \(9r^2 - 9r + 2 = 0\).

\(r = \tfrac13\) or \(\tfrac23\). Take \(\tfrac23\). The third term is \(6 \times \tfrac23 = 4\).

Trap: \(r = \tfrac13\) also fits the first two facts and gives 2. Use every condition in the question. [B1]
:::

:::try
Q: [1 mark] (#math.p1.trig) In triangle \(ABC\), angle \(BAC = 30^\circ\), \(AB = 8\sqrt3\,\mathrm{cm}\) and \(BC = 8\,\mathrm{cm}\). Two different triangles fit these facts. What is the sum of the two possible lengths of \(AC\)?

**A** \(8\,\mathrm{cm}\)

**B** \(8\sqrt2\,\mathrm{cm}\)

**C** \(16\,\mathrm{cm}\)

**D** \(24\,\mathrm{cm}\)

**E** \(32\,\mathrm{cm}\)
A: **D**

Cosine rule at \(A\), with \(AC = b\): \(64 = 192 + b^2 - 2 \times 8\sqrt3 \times b \times \dfrac{\sqrt3}{2}\).

So \(b^2 - 24b + 128 = 0\), giving \(b = 8\) or \(16\). The sum is 24.

Trap: the sine rule gives \(\sin C = \dfrac{\sqrt3}{2}\), so \(C\) is \(60^\circ\) or \(120^\circ\). Stopping at \(60^\circ\) loses one triangle. [B1]
:::

:::try
Q: [1 mark] (#math.p1.quadratics) Which values of \(x\) satisfy both \(x^2 - x - 6 \gt 0\) and \(2x + 1 \lt 9\)?

**A** \(x \lt -2\) or \(3 \lt x \lt 4\)

**B** \(-2 \lt x \lt 3\)

**C** \(3 \lt x \lt 4\)

**D** \(x \lt -2\) or \(x \gt 3\)

**E** \(x \lt -3\) or \(2 \lt x \lt 4\)

**F** \(x \lt 4\)
A: **A**

\((x - 3)(x + 2) \gt 0\) gives \(x \lt -2\) or \(x \gt 3\).

The second inequality gives \(x \lt 4\). Keep the parts that satisfy both.

Trap: the left-hand branch, \(x \lt -2\), is also below 4. Do not lose it. [B1]
:::

:::try
Q: [1 mark] (#math.p3.algebra) What is the remainder when \(x^3 + 2x^2 - 5x + 7\) is divided by \(x^2 - x + 1\)?

**A** \(-3x + 4\)

**B** \(-9x + 10\)

**C** \(-9x + 4\)

**D** \(-x + 4\)

**E** \(x + 3\)
A: **A**

The quotient starts with \(x\): subtracting \(x^3 - x^2 + x\) leaves \(3x^2 - 6x + 7\).

Then \(3\): subtracting \(3x^2 - 3x + 3\) leaves \(-3x + 4\).

Trap: you subtract each product, so every sign in it changes. \(x + 3\) is the quotient. [B1]
:::

:::try
Q: [1 mark] (#math.p1.series) The coefficient of \(x^2\) in the expansion of \((1 + kx)^6\) is 60, and \(k \gt 0\). What is the coefficient of \(x^3\)?

**A** \(40\)

**B** \(80\)

**C** \(120\)

**D** \(160\)

**E** \(1280\)
A: **D**

The \(x^2\) term is \(\dbinom62 k^2 x^2 = 15k^2x^2\). So \(15k^2 = 60\) and \(k = 2\).

The \(x^3\) coefficient is \(\dbinom63 k^3 = 20 \times 8 = 160\).

Trap: \(k\) is raised to the same power as \(x\). Solve \(k^2 = 4\) before you use it. [B1]
:::

:::try
Q: [1 mark] (#math.p1.functions) The curve \(y = \mathrm f(x)\) has just one turning point, a minimum at \((6, -2)\). What is the turning point of \(y = 4 - \mathrm f(2x + 4)\)?

**A** a maximum at \((-1, 6)\)

**B** a maximum at \((1, 6)\)

**C** a minimum at \((1, 6)\)

**D** a minimum at \((1, 2)\)

**E** a maximum at \((5, 6)\)

**F** a maximum at \((8, 6)\)
A: **B**

The inside of f must still equal 6: \(2x + 4 = 6\), so \(x = 1\).

The value is \(4 - (-2) = 6\). The minus sign turns the graph upside down, so the minimum becomes a maximum.

Trap: find \(x\) by solving "inside \(= 6\)". Do not apply the stretch and the shift by guesswork. [B1]
:::

:::try
Q: [1 mark] (#math.p1.diff) For which values of \(x\) is \(\mathrm f(x) = 2x^3 + 3x^2 - 72x + 5\) increasing?

**A** \(-4 \lt x \lt 3\)

**B** \(x \lt -3\) or \(x \gt 4\)

**C** \(x \gt 3\) only

**D** \(x \gt -\dfrac12\)

**E** \(-3 \lt x \lt 4\)

**F** \(x \lt -4\) or \(x \gt 3\)
A: **F**

\(\mathrm f'(x) = 6x^2 + 6x - 72 = 6(x + 4)(x - 3)\).

The function increases where \(\mathrm f'(x) \gt 0\), which is outside the two roots.

Trap: between the roots the gradient is negative. A positive cubic also rises on the far left. [B1]
:::

:::try
Q: [1 mark] (#math.p1.diff) The normal to the curve \(y = x^2 - \dfrac4x\) at the point where \(x = 2\) crosses the \(x\)-axis at \((p, 0)\). What is \(p\)?

**A** \(-8\)

**B** \(\dfrac85\)

**C** \(\dfrac{12}{5}\)

**D** \(8\)

**E** \(12\)
A: **E**

At \(x = 2\): \(y = 2\) and \(\dfrac{\mathrm dy}{\mathrm dx} = 2x + \dfrac{4}{x^2} = 5\). The normal has gradient \(-\tfrac15\).

\(0 - 2 = -\tfrac15(p - 2)\), so \(p - 2 = 10\) and \(p = 12\).

Trap: the derivative of \(-4x^{-1}\) is \(+4x^{-2}\). The normal is not the tangent. [B1]
:::

:::try
Q: [1 mark] (#math.p1.integ) It is given that \(\displaystyle\int_1^5 \mathrm f(x)\,\mathrm dx = 7\) and \(\displaystyle\int_3^5 \mathrm f(x)\,\mathrm dx = 4\). What is \(\displaystyle\int_1^3 \big(2\mathrm f(x) + 3\big)\,\mathrm dx\)?

**A** \(9\)

**B** \(12\)

**C** \(15\)

**D** \(18\)

**E** \(28\)
A: **B**

\(\displaystyle\int_1^3 \mathrm f(x)\,\mathrm dx = 7 - 4 = 3\).

So the integral is \(2 \times 3 + 3 \times (3 - 1) = 6 + 6 = 12\).

Trap: the integral of the constant 3 from 1 to 3 is \(3 \times 2\), not 3. [B1]
:::

:::try
Q: [1 mark] (#math.p1.integ) A curve has \(\dfrac{\mathrm dy}{\mathrm dx} = 6\sqrt x - 2\) and passes through \((4, 30)\). What is the value of \(y\) when \(x = 9\)?

**A** \(6\)

**B** \(80\)

**C** \(84\)

**D** \(90\)

**E** \(96\)

**F** \(120\)
A: **E**

Integrate: \(y = 4x^{3/2} - 2x + c\).

At \((4, 30)\): \(30 = 32 - 8 + c\), so \(c = 6\).

At \(x = 9\): \(y = 108 - 18 + 6 = 96\).

Trap: find \(c\) from the point before you use the formula. The gradient changes, so do not extend a straight line. [B1]
:::

:::try
Q: [1 mark] (#math.p1.functions) The diagram shows the cubic curve \(y = \mathrm f(x)\). It has a maximum at \((0, 3)\) and a minimum at \((3, -1)\). How many different real solutions does the equation \(\mathrm f(x^2) = 2\) have?

:::html
<figure class="fig small"><svg viewBox="0 0 280 210" role="img" aria-label="A cubic curve y = f(x). It rises from the bottom left to a maximum at the point (0, 3) on the y-axis, falls to a minimum at the point (3, minus 1), then rises again."><path class="ax" d="M10 143L266 143"/><path class="ax" d="M80 202L80 8"/><path class="c1 sw2" d="M29 176.3C97 -223.7 165 443 233 43"/><circle class="fi" cx="80" cy="43" r="2.6"/><circle class="fi" cx="182" cy="176.3" r="2.6"/><text class="tl" x="90" y="35">(0, 3)</text><text class="tl" x="182" y="195" text-anchor="middle">(3, −1)</text><text class="tl" x="270" y="160" text-anchor="middle">x</text><text class="tl" x="68" y="15" text-anchor="middle">y</text><text class="tl" x="194" y="52" text-anchor="middle">y = f(x)</text></svg><figcaption>Not to scale.</figcaption></figure>
:::

**A** \(2\)

**B** \(3\)

**C** \(4\)

**D** \(5\)

**E** \(6\)
A: **C**

Put \(u = x^2\). The line \(y = 2\) lies between the two turning values, so \(\mathrm f(u) = 2\) has three solutions.

One is left of the maximum, so \(u\) is negative. The other two are positive (between 0 and 3, and beyond 3).

A negative \(u\) gives no \(x\). Each positive \(u\) gives \(x = \pm\sqrt u\): four solutions.

Trap: 3 counts values of \(u\), and 6 doubles all of them. A square is never negative. [B1]
:::

:::try
Q: [1 mark] (#math.p3.logs) Which of these is the solution of \(2^{x+2} = 5^x\)?

**A** \(\dfrac{2\log 2}{\log 2 - \log 5}\)

**B** \(\dfrac{\log 2}{\log 5 + \log 2}\)

**C** \(\dfrac{2\log 2}{\log 5 + \log 2}\)

**D** \(\dfrac{\log 2}{\log 5 - \log 2}\)

**E** \(\dfrac{2\log 2}{\log 5 - \log 2}\)

**F** \(\dfrac{2\log 5}{\log 5 - \log 2}\)
A: **E**

Take logarithms of both sides: \((x + 2)\log 2 = x\log 5\).

So \(2\log 2 = x(\log 5 - \log 2)\).

Trap: the whole of \(x + 2\) multiplies \(\log 2\). Check the sign of your answer: it must be positive, because at \(x = 0\) the left side is larger and \(5^x\) grows faster. [B1]
:::

:::try
Q: [1 mark] (#math.p1.coord) The point \((5, 5)\) is the midpoint of a chord of the circle \((x - 2)^2 + (y - 1)^2 = 50\). How long is the chord?

**A** \(5\)

**B** \(10\)

**C** \(6\sqrt5\)

**D** \(10\sqrt2\)

**E** \(10\sqrt3\)
A: **B**

The distance from the centre \((2, 1)\) to the midpoint is \(\sqrt{3^2 + 4^2} = 5\). It meets the chord at right angles.

Half the chord is \(\sqrt{50 - 25} = 5\), so the chord is 10.

Trap: Pythagoras uses the squares, and the radius is the hypotenuse. Double the half chord at the end. [B1]
:::

:::try
Q: [1 mark] (#math.p1.trig) How many solutions does \(2\sin^2 3x = \sin 3x\) have for \(0 \le x \le \pi\)?

**A** \(2\)

**B** \(4\)

**C** \(5\)

**D** \(6\)

**E** \(7\)

**F** \(8\)
A: **F**

Factorise: \(\sin 3x\,(2\sin 3x - 1) = 0\). As \(x\) runs from 0 to \(\pi\), the angle \(3x\) runs from 0 to \(3\pi\).

\(\sin 3x = 0\) at \(3x = 0, \pi, 2\pi, 3\pi\): four solutions.

\(\sin 3x = \tfrac12\) twice between 0 and \(\pi\) and twice between \(2\pi\) and \(3\pi\): four more.

Trap: never divide by \(\sin 3x\), and stretch the interval before you count. Both ends are included. [B1]
:::

## After you finish

Enter your marks, and the page lists the chapters to revise. For each miss, write one line in your error list: did not know, slipped, or ran out of time. Then try the questions again a few days later without looking at the solutions. The [ESAT guide](#eng.exam.esat) explains what to do with each kind of miss.

This module is practice. It does not give a score on the real scale, so do not turn your mark into one.

Next: [Practice ESAT module: Physics](#eng.mock.physics)
