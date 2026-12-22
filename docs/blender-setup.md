# Blender setup

Use Blender 4.5 LTS as the initial baseline. In Preferences → File Paths →
Asset Libraries, add the repository's `blender/libraries` directory as Maker.
The catalog file defines seven categories. Assets appear after you mark
datablocks as assets, assign catalogs and save library files.

From the repository root, generate and reopen a clean test scene on macOS.
On other platforms set BLENDER to your Blender executable.

```sh
BLENDER=/Applications/Blender.app/Contents/MacOS/Blender
"$BLENDER" --background --factory-startup --python-exit-code 1 \
  --python blender/scripts/create_template.py -- build/test-print.blend
"$BLENDER" --background build/test-print.blend --python-exit-code 1 \
  --python tests/check_template.py
```

The generator refuses to overwrite existing files. Choose a fresh path for
each run. Use a project source path for a new design or an ignored build
path for a disposable scene.
