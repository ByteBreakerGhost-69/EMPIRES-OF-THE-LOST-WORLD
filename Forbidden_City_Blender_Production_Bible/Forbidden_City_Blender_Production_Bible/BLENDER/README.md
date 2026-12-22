# Blender tools

These are starter scripts, not final character generators. Claude Code should extend them through PRDs and test each operation.

## Windows examples
```powershell
& "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --background --python BLENDER/tools/blender_preflight.py
& "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --background --python BLENDER/tools/build_master_scene.py
```

## Notes
- Scripts are designed to be idempotent where applicable.
- They must not write to `SOURCE_ASSETS/`.
- Run from the project root or adjust paths only through a documented configuration.
- Test on a copy of the project before production.
