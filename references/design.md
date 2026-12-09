# Designing a thing: a device, a system, an interface

For the design of an optical or electrical system, a mechanism, an experimental set-up, a product, or an interface. The result is a design that meets its requirement under the conditions it will meet, with its margin and its trade-offs stated.

## The requirement

- Write the requirement as quantities with units, and the conditions under which they must hold. "Good image quality" is a wish. "MTF above 0.3 at 100 cycles per mm over the full field, from -20 to 60 degrees C" is a requirement.
- Separate what must be met from what is wanted, and rank the wants.
- Write the constraints that cannot be moved: size, mass, power, materials, what can be manufactured, what already exists in the system.

## Before optimising

- Estimate by hand what is achievable: first-order relations, limits set by physics, the scaling with each main parameter.
- Start from a design that is known to work, or from the simplest structure that could. Add complexity only when a named requirement cannot be met without it.
- Find the few parameters that control the result. Know what each does before letting a search move it.

## The measure of merit

- The quantity being optimised expresses the requirement itself. A stand-in that is easier to compute is watched against the real requirement.
- When several goals compete, state the trade-off and who decides it. A weighted sum hides a decision inside its weights.
- A search finds the flaws of its model. When an optimum looks too good, find out which assumption it is exploiting.

## Search

- Run from several starting points that differ in kind. A single start finds the nearest local optimum.
- Change the structure when changing the parameters has stopped helping.
- Confirm the result with a calculation independent of the one used in the search.

## Margin and tolerance

- Evaluate the design across its operating range, including the edges.
- Find how sensitive the result is to each parameter, and compare that with how well each can be made and held. A design that works only at its nominal values does not work.
- State the margin against each requirement.

## From design to thing

- Describe the design completely enough for someone else to build it.
- Say what must be measured on the built thing, and what value would show that the design is right.
- When the built thing differs from the design, find which assumption failed before adjusting anything.

## An interface or a product

- Start from what the user is trying to do, and what they look at first.
- Give one clear main structure, with secondary information available on demand.
- Judge a layout with real content in it.
- Follow the conventions the user already knows, and the ones the product already has.
- Show two or three real samples that differ in kind, and let the person choose.

## Reporting a design

The requirement; the design; the performance against each requirement, with margin; the sensitivities that matter; the trade-offs made, and why; what was not evaluated.

## Do not

- Optimise before the requirement is written down.
- Report performance at nominal values only.
- Accept an optimum without understanding why it is one.
- Add elements or parameters that no requirement calls for.
- Hide a trade-off inside weights.
- Present a simulated result as a measured one.
- Redesign what the person already decided, without saying so.
