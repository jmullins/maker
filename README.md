# Maker

Reusable Blender assets and tools for book nooks, decorative slipcases, clamshell boxes and puzzle boxes.

Start with [Blender setup](docs/blender-setup.md) to register the asset library
and generate a millimeter scene. Ordinary Git handles the source files.

| Directory | Contents |
| --- | --- |
| blender/libraries | Shared assets grouped by type |
| blender/addons | Independently installable Blender extensions |
| blender/scripts and blender/templates | Scene generators and starter files |
| projects | Individual builds |
| printing | Calibration results, slicer profiles and test pieces |
| tools | Build, export and validation utilities |
| tests | Checks that span projects |
| docs | [Conventions](docs/conventions.md), [design](docs/design-guidelines.md) and [printing](docs/printing.md) |

## Design direction

The [vision](docs/vision.md) links the shared fabrication guides.
Start with the [rail system](docs/shared/rail-system.md) and [joinery tests](docs/shared/joinery.md).

| Architecture | Project directory |
| --- | --- |
| [Book nooks](docs/book-nooks/architecture.md) | [Book nooks](projects/book-nooks/) |
| [Slipcases](docs/slipcases/architecture.md) | [Slipcases](projects/slipcases/) |
| [Clamshell boxes](docs/clamshells/architecture.md) | Planned |
| [Puzzle boxes](docs/puzzle-boxes/architecture.md) | [Puzzle boxes](projects/puzzle-boxes/) |

Check the [decision log](docs/decisions.md) for open questions and the
[roadmap](docs/roadmap.md) for the next prototype.

## Start a project

Create a kebab-case directory under the appropriate project category.
Keep editable models in `source/` and record dimensions, materials and
prototype results in a README. Add `parameters.json`, `scripts/`, `references/`,
`renders/`, `prints/` and `assembly/` as needed. Include a parts list and
assembly instructions for builds with hardware.

Commit editable sources and useful previews. Keep temporary output in
`build/`. STL exports are ignored by default. Review the size of binary
files before committing them.
