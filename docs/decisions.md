# Design decisions

Initial direction recorded 2026-12-22. Accepted means agreed direction.
Proposed identifies a preferred option awaiting a decision. Experimental
means a prototype is needed. Open means alternatives remain unresolved.
Superseded entries retain the reason for a change and link to their replacement.

| ID | Scope | Status | Decision or question | Rationale or evidence needed |
| --- | --- | --- | --- | --- |
| D01 | Shared | Accepted | Use parametric Blender generators and reusable assets | Vary scene and book dimensions while preserving repeatable fits. |
| D02 | Book nooks | Accepted | Separate the rectangular chassis from interchangeable bindings | Change the book’s appearance and reach internal parts without rebuilding scenery. |
| D03 | Shared | Accepted | Support hybrid fabrication | Combine printed structure and tooling with traditional bindings and hand-shaped terrain. |
| D04 | Book nooks | Proposed | Give each nook one independent power cable from a shared shelf panel | A book can come out without interrupting the next one. Start with three books. |
| D05 | Book nooks | Proposed | Use a Pi per media-capable nook | Linux, Ansible and local playback fit the existing workflow. Compare ESP32 for lights alone. |
| D06 | Shared | Experimental | Test magnetic retention with locating pins against sliding tabs | Check alignment, wrap wear and removal force on finished samples. |
| D07 | Book nooks | Open | Distribute 5 V directly or 12 V with local conversion | Compare loaded voltage at the farthest nook, heat, space and complexity. |
| D08 | Book nooks | Open | Choose the nook dimensions | The earlier 4-inch front opening is a scene target. A 100 mm outer frame cannot provide 101.6 mm of clear width. Measure the shelf and finished binding and check outsourced print limits. |
| D09 | Book nooks | Proposed | Start with a removable rear tray | Preserves floor space. Compare the lost tunnel depth against an underfloor tray. |
| D10 | Book nooks | Experimental | Consider a custom controller PCB after perfboard trials | Revisit once repeated builds show which connectors and mounting holes are stable. |
| D11 | Shared | Accepted | Group projects by product and reusable assets by function | A hinge or binding tool can serve multiple families without copying files. |
| D12 | Slipcases | Proposed | Use a lined sleeve with exterior decoration | Test insertion and removal on a dummy before trying a valued book. |
| D13 | Slipcases | Open | Fixed wrap or removable panels | Compare bulk, seam wear and access to the book. |
| D14 | Puzzle boxes | Proposed | Prototype a slider and captive pin in an open test frame | Observe the entire motion and reset sequence before hiding it. |
| D15 | Puzzle boxes | Open | Choose a recovery method for a jammed mechanism | Test access with the lid locked and confirm normal handling cannot bypass the puzzle. |
| D16 | Shared | Accepted | Develop modular printed joinery for mixed materials | Let the frame establish alignment before gluing board and applying finishes. |
| D17 | Shared | Experimental | Test separate perimeter carriers for glued bookboard | Verify that wrapped panels sit flush and detach without disturbing the frame. |
| D18 | Book nooks | Accepted | Keep the chassis front open | The interchangeable spine defines the viewing aperture. |
| D19 | Clamshells | Proposed | Build nesting trays with printed joinery and board inserts | Test finished clearances and the hinge sweep with a dummy book. |
| D20 | Shared | Open | Choose corner joints, continuous rails or a full frame per build | Compare Craftcloud quotes, dry-fit rigidity and assembly effort. |
| D21 | Shared | Accepted | Keep panel interfaces independent of material and finish | Fully printed, sheet and hybrid panels can share a frame. Wrapping and separate skins are optional. |
| D22 | Book nooks | Accepted | Support optional perforated scenery rails on the main frame | Build foam terrain on the bench and route wires and fibers behind it. |
| D23 | Book nooks | Experimental | Compare holes and side slots, and test where the lighting disconnect belongs | The wall should come out without damaging terrain or disturbing neighboring lights. |
| D24 | Book nooks | Accepted | Let one continuous scene span multiple apparent books | Front and rear facades can change the apparent volume count independently of the interior. |
| D25 | Book nooks | Proposed | Mount individual spines on a removable perimeter carrier | Test alignment across the opening and stiffness after repeated removal. |
| D26 | Shared | Experimental | Gild printed page-edge relief | Compare five pitch and depth pairs before committing to full panels. |
| D27 | Slipcases | Proposed | Prototype the sleeve before the powered cartridge | Confirm the finished opening and sliding clearance using the Mini 03 core dimensions. |
| D28 | Shared | Experimental | Separate magnetic ornament from board alignment | Test two interchangeable caps on the same slotted joint without disturbing the wrap. |
| D29 | Shared | Accepted | Keep decorative relief independent of structural profiles | Reuse the same surface on trim, spines and hardware, leaving contact areas clear. |
| D30 | Slipcases | Experimental | Finish each wall flat and conceal transitions under removable trim and magnetic caps | Compare channel fits and check bow, rubbing and trim retention with cured samples. |
| D31 | Shared | Accepted | 2026-12-22 · Use one flush-bottom [Case 02](../projects/slipcases/case-02/README.md) for books and a removable powered nook | Direct shelf support for books keeps the raised floor and electronics serviceable within the cartridge. |
| D32 | Slipcases | Experimental | 2026-12-23 · [Symmetric stepped panels](../projects/slipcases/case-02/FIT.md) | Rectangular laminates leave space for retaining lips on either resting face without routing board. |

When revising a choice, add the date, reasoning and relevant prototype link.
For a replacement, retain the old row as Superseded and reference the new ID.
