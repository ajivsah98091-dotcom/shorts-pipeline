"""test 2026-12-30: a realistic man speaks the first two sentences of 10KF story 26, vertical, 4.3 s"""
import sys; sys.path.insert(0,"/home/user/real")
exec(open("/home/user/real/base.py").read()); exec(open("/home/user/real/crew.py").read()); exec(open("/home/user/real/room.py").read()); exec(open("/home/user/real/talk.py").read())
VARY=0; cuts([0]); back(0,3.2); pendant(-1.0,2.3,2.25,3.4,40); pendant(1.15,2.6,2.35,3.4,40)
b,r=person("TALK","shirt",(.20,.34,.46),"middleage_caucasian_male","short04",dict(),age=.55,weight=.5,muscle=.38,height=.55)
[bpy.data.objects.remove(o) for o in list(b.parent.children_recursive) if 'cap' in o.name.lower() or 'hat' in o.name.lower() or 'fedora' in o.name.lower()]; print('PARTS',[o.name for o in b.parent.children_recursive])
for m in b.data.materials:      # warm brown skin, not shiny
    if not m or not m.use_nodes: continue
    for n in [m.node_tree]+[x.node_tree for x in m.node_tree.nodes if x.type=='GROUP' and x.node_tree]:
        for z in [z for z in n.nodes if z.type=='BSDF_PRINCIPLED']:
            [n.links.remove(l) for k_ in('Subsurface Weight','Coat Weight') for l in list(z.inputs[k_].links)]; z.inputs['Subsurface Weight'].default_value=.06; z.inputs['Coat Weight'].default_value=0; z.inputs['Specular IOR Level'].default_value=.28
    for n in [m.node_tree]+[x.node_tree for x in m.node_tree.nodes if x.type=="GROUP" and x.node_tree]:
        for t in [t for t in n.nodes if t.type=="TEX_IMAGE" and t.image and t.outputs[0].is_linked]:
            q=(t.image.name+t.name+t.label).lower()
            if any(k in q for k in("normal","bump","rough","spec","sss")): continue
            x=n.nodes.new("ShaderNodeMix"); x.data_type="RGBA"; x.blend_type="MULTIPLY"; x.inputs[0].default_value=1; x.inputs[7].default_value=(.97,.80,.66,1); to=[l.to_socket for l in t.outputs[0].links]; n.links.new(t.outputs[0],x.inputs[6]); [n.links.new(x.outputs[2],z) for z in to]
W_=json.load(open("/home/user/real/../../../"+"dev/null")) if 0 else json.load(open(os.path.realpath("/home/user/real")+"/../../kit/v3d/10k_26_syrup_heist/words.json")); W_=W_["words"] if isinstance(W_,dict) else W_
T=talker(b); T.say([w for w in W_ if w["s"]<4.2],amp=1.15); T.blink(4.3,3); T.face(0,{"browInnerUp":.12},.1); T.face(2.75,{"browInnerUp":.55,"browOuterUpLeft":.45,"browOuterUpRight":.35},.3)
A=Actor(r,0); [A.curl(s,24) for s in "lr"]
for f in range(1,N+1):
    t=(f-1)/FPS; w=math.sin(t*1.6); q=tr(t,(2.7,0),(3.1,1)); A.pose(f,0,0,0,z=0,drop=.02,sway=.012*w,bend=(1,1.5+.5*w,1),neck=2,head=(-2+2.2*math.sin(t*5.2)*(1-q)-3*q+1.5*math.sin(t*4.1),5*math.sin(t*1.1)-6*q,3*q+1.2*math.sin(t*2.3)),armL=(48,2,-14,8),armR=(48,2+14*q,-14-56*q,8+10*q))
S.frame_set(1); bpy.context.view_layer.update(); h=r.matrix_world@r.pose.bones["head"].head; print("HEADZ",tuple(h))
fill((-1.3,-1.9,h.z+.7),h,55,1.0,(1,.90,.78)); fill((1.6,-.6,h.z+.5),h,22,.8,(.70,.84,1)); fill((.9,1.2,h.z+.9),h,40,.5,(1,.78,.50))
camera([(75,2.8,(.22,-1.55,h.z+.10),(0,0,h.z+.045),(.14,-1.30,h.z+.09),(0,0,h.z+.055))],shake=.003); save([r],exposure=.05)
