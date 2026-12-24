@chapter eng.drawings
@title Engineering drawings and tolerances
@level as
@paper H404 sections 4.1 and 7.2 · T Level Design and Development · First-year design
@time 5–7 hours
@summary Read and sketch the drawings engineers use to say exactly what to make: views in first and third angle, isometric sketches, dimensions, tolerances and fits, stack-ups, surface finish, and the diagrams of circuits and programs.

:::why
A factory on the other side of the world can make your part without ever speaking to you, if your drawing is right. If it is vague, you get something that fits your words and not your machine. Reading and drawing this language, and deciding how accurate a part really needs to be, is a skill every engineer uses.
:::

## Before you start

You need unit conversions and uncertainties from [Units, dimensions and estimation](#eng.units). No drawing experience is assumed. Have squared or isometric paper, a pencil and a ruler to hand.

:::try Warm-up
Q: (#eng.units) Write 0.021 mm in micrometres.
A: \(21\,\mu\mathrm m\).
Q: (#eng.units) A length is \(10.0 \pm 0.1\) mm and another is \(5.0 \pm 0.2\) mm. State their sum with its uncertainty.
A: \(15.0 \pm 0.3\) mm: add the absolute uncertainties.
Q: (#eng.units) A circle has a diameter of 16 mm. Find its area in \(\mathrm{mm^2}\).
A: \(\pi \times 8.0^2 = 201\,\mathrm{mm^2}\).
:::

## A drawing is a contract

A drawing is not a picture of a thing. It is an instruction to make it, and a promise about what will be accepted. If a part is made to the drawing, the buyer must pay for it, even if it does not work.

:::def Engineering drawing
A precise, standardised graphic that tells a maker the shape, size, tolerances, material and finish of a part, so that it can be made and checked without any other explanation.
:::

So the drawing must answer every question a machinist might ask: how long, how round, how smooth, how far may it be out, and measured from where. British drawing practice follows the standard **BS 8888**, which brings together the international (ISO) drawing standards. You do not need the standard itself to start: the rules below are its core.

## Showing three dimensions on flat paper

A solid object has length, width and height. Paper has two dimensions. Engineers draw several flat views, each looking straight at one face.

:::def Orthographic projection
A way of showing a solid by views taken at right angles to its faces, with no perspective: parallel edges stay parallel and each view shows true sizes in its plane.
:::

:::def View
The outline you see looking straight along one direction: the front view, the view from the left (or right) and the plan (view from the top).
:::

The part used in this chapter is a bracket. It has a flat base and an upright, with a hole through each. Here it is in a three-dimensional drawing, with the directions you will look from.

:::html
<figure class="fig small"><svg viewBox="0 0 340 298" role="img" aria-label="Isometric drawing of an L-shaped bracket. A flat base 60 millimetres long, 40 wide and 10 thick carries an upright 12 thick and 50 high at its left end. The upright has a 16 millimetre hole through it and the base a 10 millimetre hole. An arrow marks the direction of the front view and another the view from the left."><path class="f1" d="M88 190L223.1 268L223.1 242L115 179.6L115 75.6L88 60Z"/><path class="f2" d="M223.1 268L313.2 216L313.2 190L223.1 242Z"/><path class="f3" d="M115 179.6L223.1 242L313.2 190L205.1 127.6Z"/><path class="f2" d="M115 179.6L205.1 127.6L205.1 23.6L115 75.6Z"/><path class="f3" d="M88 60L115 75.6L205.1 23.6L178.1 8Z"/><ellipse class="fp s-ink sw2" cx="160.1" cy="96.4" rx="25.5" ry="14.7" transform="rotate(120 160.1 96.4)"/><ellipse class="fp s-ink sw2" cx="227.6" cy="192.6" rx="15.9" ry="9.2" transform="rotate(0 227.6 192.6)"/><path class="ln sw2" d="M88 190L223.1 268M223.1 268L223.1 242M223.1 242L115 179.6M115 179.6L115 75.6M115 75.6L88 60M88 60L88 190M313.2 216L313.2 190M313.2 190L205.1 127.6M205.1 127.6L205.1 23.6M205.1 23.6L178.1 8M223.1 268L313.2 216M223.1 242L313.2 190M115 179.6L205.1 127.6M115 75.6L205.1 23.6M88 60L178.1 8"/><path class="c1 sw2" d="M79 265.4L133 234.2" marker-end="url(#ahs)"/><text class="tl" x="75" y="283.4" text-anchor="middle">front view</text><path class="c1 sw2" d="M38.5 109.4L74.5 130.2" marker-end="url(#ahs)"/><text class="tl" x="8" y="80">view from</text><text class="tl" x="8" y="96">left</text></svg><figcaption>The bracket in isometric: an upright with a 16 mm hole and a base with a 10 mm hole. The arrows show the two directions of view used in the drawings that follow.</figcaption></figure>
:::

Each view is drawn in line with the others, so that a feature in one view lines up with the same feature in the next. The front view is chosen to show the most shape: here, the L.

### First angle and third angle

Two systems decide **where** each view goes. Both are standard. Europe mostly uses first angle and the United States mostly third angle, so you must be able to read both.

:::def First-angle projection
Each view is placed on the **opposite** side of the front view from the direction you looked: the view from the left goes on the right, and the view from above goes below.
:::

:::def Third-angle projection
Each view is placed on the **same** side of the front view as the direction you looked: the view from the left goes on the left, and the view from above goes above.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 300" role="img" aria-label="First angle projection of the bracket. Front view at top left shows the L shape with hidden lines for both holes. The view from the left is drawn to its right and shows the 16 millimetre hole as a circle. The plan view from the top is drawn below the front view and shows the 10 millimetre hole as a circle. The first angle symbol is at bottom right: a cone on the left, two circles on the right."><path class="ln sw2" d="M22 134L166 134M166 134L166 110M50.8 110L166 110M50.8 110L50.8 14M22 14L50.8 14M22 134L22 14"/><path class="ln thin dash" d="M22 76.4L50.8 76.4M22 38L50.8 38M134.8 134L134.8 110M110.8 134L110.8 110"/><path class="ln thin" d="M12.4 57.2L19.5 57.2M22 57.2L23.5 57.2M26 57.2L33.1 57.2M35.6 57.2L37.1 57.2M39.6 57.2L46.8 57.2M49.3 57.2L50.8 57.2M53.3 57.2L60.4 57.2"/><path class="ln thin" d="M122.8 143.6L122.8 133.5M122.8 131L122.8 129.5M122.8 127L122.8 117M122.8 114.5L122.8 113M122.8 110.5L122.8 100.4"/><path class="ln sw2" d="M312 134L312 14M216 134L216 14M216 134L312 134M216 14L312 14"/><path class="ln thin dash" d="M216 110L312 110M276 134L276 110M252 134L252 110"/><circle class="ln sw2" fill="none" cx="264" cy="57.2" r="19.2"/><path class="ln thin" d="M235.2 57.2L244.7 57.2M247.2 57.2L248.7 57.2M251.2 57.2L260.8 57.2M263.2 57.2L264.8 57.2M267.2 57.2L276.8 57.2M279.3 57.2L280.8 57.2M283.3 57.2L292.8 57.2"/><path class="ln thin" d="M264 86L264 76.5M264 74L264 72.5M264 70L264 60.5M264 58L264 56.5M264 54L264 44.4M264 41.9L264 40.4M264 37.9L264 28.4"/><path class="ln thin" d="M264 143.6L264 133.5M264 131L264 129.5M264 127L264 117M264 114.5L264 113M264 110.5L264 100.4"/><path class="ln sw2" d="M22 270L166 270M22 174L166 174M22 270L22 174M166 270L166 174M50.8 270L50.8 174"/><path class="ln thin dash" d="M22 241.2L50.8 241.2M22 202.8L50.8 202.8"/><circle class="ln sw2" fill="none" cx="122.8" cy="222" r="12"/><path class="ln thin" d="M101.2 222L111.3 222M113.8 222L115.3 222M117.8 222L127.8 222M130.3 222L131.8 222M134.3 222L144.4 222"/><path class="ln thin" d="M122.8 243.6L122.8 233.5M122.8 231L122.8 229.5M122.8 227L122.8 217M122.8 214.5L122.8 213M122.8 210.5L122.8 200.4"/><path class="ln thin" d="M12.4 222L19.5 222M22 222L23.5 222M26 222L33.1 222M35.6 222L37.1 222M39.6 222L46.8 222M49.3 222L50.8 222M53.3 222L60.4 222"/><text class="tl" x="94" y="160" text-anchor="middle">front view</text><text class="tl" x="264" y="160" text-anchor="middle">view from left</text><text class="tl" x="94" y="292" text-anchor="middle">view from top</text><path class="ln sw2" d="M214 218L240 211L240 237L214 230Z"/><path class="ln thin" d="M208 224L217 224M219 224L220.5 224M222.5 224L231.5 224M233.5 224L235 224M237 224L246 224"/><circle class="ln sw2" fill="none" cx="270" cy="224" r="13"/><circle class="ln sw2" fill="none" cx="270" cy="224" r="6"/><path class="ln thin" d="M251 224L260 224M262 224L263.5 224M265.5 224L274.5 224M276.5 224L278 224M280 224L289 224M270 205L270 214M270 216L270 217.5M270 219.5L270 228.5M270 230.5L270 232M270 234L270 243"/><text class="tl" x="264" y="264" text-anchor="middle">first angle</text></svg><figcaption>First angle: each view is drawn on the far side of the front view from the direction you looked. The view from the left goes on the right, and the view from the top goes underneath. The symbol, bottom right, says which system is used.</figcaption></figure>
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 320" role="img" aria-label="Third angle projection of the same bracket. The front view is at bottom right. The view from the top is drawn above it and the view from the left is drawn to its left. The third angle symbol is at top left: two circles on the left, a cone on the right."><path class="ln sw2" d="M172 126L316 126M172 30L316 30M172 126L172 30M316 126L316 30M200.8 126L200.8 30"/><path class="ln thin dash" d="M172 97.2L200.8 97.2M172 58.8L200.8 58.8"/><circle class="ln sw2" fill="none" cx="272.8" cy="78" r="12"/><path class="ln thin" d="M251.2 78L261.3 78M263.8 78L265.3 78M267.8 78L277.8 78M280.3 78L281.8 78M284.3 78L294.4 78"/><path class="ln thin" d="M272.8 99.6L272.8 89.5M272.8 87L272.8 85.5M272.8 83L272.8 73M272.8 70.5L272.8 69M272.8 66.5L272.8 56.4"/><path class="ln thin" d="M162.4 78L169.5 78M172 78L173.5 78M176 78L183.2 78M185.7 78L187.2 78M189.7 78L196.8 78M199.3 78L200.8 78M203.3 78L210.4 78"/><path class="ln sw2" d="M172 286L316 286M316 286L316 262M200.8 262L316 262M200.8 262L200.8 166M172 166L200.8 166M172 286L172 166"/><path class="ln thin dash" d="M172 228.4L200.8 228.4M172 190L200.8 190M284.8 286L284.8 262M260.8 286L260.8 262"/><path class="ln thin" d="M162.4 209.2L169.5 209.2M172 209.2L173.5 209.2M176 209.2L183.2 209.2M185.7 209.2L187.2 209.2M189.7 209.2L196.8 209.2M199.3 209.2L200.8 209.2M203.3 209.2L210.4 209.2"/><path class="ln thin" d="M272.8 295.6L272.8 285.5M272.8 283L272.8 281.5M272.8 279L272.8 269M272.8 266.5L272.8 265M272.8 262.5L272.8 252.4"/><path class="ln sw2" d="M120 286L120 166M24 286L24 166M24 286L120 286M24 166L120 166"/><path class="ln thin dash" d="M24 262L120 262M84 286L84 262M60 286L60 262"/><circle class="ln sw2" fill="none" cx="72" cy="209.2" r="19.2"/><path class="ln thin" d="M43.2 209.2L52.7 209.2M55.2 209.2L56.7 209.2M59.2 209.2L68.8 209.2M71.2 209.2L72.8 209.2M75.2 209.2L84.8 209.2M87.3 209.2L88.8 209.2M91.3 209.2L100.8 209.2"/><path class="ln thin" d="M72 238L72 228.5M72 226L72 224.5M72 222L72 212.4M72 209.9L72 208.4M72 205.9L72 196.4M72 193.9L72 192.4M72 189.9L72 180.4"/><path class="ln thin" d="M72 295.6L72 285.5M72 283L72 281.5M72 279L72 269M72 266.5L72 265M72 262.5L72 252.4"/><text class="tl" x="244" y="16" text-anchor="middle">view from top</text><text class="tl" x="244" y="312" text-anchor="middle">front view</text><text class="tl" x="72" y="312" text-anchor="middle">view from left</text><path class="ln sw2" d="M76 68L102 61L102 87L76 80Z"/><path class="ln thin" d="M70 74L79 74M81 74L82.5 74M84.5 74L93.5 74M95.5 74L97 74M99 74L108 74"/><circle class="ln sw2" fill="none" cx="50" cy="74" r="13"/><circle class="ln sw2" fill="none" cx="50" cy="74" r="6"/><path class="ln thin" d="M31 74L40 74M42 74L43.5 74M45.5 74L54.5 74M56.5 74L58 74M60 74L69 74M50 55L50 64M50 66L50 67.5M50 69.5L50 78.5M50 80.5L50 82M50 84L50 93"/><text class="tl" x="76" y="116" text-anchor="middle">third angle</text></svg><figcaption>Third angle: each view is drawn on the side you looked from. The view from the left goes on the left, and the view from the top goes above. Compare the symbol with the first-angle one.</figcaption></figure>
:::

:::key The projection symbol
Every drawing states its system with a small symbol: a truncated cone seen from the side and from its end. In the **first-angle** symbol the side view of the cone, narrow end to the left, is on the left and the two circles are on the right. In the **third-angle** symbol the circles are on the left.
:::

Look hard at the two sets. The **views themselves are identical**. Only their positions change. In the view from the left, the front face of the bracket is on the right-hand edge in both systems.

:::eg In the view from the left of the bracket there is a dashed horizontal line 10 mm above the bottom, across the whole width. What is it, and why is it dashed?
The line is at the height of the top face of the base. Looking from the left, you see the end of the upright first, which is 50 mm tall and covers everything behind it. The corner where the base meets the upright is behind that face. [B1]

So it is a **hidden edge**, drawn as a thin dashed line. [B1]

**Check** against the front view: there the base top is a solid line at 10 mm, seen from the front. The two views agree on the height.
:::

:::eg A third-angle drawing shows a front view of a part with its view from the right placed beside it. Where is the view from the right placed, and which edge of it is next to the front view?
In third angle a view goes on the side you looked from, so the view from the right is placed to the **right** of the front view. [B1]

Its **left** edge, the one nearest the front view, is the front face of the object. In third angle the sides of neighbouring views that face each other both show the near side of the object. [B1]

**Check** on the bracket figure: in the view from the left, its right edge, next to the front view, is the front face.
:::

:::warn Do not mix the systems
A drawing uses one system throughout. A view from the left placed on the right in one place and from the top placed above in another is wrong in both systems, and the maker will not know which was meant. Always draw the symbol.
:::

## Sketching in isometric

Orthographic views are exact but hard to picture. A quick three-dimensional sketch shows the shape at once. Designers sketch one in seconds to explain an idea.

:::def Isometric drawing
A three-dimensional drawing in which the vertical edges stay vertical and the other two directions are drawn at 30° to the horizontal, with true lengths measured along all three axes.
:::

:::steps
1. Draw three lines from one corner: straight up, and at 30° to the left and right.
2. Box in the whole part with its overall length, width and height, measuring along those directions.
3. Cut the box down to shape: mark where each step or slot starts, again measuring along the axes.
4. Add holes as ellipses inside the face that each hole is in, then darken the visible edges.
5. Leave out hidden edges unless they are needed to show a feature.
:::

A circle on a face becomes an **ellipse**. With true lengths along the axes, a circle of diameter \(d\) has a major axis of about \(1.22d\) and a minor axis of about \(0.71d\). On the top face the major axis is horizontal; on the side faces it is tilted at 60°. Sketch the small rhombus that would hold the circle first, then draw the ellipse touching the middle of each side.

(This is strictly called isometric **drawing**. A true isometric *projection* shrinks all lengths to about 82%. Drawing with true lengths is quicker, and the shapes are the same.)

:::eg Describe how to sketch in isometric a block 60 mm long, 40 mm wide and 30 mm high, with a slot 20 mm wide and 10 mm deep cut across the middle of its top, running across the width.
**Box:** draw the block with 60 along one 30° axis, 40 along the other and 30 vertical. [B1]

**Slot:** along the top front edge, measure \((60 - 20)/2 = 20\) mm from each end. Those are the slot's sides. [B1]

**Depth:** from each mark draw 10 mm straight down, join the two bottoms, then draw the same lines across the 40 mm width at 30° to reach the back. [B1]

**Finish:** darken the edges you can see and rub out the box lines across the slot opening. [B1]

**Check.** The slot walls are vertical lines and its floor is parallel to the top. A common slip is to draw the depth at 30°.
:::

## Lines, sections and scales

A drawing uses a few line types, and each means something different.

:::html
<figure class="fig small"><svg viewBox="0 0 340 190" role="img" aria-label="Five sample lines with their names. Thick continuous line: visible edges and outlines. Thin dashed line: hidden edges. Thin long-dash dotted line: centre lines. Thin continuous line: dimensions, leaders (lines that point from a note to the feature it is about) and hatching. Thin continuous line with zig-zags: a break, where part of a long object is left out."><path class="ln sw2" d="M14 26L150 26"/><text class="tl" x="166" y="31">visible edge</text><path class="ln thin dash" d="M14 61L150 61"/><text class="tl" x="166" y="66">hidden edge</text><path class="ln thin" d="M14 96L32.4 96M36.4 96L39.4 96M43.4 96L61.8 96M65.8 96L68.8 96M72.8 96L91.2 96M95.2 96L98.2 96M102.2 96L120.6 96M124.6 96L127.6 96M131.6 96L150 96"/><text class="tl" x="166" y="101">centre line</text><path class="ln thin" d="M14 131L150 131"/><text class="tl" x="166" y="136">dimension, hatching</text><path class="ln thin" d="M14 166L66 166L72 157L84 175L90 166L150 166"/><text class="tl" x="166" y="171">break line</text></svg><figcaption>The five line types you will meet first. Thickness matters as much as the pattern: visible edges are drawn about twice as heavy as everything else.</figcaption></figure>
:::

Centre lines run through every hole and every round or symmetrical feature, and extend a little beyond it.

### Sections

Too many dashed lines make a view hard to read. Instead, imagine sawing the part in half and looking at the cut face.

:::def Section view
A view of a part as if it had been cut along a stated plane and the near half removed. Surfaces where material was cut are **hatched** with thin lines at 45°.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 412" role="img" aria-label="Top view of the bracket with a cutting plane line A to A through the centres of both holes, its arrows pointing towards the back. Below it, section A-A: the L-shaped outline with 45 degree hatching where the metal was cut, and unhatched gaps at the 16 millimetre and 10 millimetre holes."><path class="ln sw2" d="M74 140L266 140M74 12L266 12M74 140L74 12M266 140L266 12M112.4 140L112.4 12"/><path class="ln thin dash" d="M74 101.6L112.4 101.6M74 50.4L112.4 50.4"/><circle class="ln sw2" fill="none" cx="208.4" cy="76" r="16"/><path class="ln thin" d="M179.6 76L189.1 76M191.6 76L193.1 76M195.6 76L205.2 76M207.7 76L209.2 76M211.7 76L221.2 76M223.7 76L225.2 76M227.7 76L237.2 76"/><path class="ln thin" d="M208.4 104.8L208.4 95.3M208.4 92.8L208.4 91.3M208.4 88.8L208.4 79.2M208.4 76.8L208.4 75.2M208.4 72.8L208.4 63.2M208.4 60.7L208.4 59.2M208.4 56.7L208.4 47.2"/><path class="ln thin" d="M61.2 76L68.8 76M71.3 76L72.8 76M75.3 76L82.9 76M85.4 76L86.9 76M89.4 76L97 76M99.5 76L101 76M103.5 76L111.1 76M113.6 76L115.1 76M117.6 76L125.2 76"/><path class="ln thick" d="M42 76L61.2 76M278.8 76L298 76"/><path class="c1 sw2" d="M45.2 74L45.2 52" marker-end="url(#ahs)"/><text class="tl tb" x="45.2" y="94" text-anchor="middle">A</text><path class="c1 sw2" d="M294.8 74L294.8 52" marker-end="url(#ahs)"/><text class="tl tb" x="294.8" y="94" text-anchor="middle">A</text><text class="tl" x="170" y="162" text-anchor="middle">view from top, showing the cut</text><path class="ln thin" d="M74 357.6L83.6 348M74 368.8L94.8 348M74 380L106 348M85.2 380L117.2 348M96.4 380L128.4 348M107.6 380L139.6 348M118.8 380L150.8 348M130 380L162 348M141.2 380L173.2 348M152.4 380L184.4 348M163.6 380L192.4 351.2M174.8 380L192.4 362.4M186 380L192.4 373.6M74 312.8L83.6 303.2M74 324L94.8 303.2M74 335.2L106 303.2M74 346.4L112.4 308M83.6 348L112.4 319.2M94.8 348L112.4 330.4M106 348L112.4 341.6M224.4 352.8L229.2 348M224.4 364L240.4 348M224.4 375.2L251.6 348M230.8 380L262.8 348M242 380L266 356M253.2 380L266 367.2M264.4 380L266 378.4M74 223.2L77.2 220M74 234.4L88.4 220M74 245.6L99.6 220M78.8 252L110.8 220M90 252L112.4 229.6M101.2 252L112.4 240.8"/><path class="ln sw2" d="M74 380L192.4 380L192.4 348L112.4 348L112.4 303.2L74 303.2Z"/><path class="ln sw2" d="M224.4 380L266 380L266 348L224.4 348Z"/><path class="ln sw2" d="M74 252L112.4 252L112.4 220L74 220Z"/><path class="ln sw2" d="M74 303.2L74 252M112.4 303.2L112.4 252M192.4 380L224.4 380M192.4 348L224.4 348"/><path class="ln thin" d="M61.2 277.6L68.8 277.6M71.3 277.6L72.8 277.6M75.3 277.6L82.9 277.6M85.4 277.6L86.9 277.6M89.4 277.6L97 277.6M99.5 277.6L101 277.6M103.5 277.6L111.1 277.6M113.6 277.6L115.1 277.6M117.6 277.6L125.2 277.6"/><path class="ln thin" d="M208.4 392.8L208.4 383.3M208.4 380.8L208.4 379.3M208.4 376.8L208.4 367.2M208.4 364.8L208.4 363.2M208.4 360.8L208.4 351.2M208.4 348.7L208.4 347.2M208.4 344.7L208.4 335.2"/><text class="tl tb" x="150" y="406" text-anchor="middle">section A–A</text></svg><figcaption>Section A–A. The bracket is cut on the plane marked A–A in the top view and the front half is removed. Hatching marks the metal that the cut passed through; the holes are left blank.</figcaption></figure>
:::

The cutting plane is marked on another view by a **chain line** (the long-dash dotted pattern of the centre line above) with thick ends, arrows showing the direction you look, and letters. Note that a hole in a section is blank, but the edges you can see beyond the cut are still drawn across it.

:::warn Do not hatch shafts, bolts or ribs cut lengthwise
A shaft, bolt, nut, pin, **key** (a small bar set into slots in a shaft and in the part on it, so that they turn together) or thin **rib** (a thin stiffening wall) cut **along** its length is drawn unhatched, as if whole. Hatching it would suggest a solid block and would hide the shape. They are hatched only when cut **across**.
:::

### Scales

Large objects are drawn smaller and tiny ones larger.

:::def Scale
The ratio of a length on the drawing to the true length. **1:50** means the drawing is 50 times smaller than the object; **5:1** means it is 5 times larger.
:::

Common scales are 1:1, 1:2, 1:5, 1:10, 1:20, 1:50 and 1:100, and 2:1, 5:1 and 10:1 for small parts. **Dimensions always state the true size**, whatever the scale. Do not measure a drawing with a ruler to find a size: it may have been stretched by printing.

:::eg A workshop is drawn at 1:50. A wall measures 86 mm on the drawing. What is its true length? How long on the drawing is a 3.6 m bench at 1:20?
True length \(= 86 \times 50 = 4300\,\mathrm{mm} = 4.3\,\mathrm m\) [M1] [A1]

Drawing length at 1:20 \(= 3600/20 = 180\,\mathrm{mm}\) [M1] [A1]

**Check.** A scale of 1:20 draws things bigger than 1:50, so a 3.6 m bench taking 180 mm is reasonable.
:::

## Dimensioning

A dimensioned drawing is the part of the contract that gives numbers.

:::def Datum
A face, line or point from which other dimensions are measured, chosen because it is what matters when the part is used.
:::

:::steps
1. State **each size once**, on the view that shows the feature most clearly.
2. Give enough to make the part, and no more: the maker must never have to add or subtract.
3. Measure from datums, so that errors do not add up along a chain.
4. Write lengths in millimetres **without** the unit, and state "UNITS: mm" in the title block.
5. Mark diameters with \(\varnothing\) and radii with R.
6. Keep dimension lines outside the view and do not let them cross if you can avoid it.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 356 438" role="img" aria-label="Dimensioned first angle drawing of the bracket. Sizes in millimetres: overall length 60, base hole 42 from the left face, upright 12 thick, height 50, base 10 thick, width 40, holes 20 from the front face, upright hole diameter 16 at 32 above the bottom face, base hole diameter 10. A title block gives the name, material, general tolerance and scale."><path class="ln sw2" d="M46 160L190 160M190 160L190 136M74.8 136L190 136M74.8 136L74.8 40M46 40L74.8 40M46 160L46 40"/><path class="ln thin dash" d="M46 102.4L74.8 102.4M46 64L74.8 64M158.8 160L158.8 136M134.8 160L134.8 136"/><path class="ln thin" d="M36.4 83.2L43.5 83.2M46 83.2L47.5 83.2M50 83.2L57.2 83.2M59.7 83.2L61.2 83.2M63.7 83.2L70.8 83.2M73.3 83.2L74.8 83.2M77.3 83.2L84.4 83.2"/><path class="ln thin" d="M146.8 169.6L146.8 159.5M146.8 157L146.8 155.5M146.8 153L146.8 143M146.8 140.5L146.8 139M146.8 136.5L146.8 126.4"/><path class="ln sw2" d="M330 160L330 40M234 160L234 40M234 160L330 160M234 40L330 40"/><path class="ln thin dash" d="M234 136L330 136M294 160L294 136M270 160L270 136"/><circle class="ln sw2" fill="none" cx="282" cy="83.2" r="19.2"/><path class="ln thin" d="M253.2 83.2L262.7 83.2M265.2 83.2L266.7 83.2M269.2 83.2L278.8 83.2M281.2 83.2L282.8 83.2M285.2 83.2L294.8 83.2M297.3 83.2L298.8 83.2M301.3 83.2L310.8 83.2"/><path class="ln thin" d="M282 112L282 102.5M282 100L282 98.5M282 96L282 86.5M282 84L282 82.5M282 80L282 70.4M282 67.9L282 66.4M282 63.9L282 54.4"/><path class="ln thin" d="M282 169.6L282 159.5M282 157L282 155.5M282 153L282 143M282 140.5L282 139M282 136.5L282 126.4"/><path class="ln sw2" d="M46 300L190 300M46 204L190 204M46 300L46 204M190 300L190 204M74.8 300L74.8 204"/><path class="ln thin dash" d="M46 271.2L74.8 271.2M46 232.8L74.8 232.8"/><circle class="ln sw2" fill="none" cx="146.8" cy="252" r="12"/><path class="ln thin" d="M125.2 252L135.3 252M137.8 252L139.3 252M141.8 252L151.8 252M154.3 252L155.8 252M158.3 252L168.4 252"/><path class="ln thin" d="M146.8 273.6L146.8 263.5M146.8 261L146.8 259.5M146.8 257L146.8 247M146.8 244.5L146.8 243M146.8 240.5L146.8 230.4"/><path class="ln thin" d="M36.4 252L43.5 252M46 252L47.5 252M50 252L57.2 252M59.7 252L61.2 252M63.7 252L70.8 252M73.3 252L74.8 252M77.3 252L84.4 252"/><path class="ln thin" d="M43 40L21 40"/><path class="ln thin" d="M43 160L21 160"/><path class="ln thin" d="M24 40L24 160"/><path class="fi" d="M24 40L26.3 47L21.7 47Z"/><path class="fi" d="M24 160L21.7 153L26.3 153Z"/><text class="tl" transform="rotate(-90 19 100)" x="19" y="100" text-anchor="middle">50</text><path class="ln thin" d="M46 37L46 23"/><path class="ln thin" d="M74.8 37L74.8 23"/><path class="ln thin" d="M46 26L74.8 26"/><path class="fi" d="M46 26L53 23.7L53 28.3Z"/><path class="fi" d="M74.8 26L67.8 28.3L67.8 23.7Z"/><text class="tl" x="60.4" y="21" text-anchor="middle">12</text><path class="ln thin" d="M193 136L217 136"/><path class="ln thin" d="M193 160L217 160"/><path class="ln thin" d="M214 136L214 160"/><path class="fi" d="M214 136L216.3 143L211.7 143Z"/><path class="fi" d="M214 160L211.7 153L216.3 153Z"/><text class="tl" transform="rotate(-90 209 148)" x="209" y="148" text-anchor="middle">10</text><path class="ln thin" d="M46 303L46 325"/><path class="ln thin" d="M146.8 276.6L146.8 325"/><path class="ln thin" d="M46 322L146.8 322"/><path class="fi" d="M46 322L53 319.7L53 324.3Z"/><path class="fi" d="M146.8 322L139.8 324.3L139.8 319.7Z"/><text class="tl" x="96.4" y="317" text-anchor="middle">42</text><path class="ln thin" d="M46 328L46 347"/><path class="ln thin" d="M190 303L190 347"/><path class="ln thin" d="M46 344L190 344"/><path class="fi" d="M46 344L53 341.7L53 346.3Z"/><path class="fi" d="M190 344L183 346.3L183 341.7Z"/><text class="tl" x="118" y="339" text-anchor="middle">60</text><path class="ln thin" d="M234 163L234 191"/><path class="ln thin" d="M330 163L330 191"/><path class="ln thin" d="M234 188L330 188"/><path class="fi" d="M234 188L241 185.7L241 190.3Z"/><path class="fi" d="M330 188L323 190.3L323 185.7Z"/><text class="tl" x="282" y="183" text-anchor="middle">40</text><path class="ln thin" d="M282 51.4L282 23"/><path class="ln thin" d="M330 37L330 23"/><path class="ln thin" d="M282 26L330 26"/><path class="fi" d="M282 26L289 23.7L289 28.3Z"/><path class="fi" d="M330 26L323 28.3L323 23.7Z"/><text class="tl" x="306" y="21" text-anchor="middle">20</text><path class="ln thin" d="M313.8 83.2L352 83.2"/><path class="ln thin" d="M333 160L352 160"/><path class="ln thin" d="M349 83.2L349 160"/><path class="fi" d="M349 83.2L351.3 90.2L346.7 90.2Z"/><path class="fi" d="M349 160L346.7 153L351.3 153Z"/><text class="tl" transform="rotate(-90 344 121.6)" x="344" y="121.6" text-anchor="middle">32</text><path class="ln thin" d="M222 40L268.4 69.6"/><path class="fi" d="M268.4 69.6L261.3 67.8L263.8 63.9Z"/><path class="ln thin" d="M222 40L196 40"/><text class="tl" x="209" y="35" text-anchor="middle">⌀16</text><path class="ln thin" d="M179.1 196L152.8 241.6"/><path class="fi" d="M152.8 241.6L154.3 234.4L158.3 236.7Z"/><path class="ln thin" d="M179.1 196L207.1 196"/><text class="tl" x="193.1" y="191" text-anchor="middle">⌀10</text><path class="ln sw2" d="M244 238L270 231L270 257L244 250Z"/><path class="ln thin" d="M238 244L247 244M249 244L250.5 244M252.5 244L261.5 244M263.5 244L265 244M267 244L276 244"/><circle class="ln sw2" fill="none" cx="300" cy="244" r="13"/><circle class="ln sw2" fill="none" cx="300" cy="244" r="6"/><path class="ln thin" d="M281 244L290 244M292 244L293.5 244M295.5 244L304.5 244M306.5 244L308 244M310 244L319 244M300 225L300 234M300 236L300 237.5M300 239.5L300 248.5M300 250.5L300 252M300 254L300 263"/><rect class="ln" fill="none" x="8" y="362" width="340" height="68"/><path class="ln thin" d="M8 385L348 385"/><path class="ln thin" d="M8 408L348 408"/><path class="ln thin" d="M196 362L196 430"/><text class="tl" x="16" y="378">BRACKET</text><text class="tl" x="204" y="378">DRG No. B-001</text><text class="tl" x="16" y="401">Aluminium alloy 6082</text><text class="tl" x="204" y="401">SCALE 1:1</text><text class="tl" x="16" y="424">General tol. ±0.2</text><text class="tl" x="204" y="424">UNITS: mm</text></svg><figcaption>A dimensioned drawing of the bracket in first angle. Every size appears once, on the view that shows it most clearly, and positions are measured from the left face and the bottom face.</figcaption></figure>
:::

:::def Title block
A box on the drawing that records its name and number, material, scale, units, general tolerance, projection symbol, who drew and checked it, and its revision.
:::

:::eg A plate has three holes in a row. One drawing gives the distances between neighbouring holes (chain dimensioning: 20, 20, 20 from the left edge); another gives all positions from the left edge (20, 40, 60). Each dimension has a tolerance of ±0.1 mm. How far can the third hole be from its intended position in each case?
**Chain:** the third hole's position is the sum of three dimensions, so the errors can add: \(\pm(0.1 + 0.1 + 0.1) = \pm 0.3\,\mathrm{mm}\) [M1] [A1]

**Datum:** the third position is a single dimension: \(\pm 0.1\,\mathrm{mm}\) [B1]

**Decide.** Dimension from the datum whenever the positions matter relative to that face. Chain dimensions are right only if the spacing between neighbours is what matters.
:::

:::warn Do not double-dimension
Giving the overall length **and** all the parts that make it up over-defines the drawing. With tolerances they can disagree, and the maker cannot know which to obey. Leave one out, or mark it in brackets as a reference size.
:::

## Tolerances and fits

No part is made exactly to size. A 25 mm shaft might measure 24.987 or 25.004. So a drawing says how far out it may be.

:::def Tolerance
The total amount a size is permitted to vary: the upper limit minus the lower limit.
:::

:::def Limits of size
The largest and smallest sizes that are acceptable. A dimension such as \(30 \pm 0.1\) gives limits of 29.9 and 30.1 mm.
:::

A **bilateral** tolerance allows both ways, such as \(30 \pm 0.1\). A **unilateral** one allows only one way, such as \(30^{+0.2}_{\;0}\). The **general tolerance** in the title block applies to every dimension without its own.

Tolerance costs money. Holding ±0.5 mm needs only a saw and a drill. Holding ±0.01 mm needs grinding, a temperature-controlled room and inspection of every part.

:::key Choosing a tolerance
Make each tolerance **as wide as the function allows**, and no wider. Ask what goes wrong if this size is at its limit. If nothing does, loosen it.
:::

### Fits between a hole and a shaft

When one part goes inside another, what matters is the **gap** or **overlap** between them.

:::def Clearance fit
A fit in which the hole is always larger than the shaft, so there is always a gap. The shaft can slide or turn.
:::

:::def Interference fit
A fit in which the shaft is always larger than the hole, so the parts must be forced, heated or cooled to assemble, and then grip each other.
:::

:::def Transition fit
A fit in which either a small gap or a small overlap can occur, depending on the actual sizes. Used to locate parts accurately, such as a gear on a shaft.
:::

:::formula Clearance from limits
\[\text{maximum clearance} = \text{largest hole} - \text{smallest shaft}\]
\[\text{minimum clearance} = \text{smallest hole} - \text{largest shaft}\]
A negative clearance is an **interference** of that size.
:::

The **basic size** is the named size, such as 25 mm, that both limits are measured from. A **deviation** is a limit minus the basic size: it says how far above (\(+\)) or below (\(-\)) the named size a limit lies.

In the usual **hole basis** system the hole keeps its lower limit at the basic size, and different shaft sizes give the different fits. That suits manufacturing, because drills and **reamers** (tools that trim a drilled hole to an accurate size) make holes of fixed sizes, and shafts are easy to **turn** to any size: to cut on a lathe, a machine that spins the part against a cutting tool.

For a 25 mm basic size, a common sliding fit is named H7/g6: the hole may be \(+0.021\) or \(0\) mm from 25, and the shaft \(-0.007\) to \(-0.020\) mm. The letters show the position of the zone and the numbers its width.

:::html
<figure class="fig small"><svg viewBox="0 0 340 262" role="img" aria-label="Three pairs of tolerance zones about the zero line at 25 millimetres. Clearance fit: hole 0 to plus 21 micrometres, shaft minus 20 to minus 7. Transition fit: hole 0 to plus 21, shaft plus 2 to plus 15. Interference fit: hole 0 to plus 21, shaft plus 35 to plus 48."><path class="ax" d="M10 164L330 164"/><rect class="f1 s-ink sw1" x="24" y="109.4" width="32" height="54.6"/><text class="tl tb" x="40" y="141.7" text-anchor="middle">H</text><text class="ts" x="40" y="103.4" text-anchor="middle">+21</text><rect class="f3 s-ink sw1" x="64" y="182.2" width="32" height="33.8"/><text class="tl tb" x="80" y="204.1" text-anchor="middle">S</text><text class="ts" x="80" y="176.2" text-anchor="middle">−7</text><text class="ts" x="80" y="230" text-anchor="middle">−20</text><text class="tl" x="60" y="250" text-anchor="middle">clearance</text><rect class="f1 s-ink sw1" x="132" y="109.4" width="32" height="54.6"/><text class="tl tb" x="148" y="141.7" text-anchor="middle">H</text><text class="ts" x="148" y="103.4" text-anchor="middle">+21</text><rect class="f3 s-ink sw1" x="172" y="125" width="32" height="33.8"/><text class="tl tb" x="188" y="146.9" text-anchor="middle">S</text><text class="ts" x="188" y="119" text-anchor="middle">+15</text><text class="ts" x="188" y="172.8" text-anchor="middle">+2</text><text class="tl" x="168" y="250" text-anchor="middle">transition</text><rect class="f1 s-ink sw1" x="240" y="109.4" width="32" height="54.6"/><text class="tl tb" x="256" y="141.7" text-anchor="middle">H</text><text class="ts" x="256" y="103.4" text-anchor="middle">+21</text><rect class="f3 s-ink sw1" x="280" y="39.2" width="32" height="33.8"/><text class="tl tb" x="296" y="61.1" text-anchor="middle">S</text><text class="ts" x="296" y="33.2" text-anchor="middle">+48</text><text class="ts" x="296" y="87" text-anchor="middle">+35</text><text class="tl" x="276" y="250" text-anchor="middle">interference</text><text class="tl" x="10" y="14">deviation from 25.000 mm / μm</text><text class="ts" x="40" y="180" text-anchor="middle">0</text></svg><figcaption>Tolerance zones for a 25 mm hole and three shafts, with deviations in micrometres (thousandths of a millimetre) and the vertical scale hugely enlarged. H is the hole zone and S the shaft zone. Where S lies wholly below H there is always a gap; wholly above, the shaft is always the bigger part.</figcaption></figure>
:::

:::eg A hole is made to 25.000 to 25.021 mm and a shaft to 24.980 to 24.993 mm. Find the greatest and least clearance, and name the type of fit.
**Greatest clearance:** largest hole with smallest shaft.
\[25.021 - 24.980 = 0.041\,\mathrm{mm}\] [M1] [A1]

**Least clearance:** smallest hole with largest shaft.
\[25.000 - 24.993 = 0.007\,\mathrm{mm}\] [M1] [A1]

Both are positive, so there is always a gap: a **clearance fit**. [B1]

**Check.** The spread of clearance, \(0.041 - 0.007 = 0.034\), equals the two tolerances added, \(0.021 + 0.013\).
:::

:::eg A bearing hole is 40.000 to 40.025 mm and the shaft that goes into it is 40.009 to 40.025 mm. Classify the fit.
Greatest clearance \(= 40.025 - 40.009 = 0.016\,\mathrm{mm}\) [M1] [A1]

Least clearance \(= 40.000 - 40.025 = -0.025\,\mathrm{mm}\), an interference of 0.025 mm. [M1] [A1]

One extreme gives a gap and the other an overlap: a **transition fit**. [B1]

**Check.** The shaft zone starts inside the hole zone, so some pairs will slide and some will need a tap with a soft mallet.
:::

:::eg A pulley must be fixed on a 25 mm motor shaft so that it never turns on it, and it must later be removed for maintenance with a puller. A second part, a lever, must swing freely on the same size of shaft. Which of the three fits would you choose for each? (A design decision.)
**Pulley:** it must not slip, but must come off with a tool. A light interference fit holds it. A clearance fit would let it spin and wear; a heavy interference fit might need a press and damage the parts when removed. [B1] [B1]

**Lever:** it must move, so choose a clearance fit, such as the H7/g6 pair above, which keeps the play small. [B1] [B1]

**Note.** A real pulley often uses a key or a set screw (a small screw through the pulley that presses on the shaft) as well, so that the torque does not rely on friction alone.
:::

## Tolerance stack-ups

Assemble several parts and their tolerances add up. A designer must check the gap left at the end.

:::def Tolerance stack-up
The combined variation of a chain of dimensions, which decides the variation of a gap, an overlap or an overall size.
:::

:::key Two ways to add tolerances
For \(n\) parts in a chain with tolerances \(\pm t_1, \pm t_2, \ldots, \pm t_n\):
- **Worst case:** \(T = t_1 + t_2 + \ldots + t_n\). Every part is at its worst limit at once. It never fails, but it is often much stricter than needed.
- **Root-sum-square (RSS):** \(T = \sqrt{t_1^2 + t_2^2 + \ldots + t_n^2}\). Sizes that vary **independently** and at random partly cancel.
:::

Why squares? When independent random errors add, their **variances** (the squares of their standard deviations) add, as you will find in [The normal distribution](#math.s1.normal). If each tolerance is about three standard deviations, then the total tolerance is three standard deviations of the sum, and the rule above follows. RSS predicts the range that almost all assemblies fall in, not every one.

:::html
<figure class="fig small"><svg viewBox="0 0 340 190" role="img" aria-label="Section of a gearbox housing with an internal length of 50.00 plus or minus 0.10 millimetres holding four spacers side by side, each 12.40 plus or minus 0.08 millimetres, leaving a small gap at the right-hand end."><path class="f2 s-ink sw1" d="M14 46L30 46L30 116L308 116L308 46L324 46L324 132L14 132Z"/><rect class="f1 s-ink sw1" x="30" y="62" width="64" height="54"/><text class="tl" x="62" y="94" text-anchor="middle">1</text><rect class="f1 s-ink sw1" x="94" y="62" width="64" height="54"/><text class="tl" x="126" y="94" text-anchor="middle">2</text><rect class="f1 s-ink sw1" x="158" y="62" width="64" height="54"/><text class="tl" x="190" y="94" text-anchor="middle">3</text><rect class="f1 s-ink sw1" x="222" y="62" width="64" height="54"/><text class="tl" x="254" y="94" text-anchor="middle">4</text><path class="ln thin" d="M30 43L30 23"/><path class="ln thin" d="M308 43L308 23"/><path class="ln thin" d="M30 26L308 26"/><path class="fi" d="M30 26L37 23.7L37 28.3Z"/><path class="fi" d="M308 26L301 28.3L301 23.7Z"/><text class="tl" x="169" y="21" text-anchor="middle">50.00 ± 0.10</text><path class="ln thin" d="M30 119L30 160"/><path class="ln thin" d="M94 119L94 160"/><path class="ln thin" d="M30 156L94 156"/><path class="fi" d="M30 156L37 153.7L37 158.3Z"/><path class="fi" d="M94 156L87 158.3L87 153.7Z"/><text class="tl" x="30" y="178">12.40 ± 0.08 each</text><path class="c1 sw2" d="M297 160L297 110" marker-end="url(#ahs)"/><text class="tl" x="303" y="178" text-anchor="end">gap</text></svg><figcaption>Four spacers in a housing. The gap is what is left over, so every tolerance in the loop finds its way into it. The gap is drawn larger than life.</figcaption></figure>
:::

:::eg A gearbox housing is \(50.00 \pm 0.10\) mm long inside. It holds four spacers, each \(12.40 \pm 0.08\) mm. The gap must be between 0.10 and 0.80 mm. Is the design acceptable?
**Nominal gap:** \(50.00 - 4 \times 12.40 = 0.40\,\mathrm{mm}\) [B1]

**Worst case:** \(T = 0.10 + 4 \times 0.08 = 0.42\,\mathrm{mm}\), so the gap runs from \(-0.02\) to \(0.82\,\mathrm{mm}\) [M1] [A1]

**RSS:** \(T = \sqrt{0.10^2 + 4 \times 0.08^2} = 0.19\,\mathrm{mm}\), so the gap is usually from 0.21 to 0.59 mm [M1] [A1]

**Decide.** By worst case the design fails: in the extreme the spacers do not even fit. By RSS it passes easily. The choice depends on the cost of a bad assembly. For a safety part, or a small batch that cannot be sorted, use worst case. [B1]
:::

:::eg Improve the gearbox design above so that it passes by worst case. Should you tighten the housing or the spacers?
**Housing** to ±0.05: \(T = 0.05 + 0.32 = 0.37\), giving a gap of 0.03 to 0.77 mm. The minimum is still below 0.10. [M1] [A1]

**Spacers** to ±0.05: \(T = 0.10 + 4 \times 0.05 = 0.30\), giving 0.10 to 0.70 mm. This passes. [M1] [A1]

**Decide.** Tighten the spacers. There are four of them, so each change counts four times. In general, **improve the tolerance that contributes most**. Spacers are also simple parts, easy to grind accurately. [B1]
:::

## Surface finish and geometric tolerances

A size can be right while the part is rough, bent or tilted. Two more sets of symbols control that.

### Surface texture

:::def Surface roughness, \(R_a\)
The average distance of a surface profile above and below its mean line, in micrometres. A smaller number means a smoother surface.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 312" role="img" aria-label="Surface texture symbols: a tick alone means any process; a tick with a bar means material must be removed by machining; a tick with a circle means no material may be removed; a tick with Ra 1.6 sets a roughness of 1.6 micrometres. Below, a feature control frame with three boxes: the perpendicularity symbol, the tolerance 0.05 and datum letter A, and a datum triangle labelled A on a base face."><path class="ln sw2" d="M28 31L40 52L64 10"/><text class="tl" x="44" y="72" text-anchor="middle">any process</text><path class="ln sw2" d="M104 31L116 52L140 10"/><path class="ln sw2" d="M104 31L128 31"/><text class="tl" x="120" y="72" text-anchor="middle">machine it</text><path class="ln sw2" d="M180 31L192 52L216 10"/><circle class="ln sw2" fill="none" cx="192" cy="38" r="7"/><text class="tl" x="196" y="72" text-anchor="middle">do not</text><text class="tl" x="196" y="88" text-anchor="middle">machine</text><path class="ln sw2" d="M254 31L266 52L290 10"/><path class="ln sw2" d="M254 31L278 31"/><path class="ln sw2" d="M290 10L336 10"/><text class="tl" x="293" y="25">Ra 1.6</text><text class="tl" x="276" y="72" text-anchor="middle">roughness</text><path class="ln-m thin dash" d="M8 104L332 104"/><rect class="ln sw2" fill="none" x="100" y="130" width="150" height="34"/><path class="ln sw2" d="M144 130L144 164"/><path class="ln sw2" d="M206 130L206 164"/><path class="ln sw2" d="M122 138L122 157"/><path class="ln sw2" d="M110 157L134 157"/><text class="tl" x="175" y="152" text-anchor="middle">0.05</text><text class="tl" x="228" y="152" text-anchor="middle">A</text><path class="ln-m" d="M122 188L122 170" marker-end="url(#ahs)"/><text class="tl" x="122" y="202" text-anchor="middle">symbol</text><path class="ln-m" d="M175 188L175 170" marker-end="url(#ahs)"/><text class="tl" x="175" y="202" text-anchor="middle">zone</text><path class="ln-m" d="M228 188L228 170" marker-end="url(#ahs)"/><text class="tl" x="228" y="202" text-anchor="middle">datum</text><path class="ln sw2" d="M100 262L250 262"/><path class="fi" d="M163 262L187 262L175 275Z"/><path class="ln" d="M175 275L175 284"/><rect class="ln sw2" fill="none" x="163" y="284" width="24" height="24"/><text class="tl tb" x="175" y="301" text-anchor="middle">A</text><text class="tl" x="175" y="253" text-anchor="middle">face used as datum A</text></svg><figcaption>Top: surface texture symbols. Bottom: a feature control frame, read left to right, and the datum it refers to.</figcaption></figure>
:::

Ordinary **milling** (cutting with a spinning, toothed cutter) or turning leaves roughly \(R_a\) 1.6 to 6.3 μm. Grinding can reach a few tenths of a micrometre. Smoother costs more, so ask for it only where it matters: sliding faces, seals and bearing seats.

:::eg A surface profile is measured at six equally spaced points, giving heights of \(+2, -1, +3, -2, -1, -1\) μm from the mean line. Estimate \(R_a\).
The heights add to zero, so the line they are measured from is the mean line. \(R_a\) is the average of the **sizes**, ignoring signs.
\[R_a = \frac{2 + 1 + 3 + 2 + 1 + 1}{6} = 1.67\,\mu\mathrm m\] [M1] [A1]

**Check.** It lies between the smallest and largest sizes, 1 and 3 μm. A real instrument takes thousands of points.
:::

### Geometric tolerances

A plate can be 10.00 mm thick everywhere and still be curved like a banana. **Geometric tolerances** control shape and position.

| Symbol | Name | What it controls |
|---|---|---|
| — | straightness | a line stays within a narrow zone |
| ▱ | flatness | a face lies between two parallel planes |
| ○ | circularity | a cross-section lies between two circles |
| ⌭ | cylindricity | a whole surface lies between two cylinders |
| ⊥ | perpendicularity | a face or axis is square to a datum |
| ∥ | parallelism | a face or axis is parallel to a datum |
| ⌖ | position | a feature is near its true position |

These are written in a **feature control frame**: a box holding the symbol, the size of the tolerance zone, and the datum letter or letters.

:::eg A frame reading \(\perp\) | 0.05 | A points to the inner face of the bracket's upright. The datum A is the base face. State what it requires.
The face must lie between two parallel planes 0.05 mm apart. [B1]

Those planes are **perpendicular to datum A**, the base face. [B1]

**Check.** It says nothing about where the face is, only how it is tilted and how flat it is within that zone. The position is set by the dimension 12 and its own tolerance.
:::

## Diagrams are drawings too

Electrical and control engineers use drawings that show **connections and order**, not shape.

:::def Block diagram
A diagram of boxes, each a part or function, joined by arrows that show what passes from one to the next.
:::

:::def Flowchart
A diagram of the steps of a process or program, using standard shapes: rounded for start and stop, a parallelogram for input or output, a rectangle for an action and a diamond for a decision.
:::

:::def Circuit diagram
A drawing of a circuit with standard symbols, showing which components are connected to which, not where they are placed.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 470" role="img" aria-label="(a) Block diagram: temperature sensor, then microcontroller, then transistor switch, then fan, joined left to right by arrows. (b) Flowchart: start, read temperature, decision is temperature above 28 degrees, yes leads to fan on, no leads to fan off, then wait 1 second and loop back to read temperature."><text class="tl tb" x="8" y="16">(a) block diagram</text><rect class="f1 s-ink sw1" x="5" y="34" width="70" height="44" rx="3"/><text class="tl" x="40" y="53" text-anchor="middle">temp.</text><text class="tl" x="40" y="69" text-anchor="middle">sensor</text><rect class="f1 s-ink sw1" x="93" y="34" width="70" height="44" rx="3"/><text class="tl" x="128" y="53" text-anchor="middle">micro-</text><text class="tl" x="128" y="69" text-anchor="middle">controller</text><rect class="f1 s-ink sw1" x="181" y="34" width="70" height="44" rx="3"/><text class="tl" x="216" y="53" text-anchor="middle">transistor</text><text class="tl" x="216" y="69" text-anchor="middle">switch</text><rect class="f1 s-ink sw1" x="278" y="34" width="52" height="44" rx="3"/><text class="tl" x="304" y="61" text-anchor="middle">fan</text><path class="ln" d="M75 56L91 56" marker-end="url(#ahs)"/><path class="ln" d="M163 56L179 56" marker-end="url(#ahs)"/><path class="ln" d="M251 56L276 56" marker-end="url(#ahs)"/><path class="ln-m thin dash" d="M8 96L332 96"/><text class="tl tb" x="8" y="122">(b) flowchart</text><rect class="f2 s-ink sw1" x="130" y="132" width="80" height="28" rx="14"/><text class="tl" x="170" y="151" text-anchor="middle">start</text><path class="ln" d="M170 160L170 184" marker-end="url(#ahs)"/><path class="f1 s-ink sw1" d="M104 186L252 186L236 220L88 220Z"/><text class="tl" x="170" y="208" text-anchor="middle">read temperature</text><path class="ln" d="M170 220L170 242" marker-end="url(#ahs)"/><path class="f3 s-ink sw1" d="M170 244L232 278L170 312L108 278Z"/><text class="tl" x="170" y="283" text-anchor="middle">T &gt; 28 °C?</text><path class="ln" d="M108 278L70 278"/><path class="ln" d="M70 278L70 334" marker-end="url(#ahs)"/><rect class="f1 s-ink sw1" x="30" y="336" width="80" height="32" rx="0"/><text class="tl" x="70" y="357" text-anchor="middle">fan on</text><path class="ln" d="M232 278L270 278"/><path class="ln" d="M270 278L270 334" marker-end="url(#ahs)"/><rect class="f1 s-ink sw1" x="230" y="336" width="80" height="32" rx="0"/><text class="tl" x="270" y="357" text-anchor="middle">fan off</text><text class="tl" x="96" y="268" text-anchor="middle">yes</text><text class="tl" x="244" y="268" text-anchor="middle">no</text><path class="ln" d="M70 368L70 388"/><path class="ln" d="M270 368L270 388"/><path class="ln" d="M70 388L270 388"/><path class="ln" d="M170 388L170 406" marker-end="url(#ahs)"/><rect class="f1 s-ink sw1" x="122" y="408" width="96" height="32" rx="0"/><text class="tl" x="170" y="429" text-anchor="middle">wait 1 s</text><path class="ln" d="M170 440L170 458"/><path class="ln" d="M170 458L16 458"/><path class="ln" d="M16 458L16 171"/><path class="ln" d="M16 171L166 171" marker-end="url(#ahs)"/></svg><figcaption>One fan controller drawn two ways. The block diagram (a) shows the parts and what passes between them. The flowchart (b) shows the order in which the program does things.</figcaption></figure>
:::

A circuit diagram uses symbols that everyone agrees on. This course uses the rectangular resistor symbol; you meet many more in [Electrical engineering](#eng.electrical).

:::html
<figure class="fig small"><svg viewBox="0 0 340 180" role="img" aria-label="Series circuit diagram: a 9 volt battery, an open switch, a rectangular resistor symbol labelled 680 ohm and a light emitting diode symbol with two small arrows, joined in one loop."><path class="ln" d="M60 40L110 40"/><circle class="ln" fill="none" cx="113" cy="40" r="3"/><path class="ln sw2" d="M115 37L140 22"/><circle class="ln" fill="none" cx="147" cy="40" r="3"/><path class="ln" d="M150 40L200 40"/><rect class="ln sw2" fill="none" x="200" y="31" width="50" height="18"/><path class="ln" d="M250 40L290 40"/><path class="ln" d="M290 40L290 76"/><path class="ln sw2" d="M277 76L303 76L290 98Z"/><path class="ln sw2" d="M277 98L303 98"/><path class="ln" d="M290 98L290 140"/><path class="ln" d="M290 140L60 140"/><path class="ln" d="M60 40L60 80"/><path class="ln sw2" d="M44 80L76 80"/><path class="ln thick" d="M52 90L68 90"/><path class="ln" d="M60 90L60 140"/><path class="ln" d="M307 80L324 90" marker-end="url(#ahs)"/><path class="ln" d="M307 93L324 103" marker-end="url(#ahs)"/><text class="tl" x="130" y="62" text-anchor="middle">switch</text><text class="tl" x="225" y="68" text-anchor="middle">680 Ω</text><text class="tl" x="86" y="90">9 V</text><text class="tl" x="264" y="122" text-anchor="end">LED</text><text class="tl" x="84" y="76" text-anchor="middle">+</text></svg><figcaption>A circuit diagram uses agreed symbols and shows what is connected to what, not where the parts sit: a 9 V battery, a switch, a resistor and a light-emitting diode (LED) in series.</figcaption></figure>
:::

:::eg Read the circuit diagram above. When the switch is closed, the voltage across the LED is 2.0 V. Find the current.
The parts are in one loop, so the same current flows through all of them, and the voltages add to 9.0 V. [B1]

Voltage across the resistor \(= 9.0 - 2.0 = 7.0\,\mathrm V\) [M1]
\[I = \frac{V}{R} = \frac{7.0}{680} = 10.3\,\mathrm{mA}\] [A1]

**Check.** About 10 mA is a normal current for a small indicator LED. Without the resistor the current would be far too large and the LED would burn out.
:::

## CAD and design intent

Today most drawings come from **computer-aided design** (CAD). You build a model once and the software makes the views, the section and the title block for you, so they cannot disagree.

:::def Parametric model
A CAD model whose shape is controlled by named dimensions and relationships, so that changing one value updates the whole model and its drawings.
:::

:::def Assembly
A model of several parts put together with the relationships between them, such as a pin in a hole, used to check that they fit and move without colliding.
:::

:::def Design intent
The reasons behind a shape: which faces must line up, which sizes matter, and what should stay true when something changes.
:::

CAD adds real power: it computes volume and mass, detects clashes between parts, feeds computer-controlled machines and 3D printers, and keeps every view up to date. It does not decide tolerances for you, and it does not know whether your part will work.

:::eg A hole must always be centred on a plate whose length may later change. How should the CAD model be built?
Tie the hole to the **centre** of the plate, for example by making its position half the length, or by mirroring it about the middle line. [B1]

If instead the hole is placed 30 mm from the left edge, lengthening the plate leaves the hole off-centre. [B1]

**Check** by changing the length in the model and seeing whether the hole stays where it should. That is design intent made to work.
:::

:::eg A CAD model gives the volume of the aluminium bracket. Verify it by hand and find its mass, using a density of \(2700\,\mathrm{kg\,m^{-3}}\).
**Break into blocks.** The base is \(60 \times 40 \times 10 = 24\,000\,\mathrm{mm^3}\). The upright above it is \(12 \times 40 \times 40 = 19\,200\,\mathrm{mm^3}\), a total of \(43\,200\,\mathrm{mm^3}\). [M1]

**Subtract the holes.** Upright hole: \(\pi \times 8^2 \times 12 = 2413\,\mathrm{mm^3}\). Base hole: \(\pi \times 5^2 \times 10 = 785\,\mathrm{mm^3}\). [M1]

Volume \(= 43\,200 - 2413 - 785 = 40\,002\,\mathrm{mm^3} = 40.0\,\mathrm{cm^3}\) [A1]

**Mass** \(= 40.0 \times 2.70 = 108\,\mathrm g\) [A1]

**Check.** A lump of aluminium about the size of a matchbox weighs about this much. If the software said 1.08 kg you would suspect the units or the material setting.
:::

:::story The mirror made to the wrong shape
When the Hubble Space Telescope was launched in April 1990, its images came back blurred. The main mirror had been ground very precisely to a slightly wrong shape: near its edge it was too flat by an amount ten times larger than the tolerance. The test instrument used during grinding had a lens spaced 1.3 mm out of position, so the polishers were carefully working towards the wrong target. Astronauts fitted corrective optics in December 1993. A tolerance is only as good as the thing that checks it.
:::

:::exam Drawing and sketching in a design exam
- Sketch with a sharp pencil and use the isometric directions, even without a ruler-perfect finish.
- **Annotate**: label materials, processes, sizes and why you chose them. Words earn marks that lines alone do not.
- On an orthographic drawing, draw the projection symbol, keep views in line, and use the correct line types.
- State every dimension once, with its tolerance where it matters.
:::

:::board
OCR H404 Paper 2 has sketch-and-notes design problems worth many marks (two of 16 marks each in June 2025), so quick clear isometric sketching with notes is worth practising. See the design-and-technology guide in [the H404 exam chapter](#eng.exam.design).
:::

:::eg Spot the error: a hole is 16.00 to 16.05 mm and a pin is 15.95 to 15.98 mm. Find the greatest clearance.
A student wrote this answer.

Line 1: greatest clearance occurs with the largest hole

Line 2: and the largest pin

Line 3: \(16.05 - 15.98 = 0.07\,\mathrm{mm}\)

Line 1 is correct. **Line 2 is wrong: the greatest gap comes from the largest hole with the smallest pin.** The method is wrong, so it earns [M0] and line 3 [A0].

Correct working: \(16.05 - 15.95\) [M1]
\(= 0.10\,\mathrm{mm}\) [A1]

Check: the least clearance is \(16.00 - 15.98 = 0.02\), and the gap runs from 0.02 to 0.10 mm, a spread of 0.08, equal to the hole tolerance 0.05 plus the pin tolerance 0.03. The student's 0.07 does not fit that.
:::

:::try Practice
Q: A shaft is dimensioned \(18.00 \pm 0.02\) and a bush (a sleeve with a hole) is \(18.05 \pm 0.01\). State the limits of each and find the range of clearance.
A: Shaft 17.98 to 18.02, hole 18.04 to 18.06. Clearance from \(18.04 - 18.02 = 0.02\) to \(18.06 - 17.98 = 0.08\) mm.
Q: A drawing at 1:25 shows a beam as 148 mm long. Find the true length in metres.
A: \(148 \times 25 = 3700\,\mathrm{mm} = 3.7\,\mathrm m\).
Q: Name the line type for each: (a) a hidden edge, (b) the axis of a bolt hole, (c) a dimension line.
A: (a) thin dashed; (b) thin chain (long-dash dotted); (c) thin continuous.
Q: A washer assembly has three washers of \(2.00 \pm 0.05\,\mathrm{mm}\). Find the total thickness by worst case and by RSS.
A: Total 6.00 mm. Worst case \(\pm 0.15\,\mathrm{mm}\). RSS \(\sqrt{3 \times 0.05^2} = 0.087\), about \(\pm 0.09\,\mathrm{mm}\).
Q: A surface profile has heights \(+4, -2, +2, -4, +1, -1\) μm from the mean line. Find \(R_a\).
A: \((4 + 2 + 2 + 4 + 1 + 1)/6 = 2.33\,\mu\mathrm m\).
Q: A circle of diameter 30 mm is drawn on the top face of an isometric sketch. Estimate the axes of the ellipse.
A: Major \(1.22 \times 30 = 37\) mm, horizontal; minor \(0.71 \times 30 = 21\) mm, vertical.
Q: In a flowchart, which shape holds "is the button pressed?" and how many lines must leave it?
A: A diamond (decision), with two exits: yes and no.
:::

:::try Exam practice ★ to ★★★
Q: [2 marks] ★ State the difference between first-angle and third-angle projection.
A: In first angle each view is placed on the opposite side of the front view from the direction of viewing [B1]; in third angle it is placed on the same side. [B1]
Q: [3 marks] ★ A hole is \(30.10^{+0.05}_{\;0}\) and a shaft is \(30.00 \pm 0.05\) mm. Find the minimum and maximum clearance.
H: Hole limits are 30.10 and 30.15.
A: Shaft 29.95 to 30.05 and hole 30.10 to 30.15 [B1]
Minimum \(= 30.10 - 30.05 = 0.05\,\mathrm{mm}\) [B1]
Maximum \(= 30.15 - 29.95 = 0.20\,\mathrm{mm}\) [B1]
Q: [4 marks] ★★ A plan of a room is drawn at 1:50. It is 96 mm by 72 mm. Find the floor area in \(\mathrm{m^2}\).
H: Convert each side before multiplying.
A: \(96 \times 50 = 4800\,\mathrm{mm} = 4.8\,\mathrm m\) [M1] and \(72 \times 50 = 3600\,\mathrm{mm} = 3.6\,\mathrm m\) [A1]
Area \(= 4.8 \times 3.6\) [M1] \(= 17.3\,\mathrm{m^2}\) [A1]
Q: [5 marks] ★★ A hub with a hole of 60.000 to 60.030 mm is fitted on a shaft of 60.041 to 60.060 mm. Find the range of interference, name the fit and suggest one way to assemble it.
H: Interference is the shaft size minus the hole size.
A: Least interference \(= 60.041 - 60.030 = 0.011\,\mathrm{mm}\) [M1] [A1]
Greatest \(= 60.060 - 60.000 = 0.060\,\mathrm{mm}\) [A1]
An interference fit [B1]; press it on, or heat the hub (or cool the shaft) so it slides on and then grips. [B1]
Q: [6 marks] ★★ Three plates of \(10.0 \pm 0.2\), \(6.0 \pm 0.1\) and \(4.0 \pm 0.1\) mm are stacked. (a) Give the total thickness with its worst-case tolerance. (b) Give the RSS tolerance. (c) State which plate to improve first and why.
H: For (c) look at the largest tolerance.
A: (a) Total \(= 20.0\,\mathrm{mm}\) [B1], worst case \(\pm 0.4\,\mathrm{mm}\) [B1]
(b) \(\sqrt{0.2^2 + 0.1^2 + 0.1^2}\) [M1] \(= \pm 0.24\,\mathrm{mm}\) [A1]
(c) The 10 mm plate [B1], because its tolerance contributes most to the total (in RSS it gives 0.04 of the 0.06 sum of squares). [B1]
Q: [7 marks] ★★★ A housing of inside length \(42.00 \pm 0.10\) mm holds a bearing \(12.00 \pm 0.06\), a spacer \(18.00 \pm 0.05\) and a gear \(11.60 \pm 0.06\) mm, side by side. The end gap must be 0.15 to 0.65 mm. Assess the design.
H: The gap is the housing minus the three parts.
H: Compare both methods with the required range.
A: Nominal gap \(= 42.00 - 41.60 = 0.40\,\mathrm{mm}\) [B1]
Worst case \(= 0.10 + 0.06 + 0.05 + 0.06 = 0.27\) [M1], gap 0.13 to 0.67 mm [A1]
RSS \(= \sqrt{0.10^2 + 0.06^2 + 0.05^2 + 0.06^2} = 0.14\) [M1], gap 0.26 to 0.54 mm [A1]
Worst case fails slightly at both ends but RSS passes easily [B1]. Accept it if a rare bad assembly can be found and reworked; otherwise tighten the housing to \(\pm 0.07\). [B1]
Q: [6 marks] ★★★ A drawing gives the diameter of one hole on two views, one as ⌀12 and one as ⌀12.5. A hole position is dimensioned from two different faces, and the bolt holes have no centre lines. Explain each fault and what you would change.
H: Think about the rules for dimensioning and line types.
A: A size must be stated once [B1]; two values conflict, so keep one, on the view showing the circle. [B1]
A feature should be positioned from one datum [B1]; two datums give a chain that can disagree, so choose the face that matters in use. [B1]
Every hole needs centre lines to mark its axis and allow positions to be dimensioned [B1]; add thin chain lines through each. [B1]
:::

:::try Stretch for A*
Q: [6 marks] ★★★ In the gearbox example, suppose each size is normally distributed about its nominal value, with standard deviation one third of its tolerance, and the sizes are independent. (a) Find the standard deviation of the gap. (b) Estimate the probability that the gap is less than 0.10 mm. Comment on the worst-case result.
H: The variances of independent sizes add.
H: Find how many standard deviations 0.10 lies below 0.40.
A: (a) \(\sigma = \tfrac13\sqrt{0.10^2 + 4 \times 0.08^2}\) [M1] \(= 0.0629\,\mathrm{mm}\) [A1]
(b) \(z = \dfrac{0.10 - 0.40}{0.0629} = -4.77\) [M1], so \(P(Z < -4.77) \approx 9 \times 10^{-7}\) [A1]
About one assembly in a million is too tight [B1], although the worst case predicts an overlap. The worst case needs all five sizes at their extremes together, which almost never happens, provided the process really is centred and independent. [B1]
Q: [6 marks] ★★★ A steel bearing with an outside diameter of 40.010 mm is pressed into an aluminium bore of 40.000 mm at 20 °C. Expansion coefficients are \(23 \times 10^{-6}\,\mathrm{K^{-1}}\) for aluminium and \(12 \times 10^{-6}\,\mathrm{K^{-1}}\) for steel. At what temperature does the interference disappear, and why does this matter for a gearbox that warms up?
H: Each diameter grows by \(D \alpha \Delta T\).
H: Interference is lost when the bore has grown 0.010 mm more than the bearing.
A: The bore grows faster by \(40 \times (23 - 12) \times 10^{-6}\) mm per kelvin [M1] \(= 4.4 \times 10^{-4}\,\mathrm{mm\,K^{-1}}\) [A1]
\(\Delta T = \dfrac{0.010}{4.4 \times 10^{-4}} = 22.7\,\mathrm K\) [M1] [A1], so at about 43 °C [A1]
Above that temperature the bearing can turn in its housing and wear it. A tighter fit, a retaining compound or a steel liner is needed. [B1]
:::

:::quiz
? In first-angle projection, the view from the left is placed
- to the left of the front view
+ to the right of the front view
- above the front view
- below the front view
> First angle puts each view on the far side from the direction you looked.

? Which line type shows a hidden edge?
- a thick continuous line
- a thin long-dash dotted line
+ a thin dashed line
- a thin zig-zag line
> Visible edges are thick and continuous, centre lines are chain lines and zig-zags show a break.

? A shaft is made to 12.000 to 12.015 and its hole to 12.016 to 12.030. The fit is
+ a clearance fit
- an interference fit
- a transition fit
- impossible to classify
> The smallest hole, 12.016, still exceeds the largest shaft, 12.015, so there is always a gap.

? Four parts, each ±0.1 mm, are stacked. The RSS tolerance of the total is
- ±0.4 mm
- ±0.1 mm
- ±0.04 mm
+ ±0.2 mm
> The square root of 4 × 0.1² is 0.2. Worst case would be 0.4.

? In a section view, a bolt cut along its length is
- hatched at 45 degrees
+ left unhatched
- shown with dashed lines only
- omitted from the drawing
> Shafts, bolts, pins and ribs cut lengthwise are drawn unhatched.

? The overall length of a part is 100 and its three steps are dimensioned 30, 30 and 40. What is wrong?
- The steps should be given in metres
- There is nothing wrong
+ The drawing is double-dimensioned
- The sizes must be given in a table
> Four dimensions define three independent sizes. With tolerances they can conflict.

? A circle on the top face of an isometric drawing appears as
- a circle of the same size
- an ellipse tilted at 60 degrees
- a square rhombus
+ an ellipse with a horizontal major axis
> On the top face the major axis of the isometric ellipse is horizontal.

? Which statement about surface finish is correct?
+ A smaller Ra means a smoother surface
- Ra is measured in millimetres
- Every surface should be as smooth as possible
- The tick with a circle means machine it
> Ra is measured in micrometres; extra smoothness costs money. A tick with a circle means no material may be removed.
:::

:::checklist What you can now do
- [ ] I can read and sketch views in first-angle and third-angle projection and recognise their symbols.
- [ ] I can sketch an isometric view of a simple part, with ellipses for holes.
- [ ] I can use line types, sections, dimensions, scales and a title block.
- [ ] I can interpret and choose tolerances and work out the limits of clearance, transition and interference fits.
- [ ] I can calculate a tolerance stack-up by worst case and by root-sum-square.
- [ ] I can read basic surface-finish and geometric tolerance symbols.
- [ ] I can read block diagrams, circuit diagrams and flowcharts.
- [ ] I can say what CAD, parametric models and assemblies add, and how a drawing carries design intent.
:::

## Limits of the model

- Real parts are never perfect shapes, and geometric tolerancing has many more rules than shown here.
- RSS assumes each size is centred and varies independently. A tool that wears, or a machine set off-centre, breaks that assumption: see [Quality](#eng.quality).
- Tolerances change with temperature. Parts are specified at 20 °C.
- A drawing cannot prove a design works. It only says what to make; calculation and testing do the rest.

:::recap
- A drawing is a contract: shape, size, tolerance, material, finish.
- First angle: each view on the far side. Third angle: each view on the near side. State the symbol.
- Isometric: verticals vertical, other axes at 30°, holes as ellipses.
- Thick continuous: visible; thin dashed: hidden; thin chain: centre; thin continuous: dimensions and hatching.
- State each size once, from datums, in mm, with ⌀ and R.
- Clearance = hole − shaft. Always positive: clearance fit; always negative: interference; either: transition.
- Stack-up: worst case \(\sum t_i\); RSS \(\sqrt{\sum t_i^2}\) when sizes vary independently.
- \(R_a\) in μm: smaller is smoother. Geometric tolerances control shape and position against datums.
:::

:::links
- read: [Geometric dimensioning and tolerancing](https://www.gdandtbasics.com/) · GD&T Basics · clear pictures of every symbol and what it controls
- explore: [Onshape for education](https://www.onshape.com/en/education/) · Onshape · free browser CAD to make your own bracket and its drawing
- explore: [FreeCAD](https://www.freecad.org/) · FreeCAD · free and open-source CAD, with a drawing workbench
- practise: [Isaac Science problems](https://isaacscience.org/) · Isaac Science · practise the unit and geometry skills behind scales and fits
- practise: [OCR Design and Technology past papers](https://www.ocr.org.uk/qualifications/as-and-a-level/design-and-technology-h004-h006-h404-h406-from-2017/assessment/) · OCR · real sketch-and-notes design questions
- read: [Engineering ToolBox](https://www.engineeringtoolbox.com/) · reference tables for tolerances, materials and more

Links checked 23 December 2026.
:::

Next: [Statics: forces, moments and free-body diagrams](#eng.statics)
