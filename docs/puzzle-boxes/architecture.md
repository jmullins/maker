# Puzzle box architecture

Design the solve and reset sequence before concealing the moving parts.
Keep the enclosure, latch and decorative controls separate so each can
be tested on its own. A book-shaped exterior is one possible theme.

Use the [rail system](../shared/rail-system.md) to locate a replaceable
slider track. Keep the latch supported when decorative panels are removed.

## Proposed first mechanism

A sliding panel has a slot that clears a captive locking pin only when the
panel reaches its release position. Test the parts in an open frame.

| State | Expected behavior | Test |
| --- | --- | --- |
| Locked | Panel blocks pin travel and pin holds lid | Check that the lid stays shut through partial slider travel. |
| Aligned | Slot permits pin withdrawal | Slide to the stop and check clearance through the full pin stroke. |
| Released | Retracted pin clears lid | Open and close without catching the pin or dislodging parts. |
| Reset | Close lid, reinsert pin, return slider | Confirm the lid locks again without forcing the controls. |

## Enclosing the puzzle

Model the [mechanism](../shared/mechanisms.md) through its full travel.
Keep adhesive, fasteners and decorative layers outside that space. If a
spine band becomes the slider, test it again after wrapping. Removing an
unrelated skin should leave the latch engaged.

Prototype a maker-accessible recovery path through the [enclosure](../shared/enclosures.md)
and test it with the lid shut before installing permanent trim. Record the
move sequence, assembly order, reset steps and failure cases in the project.
See D14 and D15 in the [decision log](../decisions.md).
