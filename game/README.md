# Godot visual preview

Open the bundle-root `project.godot` with **Godot 4.5.1** and run the project. Keep the bundled `assets/` and `game/` folders beside it. There are no external asset paths, plugins, accounts or paid services needed.

This is a **single-pose visual preview**, not a completed platformer or run animation. The heroine remains a still image while the scenery scrolls slowly. It has no controls, HUD or audio. Disable `animate_parallax` on the scene node to inspect the original still composition.

From the bundle root, validate without opening a window or playing audio:

```text
godot --headless --audio-driver Dummy --editor --path . --import --quit
godot --headless --audio-driver Dummy --path . --script game/validate_preview.gd
```

Use your Godot executable name or full path in place of `godot`. These checks verify paths, source dimensions, placement and scene structure; they do not certify finished gameplay.

