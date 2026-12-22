# Working in Maker

- Follow docs/conventions.md and preserve hand-modeled work. Generate into a fresh path.
- Use docs/blender-setup.md for background execution and the template smoke test.
- Keep reusable assets in blender/libraries and preserve existing catalog UUIDs.
- Keep each add-on self-contained with its manifest, README and tests. Package its contents at the ZIP root under dist/.
- Keep geometry calculations independent of bpy where practical.
- For model changes, inspect a preview and check dimensions, manifold geometry and clearances. Report any checks skipped.
- Put temporary renders and generated exports in build/. Keep selected project previews in renders/.
