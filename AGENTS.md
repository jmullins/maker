# Working in Maker

- Follow docs/conventions.md and preserve hand-modeled work. Generate into a fresh path.
- Use docs/blender-setup.md for background execution and the template smoke test.
- Keep reusable assets in blender/libraries and preserve existing catalog UUIDs.
- Keep each add-on self-contained with its manifest, README and tests. Package its contents at the ZIP root under dist/.
- Keep geometry calculations independent of bpy where practical.
- For model changes, inspect a preview and check dimensions, manifold geometry and clearances. Report any checks skipped.
- Put temporary renders and generated exports in build/. Keep selected project previews in renders/.

## Design continuity

Before design or implementation work, read docs/vision.md,
docs/decisions.md and docs/roadmap.md. Follow the vision links to the
relevant product architecture and shared guides. Keep reusable techniques
in docs/shared/ and product-specific constraints in each family’s architecture.
Treat proposed dimensions and hardware
as provisional. When a decision changes, record the reason in the decision log
and update affected documents in the same change. Preserve superseded entries.
Link prototype results from the roadmap to the project notes. Distinguish
physical tests from Blender checks and untested ideas.

## Commits

Do not add attribution lines, co-author trailers, or generated-by notices to any commit message.
