extends SceneTree
## Headless contract checks, not a claim of visual approval or finished gameplay.
var checks := 0
var failures := 0
func _initialize() -> void:
	call_deferred("run")
func check(value: bool,label: String) -> void:
	checks += 1
	if value: print("PASS: ",label)
	else:
		failures += 1
		printerr("FAIL: ",label)
func run() -> void:
	var packed = load("res://game/preview.tscn")
	check(packed is PackedScene,"Portable main scene loads")
	if not packed is PackedScene:
		quit(1)
		return
	var preview = packed.instantiate()
	root.add_child(preview)
	await process_frame
	preview.set_process(false)
	check(preview.textures.size()==4,"All four canonical bundle textures load")
	if preview.textures.size()!=4:
		preview.queue_free()
		await process_frame
		quit(1)
		return
	check(preview.textures.heroine.get_size()==Vector2(1402,1122),"Approved heroine source dimensions match composition")
	check(Rect2(Vector2.ZERO,preview.textures.heroine.get_size()).encloses(preview.HERO_SOURCE_REGION),"Heroine crop stays inside its own source image")
	check(preview.HERO_DISPLAY_RECT==Rect2(361,440,138,181),"Heroine uses the approved still composition placement")
	check(absf(preview.ground_top-339.9558011)<0.001,"Platform visible contact is aligned with baseline620")
	check(preview.DRAW_ORDER==["far","middle","ground","heroine"],"Layer order keeps the heroine unobscured")
	var offsets: Dictionary = preview.offsets_at(10)
	check(is_equal_approx(offsets.far,7.2) and is_equal_approx(offsets.middle,30.0) and is_equal_approx(offsets.ground,120.0),"Slow parallax preserves distinct depth rates")
	check(preview.get_child_count()==0,"Preview contains no audio, HUD, controller or rig nodes")
	var heroine: Image = preview.textures.heroine.get_image()
	check(heroine.get_pixel(0,0).a==0 and heroine.get_pixel(700,560).a>0,"Heroine image retains transparent exterior and visible paint")
	check(ProjectSettings.get_setting("application/run/main_scene")=="res://game/preview.tscn","Project starts only the isolated visual preview")
	print("PORTABLE_PREVIEW_RESULT: ",checks," checks, ",failures," failures")
	preview.queue_free()
	preview=null
	packed=null
	heroine=null
	await process_frame
	await process_frame
	quit(1 if failures else 0)
