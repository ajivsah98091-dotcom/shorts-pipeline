"""realistic people with MPFB (CC0 assets). from people import *"""
import bpy,glob,os,random,math,importlib
R="/tmp/real/packs/all"
bpy.ops.wm.read_factory_settings(use_empty=True)
import addon_utils; addon_utils.enable("cycles"); bpy.ops.preferences.addon_enable(module="bl_ext.user_default.mpfb")
SV="bl_ext.user_default.mpfb.services."
HumanService=importlib.import_module(SV+"humanservice").HumanService; TargetService=importlib.import_module(SV+"targetservice").TargetService
def find(sub,pat):
    g=sorted(glob.glob(f"{R}/**/{pat}",recursive=True)); g=[x for x in g if f"/{sub}/" in x]; return g[0] if g else None
def human(name,gender=1,age=.6,weight=.5,muscle=.5,height=.5,skin=None,clothes=(),hair=None,expr=None,rig="game_engine",x=0,y=0):
    d=TargetService.get_default_macro_info_dict(); d.update(gender=gender,age=age,weight=weight,muscle=muscle,height=height,proportions=.6); d["race"]={"caucasian":1.0,"african":0.0,"asian":0.0}
    b=HumanService.create_human(macro_detail_dict=d,scale=1.0/10); b.name=name
    if expr: expr(b)
    r=HumanService.add_builtin_rig(b,rig); 
    if skin: HumanService.set_character_skin(skin,b,skin_type="ENHANCED_SSS")
    for sub,pat,t in(("eyes","high-poly.mhclo","Eyes"),("eyebrows","eyebrow00*.mhclo","Eyebrows"),("eyelashes","eyelashes01.mhclo","Eyelashes"),("teeth","teeth_base.mhclo","Teeth")):
        f=find(sub,pat)
        if f: HumanService.add_mhclo_asset(f,b,asset_type=t,subdiv_levels=0,material_type="MAKESKIN")
    if hair: HumanService.add_mhclo_asset(hair,b,asset_type="Hair",subdiv_levels=0,material_type="MAKESKIN")
    for c in clothes: HumanService.add_mhclo_asset(c,b,asset_type="Clothes",subdiv_levels=0,material_type="MAKESKIN")
    r.location=(x,y,0); return b,r
