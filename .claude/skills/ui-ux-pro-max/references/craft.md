# Craft decisions

Short tests for choices the database cannot make for you.

## Hierarchy

- Blur the page or shrink it to 25 percent. One thing should still stand out, and it should be the thing that matters.
- Use one strong contrast instead of several weak ones. Size, weight, color and space each work better alone.
- Related items sit closer together than unrelated ones. Aim for at least twice the space between groups as inside them.
- When everything is in a box, nothing is. Try alignment and space first, then a line, then a surface.

## Type

- One family is enough for most products. Add a second only if it does a different job and looks clearly different.
- Large type needs tighter line height (0.95 to 1.15) and slightly tighter tracking. Body needs 1.5 to 1.7 and no tracking.
- Keep body lines between 45 and 75 characters.
- Skip steps in the scale. 16, 20 and 56 make a clearer page than 16, 18, 20, 24, 28 and 32.
- Check real words: long names, the longest language you support and numbers in columns.

## Color

- Take the first color from something real: the product, a material, the place, a photo.
- Give every color a job. If you cannot name the job, remove it.
- Use the accent for the main action and very little else.
- Tint neutrals slightly toward the main hue, or keep them fully neutral. Do not mix the two.
- Choose light or dark from where and when people use it. Both need the same care.

## Space and layout

- Change the rhythm. A page where every section has the same padding and width reads as a list.
- Let one element break the grid. Two breaks look like mistakes.
- Dense is fine for people who work in it all day. Loose is fine for people who visit once.

## Images

- Show the real thing in use. A true screenshot beats an abstract shape.
- If you have no image, make type or real data carry the page. Do not fill the gap with gradients or blobs.
- Crop with intent and keep one light direction across a set.

## Motion

- Actions people repeat all day get no animation, or under 100ms.
- Press feedback 100 to 150ms. Menus 150 to 200ms. Dialogs and sheets 200 to 300ms. Leaving is faster than arriving.
- Start quickly and settle: `cubic-bezier(.2, .8, .2, 1)`. Avoid `ease-in` on things that appear.
- Animate `transform` and `opacity`. Things grow from the place that opened them.
- With reduced motion, go straight to the end state.

## Words

- Buttons say the result: "Send invoice", not "Submit".
- Errors say what happened and what to do next.
- Empty screens show the first useful action.
- Read the headline aloud. If you would not say it to a customer, rewrite it.

## Last pass

Remove one thing. If the page is as clear without it, leave it out.
