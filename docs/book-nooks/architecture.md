# Book nook architecture

The shared interface is where the finished binding meets the structure.
The frame carries the scene and wiring. The binding can come off while
the scene stays in place. The details below are a proposed layout for
[prototyping](../roadmap.md). See the [decision log](../decisions.md) for status.

## Work from the opening outward

Keep the front fully open. The sides, rear structure, roof and floor
must hold the chassis square with the spine removed. The removable spine
defines the aperture, from a torn leather portal to a full reveal. Keep
attachment points and cable routes outside the clear opening.

Test short wraparound spine returns on the front posts of the
[rail frame](../shared/rail-system.md). Check whether the spine can come
off with both covers installed. A printed curved substrate can carry
raised bands under continuous leather. The 60 mm slice is a binding
sample only. Use full-height spine and cover parts where feasible.

Use the shelf-facing spine as the front. Measure the clear sightline through
the finished tear separately from the bare frame opening. A curled edge can
hide a light source or accidentally obscure the focal point.

| Dimension group | Include |
| --- | --- |
| Scene | Clear width, height and depth, viewing angle and space for effects |
| Chassis | Posts, rails, mounting surfaces, cable routes and electronics space |
| Finished book | Cover thickness, wrap, overhang, curved spine, rear skin and protruding decoration |
| Shelf fit | Finished size plus plug clearance, cable bend and room to release panels |

Keep binding attachment points relative to the frame. A new spine profile
should leave the frame unchanged. Generate a clearance model for each plug
and its removal path before placing nearby scenery.

## One scene behind several spines

A wider chassis gives the scene more space. The removable facade determines
how many books it resembles. Two broad spines and three narrower ones can
fit the same frame without moving scenery, lights or wiring. Keep the interior
continuous, with no partitions or posts at the apparent book boundaries.

Lay out one opening across the whole front before splitting the decorative
surfaces. Try mounting individually finished spines on a common perimeter
carrier so the opening stays aligned when the facade comes off. Check that
the widest span stays rigid with the facade removed.

The rear can repeat the spines or show separate gilded page blocks. Continue
the divisions across the top and bottom with shallow false cover edges.
Keep rear electronics access clear.

## Mechanical assemblies

Use the shared [binding](../shared/bookbinding.md) and
[enclosure](../shared/enclosures.md) measurements for the following parts.

| Assembly | Proposed construction | Service access |
| --- | --- | --- |
| Frame | Corner posts, perimeter rails and adjustable crossmembers | Clip on foam supports, light brackets and cable retainers before adding covers |
| Spine | Rounded substrate with raised bands and a layered torn opening | Release from a hidden finger recess, clear of fragile torn edges |
| Covers | Wrapped board or textured prints extending beyond the page block | Lift from a supporting ledge after releasing the retainers |
| Page edges | Textured head, tail and gilded rear fore-edge | Remove the rear panel independently to reach the electronics |
| Electronics tray | Standoffs for controller and distribution board with cable strain relief | Disconnect power, expose labeled plugs and withdraw the tray without pulling scene wires |

Try locating pins and steel targets in the skins with captive magnets in
the frame. Compare with sliding tabs. Keep the fasteners clear of wrap
folds. A hinged cover is a separate experiment.

## Removable scenery rails

Clip thin perforated uprights between the upper and lower frame rails.
Position them to follow the terrain. A pair can carry a foam wall that
lifts out as one piece, leaving the chassis and exterior binding intact.
Keep the clip releases accessible from the service side.

From outside to inside, allow space for the cover, a wiring cavity, the
uprights and carved foam. Give the foam dedicated attachment pads so glue
stays clear of the routing holes. Compare round holes for mounting clips
with open-sided slots for laying in terminated wires and optical fibers.
Use smooth guides at turns and respect the chosen fiber’s minimum bend radius.

Try a removable addressable strip carrier for broad light and a separate
LED bank for end-glow fibers. Isolate adjacent pixels with opaque dividers.
Each bundle shares one pixel’s color and timing. Keep the fibers with the
foam wall and disconnect the bundle at an accessible ferrule, or mount
the bank on the wall and disconnect one electrical plug.

### First bench test

Use two short uprights, a scrap of XPS foam, one preterminated cable and
a fiber bundle ending in a miniature crystal. Route everything with the
panel on the bench. Install it, light the crystal, then remove and reinstall
the panel without cutting foam or pulling on the fibers. Compare brightness
before and after, inspect for pinching and record any loose clips or flex.
Leave rail thickness, hole spacing and stand-off depth open until tested.

## Power and effects

Use the [electronics guide](../shared/electronics.md) for load and cable tests.

The starting proposal for three adjacent books is a shared low-voltage
supply with a separate protected branch to each nook. Each branch carries
power and return in one cable. Removing a nook leaves its neighbors connected.

```text
Shelf supply → distribution panel → individual branch → recessed inlet
    Inside each nook
    Inlet → local regulation if needed → distribution board
                                         ├─ controller → optional display
                                         └─ lighting power
    Controller → LED data interface → addressable lights
```

The earlier 5 V concept uses a local perfboard with copper rails, a Pi
power lead and detachable LED harnesses. The alternative distributes 12 V
and converts it to 5 V inside each nook. Leave space for conversion and
ventilation until the load tests settle the choice. Connector ratings,
branch protection and supply sizing remain open.

Route flexible leads up the rear corners with accessible takeoffs at the
floor, walls and roof. Use removable covers so terminated cables can be
laid into channels. Provide slack for servicing and block stray light at
pass-throughs. Keep the floor and ceiling available for a pool diffuser,
sky panel or optional Pepper’s Ghost display and angled reflector.

A Raspberry Pi could run local media and lighting sequences, with Ansible
for deployment and Homebridge for shelf-wide controls. A lighting-only
build could use an ESP32. Keep the external power connection independent
of the controller choice.

## Scenes that test the design

| Scene | What it asks of the system |
| --- | --- |
| The Well of Ascension | Preserve the view down a rocky tunnel to a luminous pool. Hide lights behind broken geodes and leave room for a ladder and square ceiling hatch. |
| Stormlight chasm | Support an arrow-studded bridge high over a dark void. Keep the space beneath it clear and conceal the overhead light source. |

These scenes pull the design in different directions. A deep rear compartment
shortens the tunnel. A tall electronics base takes space from the chasm.
Try both sightlines before settling on a common frame.
