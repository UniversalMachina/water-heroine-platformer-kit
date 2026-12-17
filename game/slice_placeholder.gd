extends Node2D
## Provisional G00 geometry study; player feet anchor is independent of sprite alpha.
const FLOOR_Y := 620.0
const WORLD_WIDTH := 3840.0
const VIEW := Vector2(1280,720)
const WALK_SPEED := 240.0
const JUMP_SPEED := -520.0
const LEAP_SPEED := -900.0
const GRAVITY := 1400.0
const BODY_HALF_WIDTH := 12.0
const BODY_HEIGHT := 36.0
const LAYOUT := [
	{"x":0.0,"x2":576.0,"y":620.0},
	{"x":576.0,"x2":832.0,"y":556.0},
	{"x":832.0,"x2":1408.0,"y":620.0},
	{"x":1600.0,"x2":2560.0,"y":620.0},
	{"x":2560.0,"x2":3840.0,"y":428.0}
]
var player := Vector2(180,620) # center-x, foot-y
var velocity := Vector2.ZERO
var camera_x := 0.0
var checkpoint_x := 1024.0
var last_checkpoint_x := 180.0
var on_floor := true
var dash_time := 0.0
var leap_ready := false
var destination_reached := false

func _physics_process(delta: float) -> void:
	var direction := Input.get_axis("ui_left","ui_right")
	var old := player
	var dashing := dash_time > 0.0
	if Input.is_action_just_pressed("dash") and on_floor:
		dash_time = 0.50
		dashing = true
	if Input.is_action_just_pressed("leap") and leap_ready and on_floor:
		velocity.y = LEAP_SPEED
		on_floor = false
		leap_ready = false
	elif Input.is_action_just_pressed("ui_accept") and on_floor:
		velocity.y = JUMP_SPEED
		on_floor = false
	if dashing:
		velocity.x = 600.0
		velocity.y = 0.0
		dash_time = maxf(0.0,dash_time-delta)
	else:
		velocity.x = direction*WALK_SPEED
		velocity.y += GRAVITY*delta
	player.x = clampf(player.x+velocity.x*delta,0.0,WORLD_WIDTH)
	if dashing:
		player.y = old.y
	else:
		player.y += velocity.y*delta
		_resolve_horizontal_platform_edges(old)
		_resolve_vertical_platforms(old)
	on_floor = dashing or _standing_on_platform(player)
	if on_floor and velocity.y > 0.0: velocity.y = 0.0
	if player.x >= checkpoint_x: last_checkpoint_x = checkpoint_x
	if player.y > 820.0:
		player = Vector2(last_checkpoint_x,FLOOR_Y)
		velocity = Vector2.ZERO
		on_floor = true
	camera_x = clampf(player.x-430.0,0.0,2560.0)
	destination_reached = player.x >= 3584.0
	queue_redraw()

func _standing_on_platform(p: Vector2) -> bool:
	for platform in LAYOUT:
		if p.x+BODY_HALF_WIDTH>platform.x and p.x-BODY_HALF_WIDTH<platform.x2 and absf(p.y-platform.y)<0.5:
			return true
	return false

func _resolve_horizontal_platform_edges(old: Vector2) -> void:
	for platform in LAYOUT:
		if platform.y >= old.y: continue
		var overlaps := player.x+BODY_HALF_WIDTH>platform.x and player.x-BODY_HALF_WIDTH<platform.x2
		if overlaps and player.y-BODY_HEIGHT<platform.y and old.x+BODY_HALF_WIDTH<=platform.x and player.x+BODY_HALF_WIDTH>platform.x:
			player.x=platform.x-BODY_HALF_WIDTH
			velocity.x=0.0

func _resolve_vertical_platforms(old: Vector2) -> void:
	if velocity.y >= 0.0:
		for platform in LAYOUT:
			var overlaps := player.x+BODY_HALF_WIDTH>platform.x and player.x-BODY_HALF_WIDTH<platform.x2
			if overlaps and old.y<=platform.y and player.y>=platform.y:
				player.y=platform.y
				velocity.y=0.0
				return
	else:
		for platform in LAYOUT:
			var underside := platform.y+500.0
			var overlaps := player.x+BODY_HALF_WIDTH>platform.x and player.x-BODY_HALF_WIDTH<platform.x2
			if overlaps and old.y-BODY_HEIGHT>=underside and player.y-BODY_HEIGHT<=underside:
				player.y=underside+BODY_HEIGHT
				velocity.y=0.0
				return

func _draw() -> void:
	draw_rect(Rect2(Vector2.ZERO,VIEW),Color("30212f"))
	var ground := load("res://assets/environment/ground.png") as Texture2D
	var scale_y := 384.0/724.0
	var ground_top := FLOOR_Y-528.0*scale_y
	for index in range(-1,5):
		var world_x := index*1152.0
		if world_x+1152.0<camera_x or world_x>camera_x+1280.0: continue
		# Suppress source pixels outside explicit floor spans: the art never defines collision.
		for span in [[0.0,1408.0],[1600.0,2560.0]]:
			var left=maxf(world_x,span[0]);var right=minf(world_x+1152.0,span[1])
			if right<=left:continue
			var source_left=(left-world_x)/1152.0*ground.get_width()
			var source_right=(right-world_x)/1152.0*ground.get_width()
			draw_texture_rect_region(ground,Rect2(left-camera_x,ground_top,right-left,384),Rect2(source_left,0,source_right-source_left,ground.get_height()))
	for platform in LAYOUT:
		var top=platform.y
		if top==FLOOR_Y:continue
		draw_rect(Rect2(platform.x-camera_x,top,platform.x2-platform.x,500),Color(0.05,0.04,0.09,0.65))
		draw_rect(Rect2(platform.x-camera_x,top,platform.x2-platform.x,3),Color("f3a64c"))
	draw_rect(Rect2(checkpoint_x-camera_x,520,8,100),Color("19d9c9"))
	var still := load("res://assets/generated/H01/diagnostic-v5-r7/frames/frame_000.png") as Texture2D
	draw_texture_rect(still,Rect2(player.x-camera_x-128,player.y-220,256,256),false)
	draw_rect(Rect2(3584.0-camera_x,428,12,192),Color("ffd389"),false,3)
	draw_string(ThemeDB.fallback_font,Vector2(24,30),"G00 PLACEHOLDER | arrows move | Space jump | D dash | W leap after dash gap",HORIZONTAL_ALIGNMENT_LEFT,-1,18,Color("ffe3bb"))
	draw_string(ThemeDB.fallback_font,Vector2(24,56),"x %.0f y %.0f checkpoint %.0f camera %.0f" % [player.x,player.y,last_checkpoint_x,camera_x],HORIZONTAL_ALIGNMENT_LEFT,-1,16,Color.WHITE)
	if destination_reached: draw_string(ThemeDB.fallback_font,Vector2(500,110),"SPRING MARKER REACHED",HORIZONTAL_ALIGNMENT_LEFT,-1,24,Color("29ead5"))
