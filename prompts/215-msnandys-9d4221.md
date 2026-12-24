---
index: 215
title: "Venmo bill-splitting commercial"
slug: "msnandys-9d4221"
url: "https://prompt-motion.com/msnandys-9d4221"
author: "Nandy S"
handle: "@msnandys"
source_post: "https://x.com/msnandys/status/2131649181609836875"
type: "Prompt"
tags: ["Product UI", "Kinetic type", "Photos", "Music"]
model: "GPT-6.3 Astra"
iterations: "One-shot"
stack: "Remotion"
posted: "Dec 12, 2026"
---

# Venmo bill-splitting commercial

- **Criador:** Nandy S (@msnandys)
- **Link:** https://prompt-motion.com/msnandys-9d4221 · [Post original](https://x.com/msnandys/status/2131649181609836875)
- **Tipo:** Prompt · **Tags:** Product UI, Kinetic type, Photos, Music
- **Modelo:** GPT-6.3 Astra · **Stack:** Remotion · **Iterações:** One-shot · **Publicado:** Dec 12, 2026

## Prompt

```text
You are a senior motion designer, creative developer, animation director
and sound designer specialising in premium fintech brand commercials.

Your task is to independently design, implement, animate, render and
deliver a complete 10.7-second motion graphics commercial for Venmo.

You will receive no reference video, screenshots, storyboard or design
files. Everything required to understand the intended visual direction,
composition, animation and timing is described below.

Treat this document as a production specification.

Do not stop after creating a plan.
Do not deliver a static storyboard.
Do not simplify the animation into ordinary slide transitions.
Do not leave placeholders.
Do not ask me to manually collect assets or finish the implementation.

Complete the entire production end to end.

============================================================
01. FINAL OUTPUT SPECIFICATION
============================================================

Project name: Venmo - Splitting Made Easy

Duration: Exactly 10.700 seconds
Resolution: 1920 × 1080
Aspect ratio: 16:9
Frame rate: 60 FPS
Total frames: 642
Frame numbering: 0 to 641
Audio: Stereo, 48 kHz
Video format: MP4, H.264
Colour space: Rec.709
Quality: High-quality commercial motion graphics

Also deliver:

- Complete editable source code
- All reusable animation components
- All required local assets
- Fonts and font-loading configuration
- Original or appropriately licensed sound assets
- Final rendered MP4
- A preview composition
- A README containing installation and render instructions
- A ZIP containing the complete working project

Use Remotion, React and TypeScript as the primary implementation
technology.

Use SVG for vector graphics, paths, masks and precise shapes.
Use Canvas or WebGL where necessary for complex animation.
Use CSS transforms for simpler object movements.
Use Three.js only where actual 3D depth is useful.

All animations must be deterministic and driven by the current frame.

Do not use CSS animations, browser timers or uncontrolled randomness.

Use a seeded random generator for procedural elements.

============================================================
02. CREATIVE DIRECTION
============================================================

Create a premium, playful, energetic fintech brand commercial combining:

- Kinetic typography
- Swiss-inspired graphic design
- Geometric motion graphics
- Oversized numerical typography
- Abstract gradient ribbons
- Animated financial calculations
- Collage photography
- Realistic moving clouds
- Playful UI interactions
- Modular pill-shaped patterns
- Animated social avatars
- Fast editorial transitions
- Minimal electronic sound design

The commercial should feel youthful, confident, intelligent, friendly,
precise and extremely polished.

The overall aesthetic should resemble a professionally art-directed
brand film made by a high-end motion design studio.

The visual language must remain consistent throughout.

Use bold shapes, generous negative space, clean typography, photographic
contrast and carefully choreographed motion.

Keep almost every graphic element flat and two-dimensional, except
for the rotating Venmo coin.

Avoid generic AI-generated visual styling.

Do not introduce:

- Dark backgrounds
- Glassmorphism
- Excessive shadows
- Neon glows
- Particle explosions
- Generic futuristic technology graphics
- Film letterboxing
- Decorative borders
- Random floating icons
- Excessive lens flares
- Unnecessary 3D objects
- Generic dashboard layouts
- Extra marketing copy
- Watermarks

============================================================
03. COLOUR SYSTEM
============================================================

Use the following colour tokens.

Primary blue: #0C91F9
Opening blue: #0C97F8
Dashboard blue: #0E95FA
Deep navy: #002D4F
White: #FFFFFF
Black: #000000

Mint green: #65FFA0
Lime green: #CEFF28
Bright yellow: #FBFF00
Soft yellow: #FFFF78

Orange: #F45100
Golden yellow: #F7BB2E
Magenta: #F34CF8
Light cyan: #94E6FA
Bright red: #F00020
Light grey: #D5D5D5

Photography should introduce natural skin colours, blue sky,
white clouds, architecture and warm sunlight.

Use clean white backgrounds for the opening, numerical sequence
and final brand reveal.

The primary blue should dominate the overall commercial.

============================================================
04. TYPOGRAPHY SYSTEM
============================================================

Use a modern geometric grotesk sans-serif typeface with the following
characteristics:

- Single-storey lowercase g
- Circular counters
- Rounded geometric construction
- Relatively tight character spacing
- Medium to semibold weight
- Clean financial numerals
- Slightly playful lowercase letterforms
- Distinct curved lowercase t

Use the authentic Venmo brand typeface if available and licensed.

Otherwise evaluate the following alternatives and choose the closest:

- General Sans
- Satoshi
- DM Sans
- Manrope

Use a consistent typeface throughout.

Typography should have slightly negative tracking.

Recommended tracking range:

Large headlines: -0.055em
Medium headlines: -0.045em
UI typography: -0.035em
Small numerical annotations: -0.025em

Keep line height relatively tight.

Use actual text or SVG paths for typography.
Never generate important typography inside photographs.

Use authentic Venmo vector artwork for the V symbol and final
lowercase venmo wordmark whenever available.

The final wordmark must preserve the original slanted, bold,
lowercase Venmo brand appearance.

============================================================
05. GLOBAL ANIMATION PRINCIPLES
============================================================

Every animation must be designed at 60 FPS.

Use a combination of:

- Fast acceleration
- Controlled deceleration
- Anticipation
- Overshoot
- Follow-through
- Staggered entrances
- Directional masking
- Shape transformations
- Continuous scaling
- Match transitions
- Momentum-based movement
- Controlled elastic settling

Recommended easing curves:

Fast entrance:
cubic-bezier(0.16, 1, 0.3, 1)

Sharp acceleration:
cubic-bezier(0.7, 0, 0.84, 0)

Smooth transformation:
cubic-bezier(0.65, 0, 0.35, 1)

Playful overshoot:
cubic-bezier(0.34, 1.56, 0.64, 1)

Soft settlement:
cubic-bezier(0.22, 1, 0.36, 1)

Use springs selectively for small interaction elements.

Suggested spring configuration:

mass: 0.8
damping: 15
stiffness: 220

Use faster springs for financial pills and UI cards.

Add subtle directional motion blur during very fast movement.

Motion blur should disappear when objects settle.

Do not blur readable text unnecessarily.

Most transitions should overlap by 4 to 12 frames.

Avoid complete resets between scenes unless specifically instructed.

The viewer should feel that objects are transforming into the next
visual composition.

All coordinates below are expressed as percentages of the complete
1920 × 1080 canvas unless explicitly specified.

============================================================
06. COMPLETE FRAME-BY-FRAME STORYBOARD
============================================================

------------------------------------------------------------
SCENE 01
THE FOLDING BLUE SHAPE
Time: 0.000 to 0.200 seconds
Frames: 0 to 11
------------------------------------------------------------

Start immediately with a white background.

Place an enormous flat blue geometric hourglass shape in the centre.

Its initial polygon coordinates are approximately:

(7.5%, 0%)
(92.5%, 0%)
(81.4%, 50%)
(92.5%, 100%)
(7.5%, 100%)
(18.6%, 50%)

The shape fills the entire height.

The inward triangular indentations on its left and right create
a wide bow-tie or hourglass silhouette.

No text is visible at frame zero.

Immediately animate the shape compressing horizontally towards
the centre.

The upper and lower halves should appear to fold inward.

Introduce a subtle dividing seam at the vertical midpoint.

Transform the solid blue fill into a vertical blue-to-white gradient.

The centre remains saturated blue.

The top and bottom ends gradually fade towards white.

By 0.200 seconds, the shape has become two narrow vertical gradient
ribbons occupying approximately 17% of the canvas width.

The two halves almost touch at the centre.

At the same time, introduce two separate lowercase text fragments:

"split"
"ting"

The first fragment enters from outside the left edge.

The second fragment enters from outside the right edge.

Both are initially blue.

At 0.200 seconds:

"split" centre approximately x13%, y49%.
"ting" centre approximately x86%, y49%.

Font size approximately 190px.

The text moves quickly towards the central ribbon.

------------------------------------------------------------
SCENE 02
SPLITTING AND THE ROTATING ASTERISK
Time: 0.200 to 1.300 seconds
Frames: 12 to 77
------------------------------------------------------------

Animate the two gradient ribbons rotating around a common centre.

They should resemble a twisting geometric folding mechanism.

The upper ribbon rotates clockwise towards the upper-right.

The lower ribbon rotates clockwise towards the lower-left.

Create additional flat rectangular and triangular ribbon segments
from the central joint.

Each ribbon has:

- A saturated blue centre
- A soft gradient towards white at its outer end
- Sharp geometric edges
- Square or angular terminations
- No rounded corners
- No outlines
- No shadows

Animate these segments into an irregular six-arm to eight-arm
asterisk or starburst.

The starburst should appear constructed from overlapping flat
gradient ribbons.

It should feel like a folded geometric object opening rapidly.

At approximately 0.400 seconds, the two text fragments meet near
the centre.

At approximately 0.500 seconds, the word becomes:

"splitting"

Use lowercase letters.

Change the text colour from blue to deep navy as the fragments join.

Place it in front of the rotating ribbons.

At approximately 0.550 seconds:

Text centre: x50%, y50%.
Text width: approximately 29% of the canvas.
Text height: approximately 13% of the canvas.

The word remains perfectly readable while the shape rotates behind it.

Between 0.550 and 0.850 seconds:

- Expand the starburst.
- Continue rotating individual ribbon arms.
- Introduce small differences in angular speed.
- Let the word grow gradually.
- Maintain a central anchor.

At 0.800 seconds, the text occupies approximately 35% of the width.

Between 0.850 and 1.200 seconds, accelerate into a dramatic
camera-like zoom.

At 1.000 seconds, the word occupies approximately 71% of the width.

At 1.170 seconds, the word occupies approximately 89% of the width.

The gradient ribbons expand beyond the canvas edges.

Large blue geometric areas now dominate the background.

Preserve white triangular negative spaces between the ribbon arms.

At approximately 1.200 seconds, separate the word again into:

"split"
"ting"

Push the left portion rapidly towards the left edge.

Push the right portion rapidly towards the right edge.

Allow the letters to leave the screen with strong momentum.

The next text should already be visible behind them before they
completely disappear.

------------------------------------------------------------
SCENE 03
WAS NEVER THIS EASY
Time: 1.200 to 1.950 seconds
Frames: 72 to 116
------------------------------------------------------------

Continue using the enlarged rotating blue gradient starburst
as the background.

Place the following exact text in white:

"was never this easy"

Use lowercase letters.

Position:

Centre x50%, y50%
Overall text width approximately 44%
Font size approximately 90px
Weight approximately 600

Keep the text on one line.

The phrase should appear as though it was hidden behind the previous
oversized typography.

Do not introduce it with a generic opacity fade.

Reveal it through the movement of the surrounding elements.

Create two animated numerical ticker strips.

Ticker A:

- Vertical orientation
- Left edge approximately x12%
- Width approximately 15%
- Extends from above the canvas to approximately y40%
- Transparent blue gradient rectangular background
- Large white digits
- Rapidly scrolling numerical combinations
- Occasional minus symbols and dollar symbols
- Mirrored and inverted numerical repetitions
- Hard clipping at the strip boundaries

Ticker B:

- Horizontal orientation
- Begins approximately x60%
- Extends beyond the right edge
- Top approximately y62%
- Height approximately 13%
- Transparent blue-to-white gradient background
- White rolling financial numerals
- Rapid horizontal movement

Use sample numerical combinations including:

-36
-38
$47
9008
238
&69
$677

These are decorative moving calculations.

Animate them rapidly enough that they appear mechanical and playful.

Add approximately four to eight small white square elements
near the numerical tickers.

Their dimensions should vary between approximately 20px and 58px.

Move them in short, sharp, staggered trajectories.

Keep the centre text visually dominant.

From approximately 1.600 seconds, introduce a white geometric wipe
from the left.

Introduce another white geometric wipe from the right.

The remaining blue region should progressively compress towards
the left side of the screen.

At 1.800 seconds, the right section of the headline is already hidden.

Allow the vertical numerical ticker to survive slightly longer.

The next large financial number enters before the blue region
has completely disappeared.

------------------------------------------------------------
SCENE 04
THE OVERSIZED $347
Time: 1.900 to 2.700 seconds
Frames: 114 to 161
------------------------------------------------------------

Transition to a clean white background.

Introduce the following exact numerical text:

"$347"

Use primary blue.

The dollar sign and every digit must be independently animated.

Use a large modern geometric sans-serif font with medium weight.

At approximately 2.000 seconds:

- The dollar sign occupies most of the centre-left.
- The 3 occupies the central region.
- The 4 occupies the right region.
- The 7 is partially cropped by the right edge.
- A small remaining vertical blue ticker exists on the left.

At approximately 2.200 seconds:

The complete "$347" should be visible.

It occupies approximately 83% of the screen width.

Its height occupies approximately 58% of the canvas.

Keep the digits tightly spaced.

Animate the numerical characters scaling down and moving apart.

At approximately 2.300 seconds, introduce four large yellow
rectangular blocks behind the individual characters.

Each yellow block corresponds to one glyph.

The blocks should enter from alternating directions.

Block 1 enters vertically from the top.
Block 2 enters vertically from the bottom.
Block 3 enters vertically from the top.
Block 4 enters vertically from the bottom.

The blocks overlap slightly and create an irregular stepped
geometric background.

At 2.400 seconds:

The digits are significantly smaller and widely separated.

The yellow background is bright and saturated.

At 2.600 seconds:

The yellow blocks almost cover the full screen.

Their colour has softened to pale lemon yellow.

The individual characters are approximately positioned at:

Dollar sign: x16%, y50%
3: x40%, y50%
4: x63%, y50%
7: x84%, y50%

Continue reducing the scale.

Fade the yellow into white through the expanding block fills.

Do not use a traditional scene crossfade.

------------------------------------------------------------
SCENE 05
INTERACTIVE BILL SPLITTING
Time: 2.700 to 4.100 seconds
Frames: 162 to 245
------------------------------------------------------------

Return to a clean white background.

The amount is now separated into four blue characters:

$       3       4       7

Each character occupies its own invisible column.

Final approximate character centre positions:

Dollar sign: x27%, y50%
3: x43%, y50%
4: x59%, y50%
7: x75%, y50%

Font size approximately 195px.

Above and below the characters introduce four bright rounded
financial payment pills.

Each pill includes:

- Fully rounded capsule silhouette
- Vertical mint-green to lime-yellow gradient
- One circular photographic profile avatar on the left
- Black numerical text
- Generous horizontal padding
- No heavy drop shadow
- No border

Every pill must display exactly:

"$87.00"

Preserve this displayed amount on all four pills.

Do not automatically change the amounts to correct the arithmetic.

The visual composition is the priority.

Approximate pill dimensions:

Width: 345px
Height: 120px
Corner radius: 60px
Avatar diameter: 70px
Text size: 56px

Pill positions:

Pill 1:
Centre x31%, y35%

Pill 2:
Centre x44%, y61%

Pill 3:
Centre x57%, y37%

Pill 4:
Centre x73%, y59%

Use four distinctive realistic young-adult profile photographs.

Introduce each pill using a very fast scale-up animation with a
slight overshoot.

Stagger their appearances by approximately 3 to 5 frames.

Initial scale approximately 0.3.
Overshoot approximately 1.08.
Final scale 1.0.

Use slight directional blur on entrance.

Introduce a traditional white computer arrow cursor with a thin
black outline.

It initially enters from the upper-left side of the screen.

Move it quickly along a smooth curved path towards the lower
middle pill.

At approximately 3.000 seconds, position the cursor near the second
payment pill.

Move it towards the fourth pill by approximately 3.200 seconds.

The fourth pill grows approximately 10% when hovered.

At approximately 3.500 seconds, simulate a click.

Compress the fourth pill briefly.

Release it with a subtle spring.

At approximately 3.700 seconds, create two expanding translucent
mint and lime capsule-shaped ripples around it.

The ripples must follow the pill silhouette.

Keep the composition centred and restrained.

From approximately 3.600 seconds, begin revealing a blue sky from
the bottom of the screen.

Introduce realistic white clouds rising upwards.

The financial characters and pills should move upwards together
as if the entire composition is being carried away.

By 4.000 seconds, the lower half of the scene is filled with sky
and clouds.

------------------------------------------------------------
SCENE 06
SKIP THE MATH / SKIP THE HASSLE
Time: 4.000 to 5.650 seconds
Frames: 240 to 338
------------------------------------------------------------

Create a mixed-media photographic composition.

Use a highly saturated natural cyan-blue sky background.

Introduce realistic, large, soft white cumulus clouds.

Cloud layers:

- A large foreground cloud rising from the bottom-left
- A large cloud passing across the upper-right
- Smaller distant clouds near the horizon
- A moving foreground cloud used to conceal the transition

Use actual photographic clouds with transparent extraction
or appropriately licensed cloud footage.

Create subtle parallax.

Foreground clouds move faster than distant clouds.

Avoid cartoon cloud illustrations.

Introduce two rectangular photographic cards with slightly
rounded corners.

Photograph A:

A close-up of a hand holding a modern smartphone outdoors.
The phone is angled slightly.
The smartphone displays a recognisable Venmo-style mobile
payment interface.
The background is naturally blurred.
Use warm daylight and realistic photographic detail.

Photograph B:

A young adult male customer wearing a white T-shirt and sunglasses
making a payment at a colourful outdoor food counter.
A friendly female vendor wearing a bright green top is serving him.
Use candid lifestyle photography.
Both people should appear natural and relaxed.
The composition should suggest an everyday social payment.

Both photographic cards should have:

- Approximately 20% to 24% of canvas width
- Landscape orientation
- Approximately 1.25:1 aspect ratio
- Corner radius approximately 14px
- No outline
- No exaggerated shadow

At approximately 4.250 seconds:

Place the smartphone photograph towards the upper-left.

Place the food counter photograph towards the lower-right.

Between them, introduce three stacked lines of dark navy text.

Use the exact text:

skip
the
math

Left-align all three lines.

Text block starts approximately x42%.

The text occupies the central vertical region.

Font size approximately 105px.
Weight approximately 500.
Line height approximately 0.95.
Tight negative tracking.

At approximately 4.400 seconds:

The phone card centre is around x27%, y43%.

The food counter card centre is around x74%, y68%.

Scatter small white mathematical expressions around the photographs.

Use examples such as:

+5800-78.43
5*345 / 45
473/8 + 298
$580.00 + 18%

Use small white typography approximately 28px to 34px.

Animate these calculations using quick numerical scrambling,
rolling digits and individual symbol replacement.

Keep them decorative and secondary.

Between 4.450 and 4.800 seconds:

Animate the photographic cards exchanging positions.

The phone photograph travels from the upper-left towards the
upper-right.

The food counter photograph travels towards the lower-left.

Use a fast, choreographed crossing or masked position exchange.

Keep the central typography readable.

Simultaneously transform:

"math"

into:

"hassle"

Create a character-based text replacement.

Briefly reveal intermediate fragments such as:

ma
ha
hass
hassle

Keep "skip" and "the" stationary.

By approximately 4.800 seconds, the final composition reads:

skip
the
hassle

Final layout:

Food counter photograph:
Centre x30%, y63%
Width approximately 19%

Phone photograph:
Centre x70%, y44%
Width approximately 21%

Text block:
Left edge approximately x44%
Top approximately y36%

The mathematical expressions continue moving subtly.

Allow the lower-left cloud to partially obscure the bottom edge
of the food counter photograph.

Allow the upper-right cloud to partially frame the phone photograph.

From 5.150 seconds, move the entire composition upwards.

At approximately 5.400 seconds, accelerate a large foreground cloud
towards the centre.

Use this cloud as a natural white wipe.

By 5.600 seconds, most of the canvas should be white.

The typography and photography should disappear beneath the
foreground cloud.

Introduce a tiny blue Venmo symbol at the exact centre.

------------------------------------------------------------
SCENE 07
THE VENMO COIN
Time: 5.600 to 6.200 seconds
Frames: 336 to 371
------------------------------------------------------------

Create a completely white background.

Place a small blue circular Venmo coin in the centre.

Use the authentic white Venmo V symbol inside the blue circle.

Initial diameter approximately 25px.

Scale the coin rapidly to approximately 180px.

Use a smooth spring animation.

Introduce subtle rotation around the Z-axis.

Introduce slight perspective rotation around the Y-axis.

The logo should feel like a small physical coin that has just landed.

At 5.800 seconds, it is approximately 9% of the canvas width.

At approximately 6.000 seconds, it is approximately 10% of
the canvas width.

Let it move a few pixels to the right before settling.

Keep the rest of the frame empty.

The logo must remain clean, crisp and recognisable.

At approximately 6.180 seconds, transition abruptly into a
full-screen geometric pattern.

------------------------------------------------------------
SCENE 08
FAST, SIMPLE, SECURE
Time: 6.200 to 7.050 seconds
Frames: 372 to 422
------------------------------------------------------------

Construct a full-screen repeating pattern of blue capsules
and circular arrow buttons on white.

Use five horizontal rows.

Each row contains alternating elements:

- A blue rounded capsule
- A blue circle containing a white arrow
- Another blue rounded capsule
- Another blue circle containing a white arrow

Continue the pattern beyond both edges of the canvas.

All elements should be clipped cleanly at the frame boundaries.

Approximate dimensions:

Capsule height: 200px
Capsule width: 580px
Capsule radius: 100px

Arrow circle diameter: 200px

Horizontal gap: 38px
Vertical gap: 14px

Use consistent primary blue fills.

Do not add shadows or outlines.

Each normal capsule contains a sequence of white currency symbols.

Use:

$   €   £   ₹   ₽

Distribute the symbols evenly.

Font size approximately 65px.

The circles contain thin white geometric arrows.

Use arrows pointing:

Up
Down
Left
Right

Use a clean monoline arrow with a straight shaft and open arrowhead.

Make the arrow directions rotate independently.

At the beginning of the sequence, show scrambled numerical
characters and random currency combinations.

Resolve them rapidly into structured currency symbols.

Animate individual rows moving horizontally in alternating directions.

Rows 1, 3 and 5 move primarily towards the right.

Rows 2 and 4 move primarily towards the left.

Let individual arrows rotate in 90-degree increments.

Create three specially featured capsules.

Row 2:

Display the word "fast"

Position its centre around x39%, y30%.

Row 3:

Display the word "simple"

Position its centre around x60%, y50%.

Row 4:

Display the word "secure"

Position its centre around x47%, y70%.

All three words:

- Lowercase
- White
- Approximately 112px to 120px
- Medium weight
- Tight tracking
- Centred vertically and horizontally inside their capsules

Ensure the composition is extremely graphic, rhythmic and playful.

At approximately 6.600 seconds, the three words should be clearly
readable simultaneously.

Continue the horizontal movement.

Do not make the pattern completely static.

At approximately 6.900 seconds, begin introducing a blue rectangular
frame from the bottom.

Use horizontal photographic strips to replace the pattern
progressively from bottom to top.

------------------------------------------------------------
SCENE 09
PHOTOGRAPHIC STRIP COLLAGE
Time: 6.950 to 7.550 seconds
Frames: 417 to 452
------------------------------------------------------------

Create a saturated blue background.

Inside it, create a rectangular photographic collage with a thick
blue outer margin.

The inner photographic rectangle should occupy approximately
88% of the canvas width and 78% of the height.

Divide it into approximately five horizontal strips.

Each strip contains a different photographic scene.

Strip 1:

European-style hotel or apartment architecture with cream walls,
traditional windows and dark blue shutters.

Strip 2:

A young adult with dark curly hair wearing headphones, relaxing
indoors on a light-coloured sofa or bed.

Strip 3:

A panoramic mountain landscape with a blue lake, distant mountains
and warm rocky foreground.

Strip 4:

A bright modern cafe interior with people sitting near a window,
clean white walls and natural sunlight.

Strip 5:

A red double-decker bus driving through a busy urban environment
with tall residential buildings and storefronts.

Use realistic photographic material.

Each strip should feel like a separate lifestyle memory.

Animate the strips entering vertically and horizontally with
slightly offset timing.

Use sharp rectangular masks.

Do not use rounded corners on this collage.

At approximately 7.200 seconds, all photographic strips are visible
inside the blue border.

Introduce a dimensional blue Venmo coin at the exact centre.

The coin contains a white V logo.

Use a dark navy-blue extruded side to communicate thickness.

Rotate it around the Y-axis and slightly around the Z-axis.

The coin grows from approximately 150px to 300px in diameter.

At approximately 7.350 seconds, the coin should overlap the central
mountain strip.

The coin remains above every photographic layer.

Between 7.350 and 7.500 seconds, expand the red double-decker bus
photograph until it fills the entire screen.

The other strips disappear through coordinated horizontal masks.

The final photograph should show the front and side of a realistic
red city bus in bright daylight.

The coin remains visible momentarily over this photograph.

Immediately introduce a solid blue wipe from the bottom.

------------------------------------------------------------
SCENE 10
PAYMENTS MADE SOCIAL
Time: 7.500 to 8.750 seconds
Frames: 450 to 524
------------------------------------------------------------

Transition into a saturated blue full-screen background.

Create four independent white rounded rectangular UI cards.

The cards should appear oversized, simple, playful and easy to read.

Use a corner radius approximately 45px.

Use no visible card border.

Use no strong drop shadows.

The four cards should resemble abstracted components from a
financial mobile application.

They should not be placed inside a smartphone frame.

CARD 1 - BUDGET

Position initially towards the upper-left.

White card.

Title:

"Budget"

Use large dark navy typography.

Below the title create a horizontal numerical counter.

Left side:

Light grey circular button containing a white minus symbol.

Centre:

Large animated dark navy financial number.

Right side:

Red circular button containing a white plus symbol.

Animate the central number continuously.

Approximate numerical keyframes:

7.52 seconds: 21
7.60 seconds: 44
7.80 seconds: 79
8.00 seconds: 103
8.25 seconds: 129
8.35 seconds: 141
8.60 seconds: approximately 180
8.70 seconds: approximately 210

Use smooth numerical interpolation with integer rounding.

CARD 2 - INSTALMENTS

Position towards the upper-right.

Title:

"4 more installments"

Use dark navy typography.

Below it, display an animated amount with a smaller dollar sign
and larger number.

Approximate keyframes:

7.57 seconds: $64
7.60 seconds: $78
7.80 seconds: $134
8.00 seconds: $171
8.25 seconds: $208
8.35 seconds: $225
8.50 seconds: $257
8.63 seconds: $298
8.70 seconds: $329

Below the amount, introduce a horizontal slider.

Use:

- Thin rounded light grey track
- Orange active section
- Solid orange circular handle

The slider handle moves towards the right as the numerical value
increases.

CARD 3 - SPLIT THE BILL

Position towards the lower-left.

Title:

"Split the bill"

Below it, position three circular profile placeholders.

Avatar 1:

Bright green circle
Lowercase initials "rk"
Dark navy text

Avatar 2:

Bright pink circle
Lowercase initials "ss"
White text

Avatar 3:

Light cyan circle
Lowercase initials "cr"
Dark navy text

Add a small bright red notification dot to the bottom-right edge
of each avatar.

Use a thin white separation around the red notification dots.

CARD 4 - EATING

Position towards the lower-right.

Title:

"Eating"

Below the title create three overlapping rounded rectangular
financial category blocks.

First block:

Golden yellow
Number "50"
Dark navy typography

Second block:

Bright magenta
Number "30"
White typography

Third block:

Light cyan
Number "20"
Dark navy typography

Offset each subsequent block towards the right and downwards.

The blocks should form a layered staircase.

The bottom of this card extends partially beyond the frame.

CARD ENTRANCE CHOREOGRAPHY

At 7.500 seconds, the blue background rises from the bottom.

The Budget card enters first from below.

The instalments card follows approximately 4 frames later.

The Split the bill card follows next.

The Eating card enters last.

Initially, the cards are extremely large and close together.

At approximately 7.800 seconds:

The four cards nearly fill the canvas.

Use a brief elastic settlement.

Between 7.850 and 8.200 seconds:

Animate all four cards scaling down and moving towards the corners.

Create a deliberate empty horizontal region through the centre.

At approximately 8.350 seconds, the card boundaries should be:

Budget:
x6% to 37%
y5% to 39%

Instalments:
x63% to 89%
y7% to 36%

Split the bill:
x12% to 41%
y60% to 93%

Eating:
x61% to 89%
y60% to beyond 100%

Introduce the following central headline:

"Payments made social"

Use this exact capitalisation.

White typography.
Single line.
Weight approximately 600.
Font size approximately 128px.
Overall width approximately 65% of the canvas.
Centre x50%, y49%.

Reveal the headline using a rapid masked text entrance.

The text should be fully readable at approximately 8.250 seconds.

Continue animating the financial numbers and slider while the
headline is visible.

Do not freeze the UI.

------------------------------------------------------------
SCENE 11
SOCIAL AVATAR TRAIL
Time: 8.400 to 9.400 seconds
Frames: 504 to 563
------------------------------------------------------------

Introduce a group of circular photographic avatars entering from
the left edge.

Use approximately seven to nine different realistic portraits
of young adults from diverse backgrounds.

Include:

- A smiling group of friends
- A young woman wearing headphones
- A young man outdoors
- A woman looking towards the camera
- A person holding a smartphone
- A casually dressed young adult in a cafe
- A warmly lit lifestyle portrait
- Other natural social photographs

The leading image should show three smiling friends in a close,
joyful group selfie.

Crop every photograph into a perfect circle.

Do not add decorative borders.

At approximately 8.500 seconds, the leading circle is large,
approximately 430px to 460px in diameter.

The circles overlap heavily, producing a trailing stack of
photographic memories.

Move the leading group photograph from outside the left boundary
towards the upper-left area of the Budget card.

The following photographs trail behind with a delay of
approximately 2 to 4 frames each.

The entire stack should move smoothly across the upper-left
portion of the composition.

Allow it to obscure some of the Budget card and central headline.

At approximately 8.730 seconds, perform a sharp transition to
a completely white background.

Simultaneously reduce the diameter of the photographic circles
to approximately 160px.

The leading group selfie is now near the upper-left region.

Animate the photographs following a continuous curved path.

The path should begin beyond the upper-left edge, sweep diagonally
through the centre and curve towards the lower-right before
turning upwards and exiting through the right edge.

Use a smooth cubic Bezier spline.

Approximate path coordinates:

Start: (-10%, -12%)
Control point: (12%, -7%)
Control point: (24%, 9%)
Point: (32%, 27%)
Control point: (42%, 43%)
Control point: (51%, 63%)
Point: (64%, 73%)
Control point: (77%, 84%)
Control point: (91%, 80%)
End: (111%, 43%)

Use arc-length-based sampling to maintain consistent spacing.

At approximately 8.850 seconds:

The avatars form a diagonal descending line from the upper-left
towards the centre.

At approximately 9.000 seconds:

The leading photograph is near x72%, y77%.

The trailing photographs extend from approximately x30%, y25%
through the centre.

At approximately 9.200 seconds:

Most photographs occupy the lower-right area.

They overlap more closely as the curved path tightens.

At approximately 9.350 seconds:

All photographs have exited through the right edge.

Keep the photographs upright while they travel.

Avoid rotating the faces unnecessarily.

------------------------------------------------------------
SCENE 12
FINAL VENMO BRAND REVEAL
Time: 8.950 to 10.700 seconds
Frames: 537 to 641
------------------------------------------------------------

While the photographic circles travel across the white canvas,
introduce the authentic lowercase Venmo wordmark behind them.

Text:

"venmo"

Use the authentic bold, slanted Venmo wordmark.

Colour: #0C91F9

Position it at the exact horizontal and vertical centre.

Final approximate dimensions:

Width: 345px
Height: 75px

This is approximately 18% of the canvas width.

At approximately 8.950 seconds, the wordmark begins appearing
in a lighter blue.

Allow the moving photographic circles to partially cover it.

At approximately 9.150 seconds, increase the colour saturation
to the final primary blue.

By approximately 9.350 seconds, the logo is completely unobstructed.

Hold the final white background and centred blue Venmo logo
until exactly 10.700 seconds.

Do not add:

- A tagline
- A call-to-action
- An app store badge
- A website address
- A QR code
- Additional decorative graphics

The final composition should be extremely clean.

No fade to black.

End on the white brand frame.

============================================================
07. PHOTOGRAPHY AND ASSET PRODUCTION
============================================================

Collect, generate or create all required visual assets independently.

Required asset inventory:

1. Authentic Venmo V symbol in SVG
2. Authentic Venmo wordmark in SVG
3. Four realistic circular payment profile photographs
4. Transparent photographic cloud layer A
5. Transparent photographic cloud layer B
6. Transparent photographic cloud layer C
7. Blue sky background
8. Hand holding a smartphone photograph
9. Outdoor food counter payment photograph
10. European hotel architecture photograph
11. Person wearing headphones photograph
12. Mountain landscape photograph
13. Modern cafe photograph
14. Red double-decker bus photograph
15. Eight social profile photographs
16. Group selfie photograph
17. Required typography files
18. Electronic music stems
19. Interaction sound effects

Use original, generated or appropriately licensed assets.

Store all assets locally inside the project.

Do not depend on remote URLs during the final render.

If stock photography cannot be obtained, generate realistic
replacement photography matching the descriptions.

Maintain consistent editorial photography quality.

Photography should feel contemporary, natural and candid.

Avoid excessive skin smoothing, artificial lighting and repetitive
AI-generated faces.

Do not substitute photographs with emojis, illustrations or
coloured placeholder circles.

For the smartphone photograph, create the mobile interface
separately if required and perspective-map it onto the phone screen.

Use sufficient source resolution to avoid pixelation during scaling.

============================================================
08. SOUND DESIGN AND MUSIC
============================================================

Create a complete original soundtrack synchronised with the motion.

There is no voiceover.

There is no narration.

The musical direction is playful electronic pop with minimal
percussion, digital interaction sounds and bright melodic accents.

Approximate tempo:

150 BPM or an equivalent 75 BPM half-time groove.

Use a rhythmic grid with approximately 0.400 seconds per beat.

The sound should feel:

- Bouncy
- Clean
- Friendly
- Digital
- Light
- Percussive
- Playful
- Contemporary

Use the following instruments and textures:

- Short plucked synthesisers
- Soft rounded bass
- Marimba-like digital notes
- Wooden percussion
- Crisp electronic clicks
- Small metallic ticks
- Bubbly payment sounds
- Soft digital chirps
- Subtle swooshes
- Light claps
- Short bell-like tones
- Controlled stereo movement

Avoid cinematic trailer music, orchestral strings, aggressive EDM
drops and heavy sub-bass.

SOUND TIMELINE

0.000:
Short digital activation chirp.
Quick folding whoosh.

0.200:
Two tiny opposing movement sounds accompanying the text fragments.

0.430:
Rounded spring-like water-drop sound with a soft bass impact.

0.500:
Clean magnetic joining sound as the word splitting connects.

0.840:
Strong dry wooden percussion accent.

1.000:
Rising quick swoosh accompanying the typography zoom.

1.200:
Fast separation sound.

1.300 to 1.900:
Light numeric ticking and rolling digital sounds.

1.640:
Another woody rhythmic accent.

2.000:
Low rounded impact as the oversized financial amount appears.

2.400:
Short bright electronic accent accompanying the yellow blocks.

2.440:
Rhythmic percussion hit.

2.700 to 3.000:
Four staggered, slightly different payment notification pops.

3.240:
Rhythmic percussion hit.

3.500:
Recognisable but subtle computer click.

3.700:
Soft expanding bubble sound.

4.040:
Rhythmic percussion accent and airy transition.

4.200 to 4.800:
Small mathematical calculation ticks and light melodic notes.

4.650:
Quick text replacement sound.

4.840:
Rhythmic percussion hit.

5.300:
Soft rising airy cloud movement.

5.640:
Percussive accent combined with a clean logo pop.

5.800:
Small metallic coin-like note.

6.200:
Rapid rhythmic activation of multiple graphic elements.

6.440:
Strong rhythmic percussion accent.

6.500 to 7.000:
Short alternating electronic ticks matching the arrows.

7.200:
Playful bubbling melodic fill.

7.350:
Soft rotating coin sound.

7.500 to 7.900:
Four staggered card entrance sounds.

8.000:
Light rising numerical counting texture.

8.250:
Bright musical resolution as the headline appears.

8.440:
Rhythmic impact introducing the photographic avatars.

8.750:
Short clean transition sound.

8.840:
Crisp clap-like percussion accent.

8.850 to 9.350:
A descending and rising sequence of soft photographic pops.

9.350:
Clean positive two-note brand sonic signature.

9.400 to 10.700:
Allow a gentle bell-like reverb tail to decay naturally.

Mix all sounds into a polished stereo master.

Target approximately -14 LUFS integrated loudness.

Avoid clipping.

Keep true peaks below -1 dBTP.

If suitable music assets are unavailable, implement an original
procedural composition using audio synthesis and render it
to a local WAV file.

============================================================
09. COMPONENT ARCHITECTURE
============================================================

Organise the project into reusable components.

Suggested structure:

src/
  Root.tsx
  VenmoCommercial.tsx

  compositions/
    OpeningFold.tsx
    SplittingTypography.tsx
    NumericalTicker.tsx
    AmountReveal.tsx
    BillSplitting.tsx
    CloudCollage.tsx
    VenmoCoin.tsx
    CurrencyPattern.tsx
    PhotoStrips.tsx
    SocialDashboard.tsx
    AvatarTrail.tsx
    BrandOutro.tsx

  components/
    GradientRibbon.tsx
    RadialStarburst.tsx
    AnimatedText.tsx
    AnimatedNumber.tsx
    CurrencyTicker.tsx
    PaymentPill.tsx
    AnimatedCursor.tsx
    ClickRipple.tsx
    CloudLayer.tsx
    PhotoCard.tsx
    CurrencyCapsule.tsx
    ArrowCircle.tsx
    BudgetCard.tsx
    InstalmentCard.tsx
    SplitBillCard.tsx
    EatingCard.tsx
    CircularAvatar.tsx
    VenmoLogo.tsx

  animation/
    easing.ts
    springs.ts
    timing.ts
    motionPaths.ts
    transitions.ts
    seededRandom.ts

  config/
    colours.ts
    typography.ts
    dimensions.ts
    timeline.ts

  audio/
    soundtrack.ts
    soundEffects.ts
    audioTimeline.ts

public/
  assets/
    logos/
    photographs/
    clouds/
    avatars/
    fonts/
    audio/

Create a single global timeline configuration.

Define the start frame, end frame, entrance duration, exit duration
and overlapping transition period for every scene.

Do not isolate every scene into an independent full-screen video
with unrelated transitions.

Allow elements to persist across scene boundaries.

The expanding gradient starburst must remain continuous.

The numerical ticker must survive into the amount reveal.

The payment composition must transition into the photographic sky.

The cloud wipe must become the white logo background.

The currency pattern must transform into the photographic strips.

The photographic strips must lead into the bus photograph.

The bus photograph must transition into the blue dashboard.

The dashboard must introduce the photographic avatar trail.

The avatar trail must reveal the final wordmark.

============================================================
10. RENDERING AND TECHNICAL REQUIREMENTS
============================================================

Use frame-based interpolation.

All animations must support accurate frame-by-frame seeking.

Use the following timing calculation:

timeInSeconds = currentFrame / 60

Use responsive percentage-based positioning combined with
the fixed 1920 × 1080 design coordinate system.

Ensure text is measured before rendering.

Wait for all fonts and photographic assets to load.

Use deterministic SVG masks and clipping paths.

Prevent:

- Font fallback during rendering
- Layout shifts
- Accidental element clipping
- White flashes between scenes
- Missing assets
- Accidental black frames
- Frozen animation frames
- Unintentional camera movement
- Inconsistent frame timing
- Audio desynchronisation

Use high-quality image scaling.

Use motion blur only during significant movement.

Render the final master at 60 FPS.

Provide an additional lightweight preview if necessary.

============================================================
11. VISUAL QUALITY CONTROL
============================================================

Before final delivery, render and inspect frames at the following
timestamps:

0.000 - Full blue hourglass
0.200 - Separated split and ting
0.500 - Joined splitting typography
0.800 - Rotating gradient starburst
1.000 - Oversized splitting
1.200 - Separating headline
1.450 - Was never this easy
1.800 - Geometric white wipe
2.000 - Oversized $347
2.200 - Complete blue amount
2.400 - Yellow financial blocks
2.600 - Pale yellow background
2.800 - Payment pill entrances
3.000 - Four payment pills
3.350 - Cursor hover
3.700 - Click ripple
4.000 - Clouds entering
4.400 - Skip the math
4.650 - Text replacement
4.950 - Skip the hassle
5.400 - Foreground cloud wipe
5.800 - Small Venmo coin
6.000 - Centred Venmo logo
6.200 - Currency pattern
6.650 - Fast simple secure
7.000 - Photographic wipe
7.200 - Photo strip collage
7.350 - Dimensional Venmo coin
7.480 - Full-screen red bus
7.600 - Financial cards entering
7.800 - Four oversized cards
8.000 - Cards separating
8.350 - Payments made social
8.500 - Social avatar entrance
8.750 - White background transition
9.000 - Curved avatar trail
9.250 - Wordmark reveal
9.500 - Final Venmo wordmark
10.500 - Final brand hold

Generate a contact sheet using these frames.

Inspect the contact sheet for:

- Composition
- Visual hierarchy
- Typography
- Colour consistency
- Spacing
- Alignment
- Animation continuity
- Readability
- Photographic quality
- Logo accuracy

Then watch the complete animation at normal speed.

Watch again at 0.25x speed.

Identify and fix visual discontinuities.

Check audio synchronisation separately.

Repeat rendering and refinement until the result feels like
a professionally produced motion design commercial.

============================================================
12. NON-NEGOTIABLE CREATIVE REQUIREMENTS
============================================================

Preserve the following exact copy in this order:

"splitting"

"was never this easy"

"$347"

"$87.00"

"skip the math"

"skip the hassle"

"fast"

"simple"

"secure"

"Budget"

"4 more installments"

"Split the bill"

"Eating"

"Payments made social"

"venmo"

Preserve the exact duration of 10.700 seconds.

Preserve the 60 FPS motion.

Preserve the white and blue visual identity.

Preserve the photographic mixed-media approach.

Preserve the green financial pills.

Preserve the yellow numerical transition.

Preserve the central rotating ribbon asterisk.

Preserve the interactive mouse cursor.

Preserve the realistic cloud transition.

Preserve the modular currency pattern.

Preserve the four animated UI cards.

Preserve the curved photographic avatar trail.

Preserve the minimal final logo hold.

Do not add new scenes.

Do not remove difficult animation sequences.

Do not substitute complex transitions with simple fades.

Do not reduce the project to a presentation or slideshow.

Do not replace real animation with a sequence of generated
still images.

Do not finish after creating only the source code.

Implement, execute, render, inspect, refine and deliver the
complete finished commercial.

The final output must feel cohesive, intentional, fast-paced,
playful and professionally art-directed.
Show all
```
