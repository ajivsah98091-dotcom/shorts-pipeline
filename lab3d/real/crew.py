# people of the story (exec after base.py): six workers and their twins
SK=["jartur69_middleage_slavic_male_with_genitals_and_beard","young_caucasian_male","middleage_caucasian_male","toigo_light_skin_male_ginger","old_caucasian_male","young_caucasian_male2"]
def crew(n=6,O=None):
    T_=[(.42,.36,.30),(.34,.40,.44),(.46,.42,.32),(.40,.30,.28),(.36,.38,.32),(.48,.44,.40)]; H=["short03","short04","short02","short04","short02","short03"]; O=O or ["worker","shirt","jacket","shirt0","old","worker0"]
    X_=[dict(mouth_open=.18,eyebrows_left_up=.4,eyebrows_right_up=.4),dict(mouth_corner_puller=.3,mouth_open=.12),dict(mouth_open=.3,eye_left_opened_up=.3,eye_right_opened_up=.3),dict(eyebrows_left_down=.5,eyebrows_right_down=.5,mouth_open=.1),dict(mouth_open=.2,eyebrows_left_inner_up=.6,eyebrows_right_inner_up=.6),dict(mouth_corner_puller=.5)]
    return [person("CREW%d"%i,O[i],T_[i],SK[i],H[i],X_[i],age=(.62,.48,.66,.5,.8,.46)[i],weight=(.45,.4,.62,.5,.5,.42)[i],muscle=.55,height=(.5,.58,.48,.55,.46,.52)[i]) for i in range(n)]
def stack(n,name="stack",parent=None,r=random.Random(3)):
    """a pile of n bundles, held in the arms"""
    e=bpy.data.objects.new(name,None); C.objects.link(e)
    for i in range(n):
        o=bpy.data.objects.new("b",bme); C.objects.link(o); o.parent=e; k=i//2; o.location=((-.09 if i%2 else .09)+r.gauss(0,.006),r.gauss(0,.008),.018+.036*k); o.rotation_euler=(0,0,r.gauss(0,.06))
    return e
