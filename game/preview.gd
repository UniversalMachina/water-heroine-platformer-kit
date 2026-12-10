extends Node2D
## A visual composition study: one still pose, slow scenery motion, no gameplay.
## Geometry matches the approved separately composited heroine/environment still.
const VIEW_SIZE := Vector2(1280,720)
const BASELINE := 620.0
const PARALLAX_SPEED := 12.0
const BACKGROUND_COLOR := Color("30212F")
const TEXTURES := {
	"far": "res://assets/environment/far.png",
	"middle": "res://assets/environment/middle.png",
	"ground": "res://assets/environment/ground.png",
	"heroine": "res://assets/heroine/heroine.png"
}
const DISPLAY_SIZES := {
	"far": Vector2(1280,720),
	"middle": Vector2(1536,768),
	"ground": Vector2(1152,384)
}
const DEPTH_RATES := {"far":0.06,"middle":0.25,"ground":1.0}
const DRAW_ORDER := ["far","middle","ground","heroine"]
const GROUND_SOURCE_CONTACT_Y := 528.0
const HERO_SOURCE_REGION := Rect2(283,11,840,1096)
const HERO_DISPLAY_RECT := Rect2(361,440,138,181)
@export var animate_parallax := true
var elapsed := 0.0
var textures: Dictionary = {}
var ground_top := BASELINE

func _ready() -> void:
	for name in TEXTURES:
		var resource = load(TEXTURES[name])
		if not resource is Texture2D:
			push_error("Missing preview texture: " + TEXTURES[name])
			continue
		textures[name] = resource
	if textures.has("ground"):
		ground_top -= GROUND_SOURCE_CONTACT_Y * DISPLAY_SIZES.ground.y / textures.ground.get_height()
	queue_redraw()

func offsets_at(seconds: float) -> Dictionary:
	var distance := seconds * PARALLAX_SPEED
	return {"far":distance*DEPTH_RATES.far,"middle":distance*DEPTH_RATES.middle,"ground":distance}

func _process(delta: float) -> void:
	if animate_parallax:
		elapsed += delta
		queue_redraw()

func _draw() -> void:
	draw_rect(Rect2(Vector2.ZERO,VIEW_SIZE),BACKGROUND_COLOR)
	if textures.size()!=4:
		return
	var offsets := offsets_at(elapsed)
	_draw_repeating_layer(textures.far,DISPLAY_SIZES.far,0,offsets.far)
	_draw_repeating_layer(textures.middle,DISPLAY_SIZES.middle,BASELINE-DISPLAY_SIZES.middle.y,offsets.middle)
	_draw_repeating_layer(textures.ground,DISPLAY_SIZES.ground,ground_top,offsets.ground)
	# One complete still image; no generated in-betweens or body-part transforms.
	draw_texture_rect_region(textures.heroine,HERO_DISPLAY_RECT,HERO_SOURCE_REGION)

func _draw_repeating_layer(texture: Texture2D,size: Vector2,y: float,offset: float) -> void:
	var first := floori(offset/size.x)-1
	for index in range(first,first+ceili(VIEW_SIZE.x/size.x)+3):
		var x := index*size.x-offset
		var mirrored := index%2!=0
		draw_set_transform(Vector2(x+size.x if mirrored else x,y),0,Vector2(-1 if mirrored else 1,1))
		draw_texture_rect(texture,Rect2(Vector2.ZERO,size),false)
	draw_set_transform(Vector2.ZERO)
