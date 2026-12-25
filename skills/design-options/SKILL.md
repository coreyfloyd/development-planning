---
name: design-options
description: Show the user a visual design choice as two to four labelled, verified pictures with a recommendation. Use when a layout, look or other visual question needs the user's pick.
---

# Design Options

The user decides a visual question by looking at pictures, not by reading
descriptions. Work these steps in order; they are the same in Claude Code and Codex.

## 1. Draw

Start from the product's current look, using the design sources the repository or
your brief lists. Draw two to four options that answer one question and differ in
ways the user can see, one picture per option, at the size the user will view it.
Build them with the visual tools in the running tool's catalog
([diagramming](../diagramming/SKILL.md) ships in this package) and capture each as
a raster image (PNG or JPEG).

## 2. Label

Give each option a code (`O1`, `O2`, ...) that is visible inside its picture and
repeated in the message. Never reuse a code for a different picture in the same
design job; a revised option gets a new code.

## 3. Verify

Before sending, open every image file with the running tool's image viewer. Reading
its source or listing the file is not a check. Confirm that it rendered completely,
the code and text are legible at viewing size, nothing is clipped or overlapping,
it shows what its caption says, and it exposes nothing the user should not see.
The user may read the ask on a phone, so also check each picture at phone width:
make a copy scaled down to about 390 px wide, open that copy, and confirm the
code and text are still legible. When an option drawn at desktop size fails this,
keep its layout and crop or zoom to the part that differs, treating every option
the same way so they stay comparable. Redraw only if cropping and zooming cannot
make it readable; then say in its caption that it is not the desktop layout, and
keep the options comparable. After any change, capture the picture and repeat
both checks. If you cannot open images, or cannot make a picture readable at
phone width, report the block and do not send the ask.

## 4. Ask

Never send a picture the user cannot read at phone width.
Send one ask: each picture with its code and a one-line tradeoff, the code you
recommend and why, and how to reply (a code, or what to change). Record with the
ask which image files you opened and what each check found.

Deliver the pictures by the first of these routes that is available:

1. **Reply-picture field.** When the reply route your brief or conversation gives
   you has a field for pictures, attach them to the same message as the ask.
2. **Resolved review-hosting binding.** Follow
   [visual-review](../visual-review/SKILL.md): resolve `review_hosting` (reuse the
   planning run's result when there is one), author one decision card holding the
   pictures, codes and recommendation, and deliver it through that binding. Embed
   the image files you verified as `data:` URIs in `<img>`, each with `alt` text
   giving its code and what it shows; pasted SVG markup is restyled by the page.
   From that skill's page structure use only the approval bar and the decision
   card. The bar shows the option codes and `CHANGES: <notes>` in place of its
   `APPROVE` codes. Assemble with `--render-only` first, open the
   page at phone and desktop widths, and check that every picture fits its card
   with its code and text legible. If you cannot view the page, do not use this
   route.

   The `local-html` default only writes a file on this machine. It counts as
   delivery when you know the user can open that file here. Send the ask naming
   the file, and receive the pick, through the
   [shared user interaction contract](../dev-plan/references/user-interaction.md):
   the active conversation in a user-started session, the launching agent's user
   channel when you were agent-launched. A path relayed to a user elsewhere shows
   them no pictures.

Never create or publish a standalone review page on a docs server: a web host that
publishes a document at its own URL for reading. A review system that holds the
ask as a review item and collects the reply is not one. This covers the hosting
binding too, so check it before running it: read a skill binding's instructions,
or the program and documentation a command binding's argv names. Running a
command binding publishes, so do not run it unless they show it creates no
docs-server page. When neither route can show the pictures to the user, report
delivery as blocked rather than describing the options in words.

When the hosting binding defines its own reply protocol, send the ask and receive
the pick through it. Otherwise use the route the
[shared user interaction contract](../dev-plan/references/user-interaction.md)
gives (the launching agent's user channel when you were agent-launched). Report a
block through that contract's route. Either way, wait for the pick as it requires:
silence, a delivery receipt or your recommendation is not an answer.
