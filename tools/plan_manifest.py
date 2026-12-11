"""Create the finite production inventory; preserves existing item statuses."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
path=ROOT/'docs/ASSET_MANIFEST.json'
previous=json.loads(path.read_text()) if path.exists() else {}
old={x['id']:x for x in previous.get('assets',[])}
items=[]
def add(id,purpose,region,state,dep,size=(512,512),pivot=(256,440),count=1,loop=False,kind='body',events=None,reference=None):
    rec=dict(id=id,purpose=purpose,region=region,dependencies=dep,source_reference=reference or ['approved heroine/scene','licensed action guide required before generation'] if kind=='body' else reference or ['approved scene/palette'],layer_or_state=state,size=list(size),pivot=list(pivot),anchors={'root':list(pivot)},drawing_fps=12 if count>1 else None,proposed_drawings=count,exposure_ms=1000/12 if count>1 else None,events=events or [],loop=loop,repeat_rule='authored cycle' if loop else 'none',game_scale=0.5 if kind=='body' else 1,outputs={'root':f'assets/generated/{id}','source':f'assets/generated/{id}/source','frames':f'assets/generated/{id}/frames','metadata':f'assets/generated/{id}/metadata.json','review':f'assets/generated/{id}/REVIEW.md'},status=old.get(id,{}).get('status','planned'),kind=kind)
    items.append(rec)
add('P00','Finite plan and manifest','all','planning',[],kind='document',size=(0,0),pivot=(0,0))
add('R01','Licensed complete run guide','all','run guide',['P00'],count=10,loop=True,reference=['references/motion/R01/source/muybridge-plate-60.jpg','references/motion/R01/PROVENANCE.md'])
add('H01','Heroine reference-driven run','all','run',['R01'],count=10,loop=True)
items[-1]['status']='needs-fix'
add('T00','Actual sunset layered scroll test','sunset','assembly',['H01'],kind='test',size=(1280,720),pivot=(0,0))
add('G00','Placeholder playable slice with collision camera FX anchors','sunset','integration',['T00'],kind='test',size=(1280,720),pivot=(0,0))
for id,state,n,loop in [('H02','idle',4,True),('H03','jump',9,False),('H04','sword',7,False),('H05','dash',6,False),('H06','water-leap',6,False),('H07-hit','hit',3,False),('H07-death','death',6,False),('H07-respawn','respawn',4,False)]:
    add(id,'Heroine '+state,'all',state,['H01','G00'],count=n,loop=loop,events=([{'drawing':2,'event':'sword_active'},{'drawing':4,'event':'sword_inactive'}] if id=='H04' else []))
for id,state,dep in [('F01-arc','sword arc','H04'),('F01-impact','sword impact','H04'),('F02-wake','dash wake','H05'),('F02-burst','dash burst','H05'),('F03-column','leap column','H06'),('F03-splash','leap splash','H06')]:
    add(id,'Separate water '+state,'all',state,[dep],count=6,kind='fx',pivot=(256,256),reference=['approved palette turquoise/ivory','body event anchor'])
    items[-1]['anchors']={'attach':[256,256]}
for id,name,region,states in [('E01','Thornling','sunset',[('idle',4),('move',6),('attack',6),('hit',2),('release',5)]),('E02','Reed skimmer','emerald',[('idle',4),('move',6),('attack',6),('hit',2),('release',5)]),('B01','Rootbound Keeper','sunset',[('idle',4),('tell',4),('slam',4),('recover',4),('hit',2),('release',6)]),('B02','Wellspring Warden','violet',[('idle',4),('tell',4),('sweep',6),('recover',4),('hit',2),('release',8)])]:
    for state,n in states:
        add(id+'-'+state,name+' '+state,region,state,['G00','E01-move'] if id!='E01' else ['G00'],count=n,loop=state in ['idle','move'],size=(768,768) if id.startswith('B') else (512,512),pivot=(384,660) if id.startswith('B') else (256,440))
for prefix,region in [('W01','sunset'),('W03','emerald'),('W04','violet')]:
    add(prefix+'-study','Palette/composition study',region,'study',['G00'] if prefix!='W01' else ['P00'],kind='environment',size=(1280,720),pivot=(0,0))
    for layer,factor in [('far',.06),('middle',.25),('near',.5),('foreground',1.1)]:
        add(prefix+'-'+layer,'Independent '+layer+' scenery',region,layer,[prefix+'-study'],kind='environment',size=(2560,1440) if layer=='far' else (2560,720),pivot=(0,0),reference=['approved sunset layers' if region=='sunset' else prefix+'-study'])
        items[-1].update(parallax_factor=factor,scroll_axis='x',repeat_rule='none; bounded coverage' if layer=='far' else 'repeat only after seam review',valid_camera_bounds=[0,2560,0,0])
    for state,size in [('floor',(1024,512)),('left-end',(512,512)),('right-end',(512,512)),('wall',(512,512)),('ledge',(512,256)),('transition',(512,512))]:
        add(prefix+'-'+state,'Walkable terrain '+state,region,state,[prefix+'-study'],kind='terrain',size=size,pivot=(0,128))
        items[-1]['anchors']={'contact_y':128};items[-1]['repeat_rule']='floor/wall: reviewed butt join; ends: none'
for state in ['checkpoint-dry','checkpoint-lit','spring-sealed','spring-restored','water-marker','fern','broadleaf','rock','channel-dry','channel-flowing']:
    add('W02-'+state,'Interaction/prop '+state,'all',state,['G00'],kind='prop',pivot=(256,440),events=[{'event':'checkpoint_activate' if state=='checkpoint-lit' else 'interact','state':state}] if state.startswith(('checkpoint','spring','channel')) else [])
add('W03-waterfall','Independent looping waterfall','emerald','waterfall',['G00','W03-middle'],kind='fx',size=(512,1024),pivot=(256,0),count=6,loop=True)
add('S01-return','Restoration/return water tableau','violet','ending',['B02-release','W02-spring-restored'],kind='fx',size=(1280,720),pivot=(640,620),count=6)
manifest={'schema_version':1,'date':'2026-12-10','scope':'three short rooms; two regular enemy types; two boss encounters; no inventory/skill tree/moving platforms','timing_policy':'12 authored drawings/sec; counts provisional until reference review; 60Hz physics','left_facing_policy':'runtime horizontal mirror provisionally mirrors shoulder/sash; must document and review before acceptance','assets':items}
path.write_text(json.dumps(manifest,indent=2)+'\n')
print(f'{len(items)} finite asset/state records saved')
