"""Snack Patrol, Episode 1: "The Cake Caper".

Screenplay as data. Each scene sets a background, lighting and cast.
Beats are either spoken lines (L) or timed action beats (A).
Character state keys: x, y (feet position on a 1920x1080 stage), s (scale),
f (facing 1 = right, -1 = left), pose, emo, rot (degrees), vis (visible).
"""

SCENES = []


def S(id, bg, light="dark", cast=None, cam=None, music="none"):
    SCENES.append(dict(id=id, bg=bg, light=light, cast=cast or {}, cam=cam or {}, music=music, beats=[]))


def L(char, text, emo=None, sfx=None, fx=None, cam=None, pre=0.15, post=0.25, **chars):
    b = dict(type="line", char=char, text=text, sfx=sfx, fx=fx, cam=cam, pre=pre, post=post, chars=chars)
    if emo:
        b["chars"].setdefault(char, {})["emo"] = emo
    SCENES[-1]["beats"].append(b)


def A(dur, sfx=None, fx=None, cam=None, t=0.4, **chars):
    SCENES[-1]["beats"].append(dict(type="act", dur=dur, sfx=sfx, fx=fx, cam=cam, t=t, chars=chars))


def C(**kw):
    return kw


GROUND = 860

# ---------------------------------------------------------------- TITLE CARD
S("title", "title", light="bright", music="theme_soft",
  cast={"marco": C(x=700, y=1010, s=0.95), "brocco": C(x=960, y=1010, s=0.95), "poppy": C(x=1220, y=1010, s=0.95)})
A(1.0, fx="title_in")
A(3.5, marco=C(pose="cheer"), poppy=C(pose="bounce"), brocco=C(emo="happy"), sfx="pop")

# ---------------------------------------------------------------- COLD OPEN
S("cold_open", "hq_training", light="dark", music="sneaky",
  cast={"marco": C(x=520, y=GROUND, f=1), "brocco": C(x=820, y=GROUND, f=-1),
        "poppy": C(x=1100, y=GROUND, f=-1), "eggs": C(x=1650, y=620, s=0.9, pose="sleep")},
  cam=dict(zoom=1.0, x=960, y=540))
A(2.5, fx="pea_spotlight", cam=dict(zoom=1.15, x=700, y=560))
L("marco", "Snack Patrol stealth training!", emo="proud", marco=C(pose="hero"))
L("marco", "Rule one: be silent.", marco=C(pose="tiptoe", x=600))
L("marco", "Rule two: be invisible.", marco=C(pose="hide", x=650))
L("marco", "Rule three...", marco=C(pose="idle", emo="proud"))
L("poppy", "Be pop-tastic?", emo="excited", poppy=C(pose="vibrate"), cam=dict(zoom=1.4, x=1100, y=640))
L("marco", "Rule three. Do NOT. Pop.", emo="stern", cam=dict(zoom=1.3, x=600, y=640))
A(1.2, poppy=C(pose="squeeze", emo="strain"), cam=dict(zoom=1.6, x=1100, y=680), sfx="tension")
A(1.2, poppy=C(pose="vibrate", emo="strain"), fx="shake_small")
A(0.8, poppy=C(pose="vibrate", emo="strain"), fx="shake", cam=dict(zoom=1.9, x=1100, y=700))
A(0.3, poppy=C(pose="pop", y=500, x=1250), sfx="pop_big", fx="flash", cam=dict(zoom=1.0, x=960, y=540), t=0.15)
A(0.35, poppy=C(pose="pop", y=300, x=1700, rot=180), sfx="boing", t=0.25)
A(0.35, poppy=C(pose="pop", y=400, x=820, rot=360), brocco=C(emo="dizzy", pose="bonk"), sfx="bonk", t=0.3)
A(0.4, poppy=C(pose="pop", y=600, x=1600, rot=540), sfx="boing", t=0.3)
A(0.6, poppy=C(pose="dizzy", y=640, x=1640, rot=0), eggs=C(pose="awake"), sfx="crash", fx="shake")
L("eggs", "Who's there? Is it morning? I'm scared! I'm Kevin!", emo="scared", eggs=C(pose="panic"),
  cam=dict(zoom=1.5, x=1600, y=560))
L("brocco", "This is a terrible idea. This was always a terrible idea.", emo="scared",
  brocco=C(pose="scared", hair="up"), cam=dict(zoom=1.4, x=820, y=640))
A(1.0, sfx="door_seal", fx="door_glow_start", cam=dict(zoom=1.0, x=960, y=540))
L("marco", "DOOR!", emo="shock", pre=0.05, post=0.05, fx="golden",
  marco=C(pose="shock"), poppy=C(pose="shock"), brocco=C(pose="shock"))
A(0.3, fx="golden", t=0.12,
  marco=C(pose="freeze_upside", rot=180, y=700), poppy=C(pose="freeze", x=1500, y=200, rot=170),
  brocco=C(pose="freeze_hug"), eggs=C(pose="freeze"))
A(1.5, fx="golden", sfx="fridge_hum", hand=C(vis=True, x=2300, y=520, target="enter"))
A(1.5, fx="golden", hand=C(x=700, y=520, pose="grab"), cam=dict(zoom=1.1, x=760, y=560))
A(0.6, fx="golden", hand=C(pose="hold_bottle"), sfx="grab")
A(1.4, fx="golden", hand=C(x=2400, y=420, pose="hold_bottle"))
A(0.6, sfx="door_close", fx="door_glow_end", hand=C(vis=False))
A(1.2, cam=dict(zoom=1.5, x=560, y=650))
L("marco", "Nailed it.", emo="proud", pre=0.6, post=1.0)

# ---------------------------------------------------------------- THEME SONG
S("theme", "theme", light="bright", music="theme",
  cast={"marco": C(x=-300, y=1000, s=1.1), "brocco": C(x=-300, y=1000, s=1.1), "poppy": C(x=-300, y=1000, s=1.1)})
A(3.0, fx="theme_title")
A(4.0, marco=C(x=960, pose="roll"), fx="theme_marco", sfx="whoosh")
A(0.6, marco=C(pose="hero"))
A(3.6, marco=C(x=2400, pose="run"), brocco=C(x=960, pose="gadget"), fx="theme_brocco", sfx="whoosh")
A(0.6, brocco=C(pose="hero"))
A(3.6, brocco=C(x=2400, pose="run"), poppy=C(x=960, pose="bounce"), fx="theme_poppy", sfx="whoosh")
A(0.6, poppy=C(pose="hero"))
A(4.0, poppy=C(x=1300), brocco=C(x=960), marco=C(x=620), fx="theme_villain")
A(6.0, marco=C(pose="hero"), brocco=C(pose="hero"), poppy=C(pose="hero"), fx="theme_logo", sfx="cheer")
A(1.5, fx="theme_logo")

S("patrol", "door_shelves", light="dark", music="hq",
  cast={"marco": C(x=-200, y=GROUND, f=1), "brocco": C(x=-350, y=GROUND, f=1), "poppy": C(x=-480, y=GROUND, f=1),
        "grape": C(x=1450, y=GROUND, pose="stuck"), "jelly": C(x=1450, y=GROUND)},
  cam=dict(zoom=1.0, x=960, y=540))
A(3.0, marco=C(x=500, pose="march"), brocco=C(x=350, pose="march"), poppy=C(x=220, pose="march"), sfx="march", t=2.8,
  fx="establish")
L("marco", "Night patrol, report! Top shelf?", emo="proud", marco=C(pose="hero"))
L("brocco", "Quiet. Except Mayor Mustard snoring.", emo="focused", sfx="snore")
L("poppy", "Bottom shelf?", emo="excited")
L("brocco", "Also quiet. Except the pickles. The pickles are always plotting.", emo="worried")
L("grape", "Help! Help! I'm stuck in the jelly!", emo="scared", cam=dict(zoom=1.4, x=1400, y=650), grape=C(pose="struggle"))
L("marco", "A grape in distress! Snack Patrol, ROLL OUT!", emo="proud", cam=dict(zoom=1.0, x=960, y=540))
A(1.0, marco=C(x=1300, pose="roll"), sfx="roll", t=0.9)
A(0.8, marco=C(x=1330, pose="stuck"), sfx="splat", fx="jelly_wobble")
L("marco", "The jelly got me too.", emo="embarrassed", marco=C(pose="stuck"))
L("poppy", "My turn! Pop bounce!", emo="excited", poppy=C(pose="pop", x=1200, y=500))
A(0.6, poppy=C(x=1400, y=GROUND - 40, pose="stuck"), sfx="splat", fx="jelly_wobble", t=0.5)
L("poppy", "Squishy!", emo="happy", poppy=C(pose="stuck"))
A(1.2, cam=dict(zoom=1.3, x=600, y=620), brocco=C(pose="sigh"))
L("brocco", "Okay. Gentle approach.", emo="focused", brocco=C(pose="gadget"))
A(1.5, brocco=C(x=1050, pose="fire_hook"), sfx="twang", fx="rope_to_grape", cam=dict(zoom=1.0, x=1100, y=560))
A(1.6, brocco=C(pose="reel"), fx="rope_to_grape", sfx="reel", grape=C(x=1150, pose="free"), jelly=C(pose="wobble"))
A(1.0, marco=C(pose="struggle"), poppy=C(pose="struggle"), sfx="squelch")
L("grape", "My hero! What's your name?", emo="happy", grape=C(pose="hug"), cam=dict(zoom=1.4, x=1100, y=640))
L("brocco", "Brocco. Snack Patrol's brains.", emo="proud")
L("marco", "And muscle! Somebody get the muscle out of the jelly, please.", emo="embarrassed",
  cam=dict(zoom=1.3, x=1380, y=650))
A(1.5, grape=C(x=2300, pose="run"), sfx="scurry")

# ---------------------------------------------------------------- ACT 1: THE GRAND CAKE
S("ceremony", "middle_shelf", light="dark", music="pomp",
  cast={"cake": C(x=1300, y=GROUND, s=1.0), "mayor": C(x=760, y=GROUND - 20, s=1.0, f=1),
        "crowd": C(x=960, y=1080, s=1.0), "crumb1": C(x=180, y=GROUND, s=0.8, vis=False),
        "crumb2": C(x=240, y=GROUND, s=0.75, vis=False), "crumb3": C(x=120, y=GROUND, s=0.7, vis=False)},
  cam=dict(zoom=1.0, x=960, y=540))
A(2.5, fx="establish", cam=dict(zoom=1.05, x=1100, y=520))
L("mayor", "Citizens! Tomorrow, the Grand Cake leaves for the Birthday Party!", emo="proud",
  mayor=C(pose="speech"), cam=dict(zoom=1.25, x=860, y=560))
L("mayor", "The greatest honor in the whole Kingdom!", mayor=C(pose="arms_up"))
L("mayor", "And I, your Mayor, personally... was nearby when it arrived.", emo="smug", mayor=C(pose="speech"))
A(2.0, sfx="clap_polite", crowd=C(pose="clap"), cam=dict(zoom=1.0, x=960, y=540))
A(1.2, crumb1=C(vis=True, x=260), crumb2=C(vis=True, x=330), crumb3=C(vis=True, x=200),
  cam=dict(zoom=1.7, x=280, y=760), sfx="sneak")
L("crumb1", "That's the cake. The Lordship wants the cake.", emo="sneaky")
L("crumb2", "He wants a rake?", emo="confused")
L("crumb3", "He wants to bake?", emo="confused")
L("crumb1", "Just... follow me.", emo="annoyed")
A(1.5, crumb1=C(x=-200), crumb2=C(x=-150), crumb3=C(x=-250), sfx="scurry")

S("lair", "back_shelf", light="spooky", music="villain",
  cast={"lord": C(x=980, y=GROUND, s=1.1, pose="hidden"), "crumb1": C(x=500, y=GROUND, s=0.8, f=1),
        "crumb2": C(x=600, y=GROUND, s=0.75, f=1), "crumb3": C(x=400, y=GROUND, s=0.7, f=1)},
  cam=dict(zoom=1.0, x=960, y=540))
A(2.5, fx="creepy_dust", cam=dict(zoom=1.1, x=960, y=560), sfx="spooky")
A(1.6, lord=C(pose="rise"), sfx="rise", fx="lightning", cam=dict(zoom=1.3, x=980, y=520))
L("lord", "For three weeks I have sat on this shelf.", emo="grumpy", lord=C(pose="dramatic"))
L("lord", "Forgotten! Ignored! Not even a sniff!", emo="angry", lord=C(pose="rage"), fx="shake_small")
L("lord", "But tomorrow, the humans will open this door, reach for that cake...", emo="sly",
  lord=C(pose="scheme"), cam=dict(zoom=1.6, x=980, y=480))
L("lord", "and find ME instead!", emo="evil", lord=C(pose="arms_up"), fx="lightning")
L("lord", "Behold, my delicious revenge! Mwa ha ha ha!", emo="evil", lord=C(pose="laugh"),
  cam=dict(zoom=1.2, x=960, y=520))
L("crumb1", "Yes, my Lordship!", emo="happy", crumb1=C(pose="salute"), crumb2=C(pose="salute"),
  crumb3=C(pose="salute_wrong"))
A(0.8, crumb3=C(pose="fall", rot=90), sfx="bonk")
L("crumb3", "I'm okay!", emo="dizzy", pre=0.3, post=0.8)

S("rehearsal", "back_shelf", light="spooky", music="villain",
  cast={"lord": C(x=800, y=GROUND, s=1.1, f=1), "spoon": C(x=1250, y=GROUND),
        "crumb1": C(x=1500, y=GROUND, s=0.8, f=-1), "crumb2": C(x=1600, y=GROUND, s=0.75, f=-1),
        "crumb3": C(x=1700, y=GROUND, s=0.7, f=-1)},
  cam=dict(zoom=1.0, x=960, y=540))
A(1.5, fx="establish", sfx="spooky")
L("lord", "Now. To fool the humans, I must BECOME the cake. Observe.", emo="sly", lord=C(pose="dramatic"))
A(1.0, lord=C(pose="pose_cake"), sfx="ding")
L("lord", "Cake pose number one. Sweet. Innocent. Delicious.", emo="smug", cam=dict(zoom=1.4, x=850, y=560))
L("crumb1", "Too grumpy, my Lordship!", emo="happy", crumb1=C(pose="sign_score"), cam=dict(zoom=1.0, x=1200, y=560))
A(1.0, lord=C(pose="smile_forced", emo="forced"), sfx="squeak")
L("lord", "Cake pose number two. Birthday-ish!", emo="forced", cam=dict(zoom=1.6, x=820, y=520))
L("crumb2", "You look like a sad sandwich, my Lordship!", emo="happy", cam=dict(zoom=1.0, x=1200, y=560))
L("lord", "I am NOT a sandwich!", emo="angry", lord=C(pose="rage"), fx="shake_small")
A(1.0, lord=C(pose="spin"), sfx="whoosh")
L("lord", "Cake pose number three. Ta-da!", emo="happy", lord=C(pose="ta_da"))
L("crumb3", "Ooh! Like a beautiful cake... snake!", emo="happy", crumb3=C(pose="clap"))
L("lord", "Close enough. Tomorrow, we strike!", emo="evil", lord=C(pose="laugh"), fx="lightning")

S("briefing", "hq", light="dark", music="hq",
  cast={"marco": C(x=560, y=GROUND, f=1), "brocco": C(x=980, y=GROUND, f=-1),
        "poppy": C(x=1250, y=GROUND, f=-1), "granny": C(x=2200, y=GROUND, f=-1)},
  cam=dict(zoom=1.0, x=960, y=540))
A(2.0, fx="establish", sfx="hq_beeps", poppy=C(pose="bounce"))
A(2.5, granny=C(x=1600, pose="hobble"), sfx="cane_taps")
L("granny", "Children. I have seen crumbs sneaking toward the Grand Cake.", emo="worried", granny=C(pose="idle"),
  cam=dict(zoom=1.3, x=1500, y=600))
L("granny", "Reminds me of the Great Pickle Panic of last Tuesday, which began, as these things do, with a pickle. "
             "Now, this pickle had a cousin...", emo="happy", granny=C(pose="story"))
A(1.0, poppy=C(pose="sleep", emo="bored"), marco=C(emo="bored"), cam=dict(zoom=1.0, x=960, y=540))
L("marco", "Thank you, Granny! Snack Patrol, ROLL OUT!", emo="proud", marco=C(pose="hero"), sfx="hero_sting",
  poppy=C(pose="idle", emo="excited"))
L("brocco", "Wait! We need a plan. I made a map.", emo="worried", brocco=C(pose="map"),
  cam=dict(zoom=1.4, x=980, y=600))
L("brocco", "If we approach the Back Shelf from the crisper side, then use the yogurt cups for cover...",
  brocco=C(pose="map_point"))
L("marco", "Plans are for people who can't roll. I'll handle it.", emo="smug", marco=C(pose="cocky"),
  cam=dict(zoom=1.2, x=760, y=580))
A(0.7, marco=C(x=-300, pose="roll"), sfx="whoosh", t=0.6)
L("poppy", "I'll handle it faster!", emo="excited", poppy=C(pose="bounce"))
A(0.7, poppy=C(x=-300, pose="pop", y=600), sfx="pop", t=0.6)
L("brocco", "Nobody is handling anything alone!", emo="angry", brocco=C(pose="yell"), cam=dict(zoom=1.3, x=980, y=600))
A(1.5, cam=dict(zoom=1.6, x=980, y=640), sfx="cricket")
L("brocco", "Hello?", emo="sad", pre=0.2)
A(1.0)
L("brocco", "This is a terrible idea.", emo="sad", brocco=C(pose="sigh"), post=0.8)

# ---------------------------------------------------------------- ACT 2: EVERYBODY ALONE
S("marco_alone", "shelf_edge", light="dark", music="action",
  cast={"marco": C(x=-200, y=GROUND, f=1)}, cam=dict(zoom=1.0, x=960, y=540))
A(0.8, fx="establish")
L("marco", "Meatball... ROLL!", emo="proud", marco=C(pose="tuck", x=200))
A(1.6, marco=C(pose="roll", x=1500), sfx="roll", fx="speedlines", t=1.4, cam=dict(zoom=1.1, x=1200, y=560))
A(0.6, marco=C(pose="roll", x=1900, y=GROUND), cam=dict(zoom=1.0, x=1300, y=560), t=0.5)
A(0.4, fx="sign_back_shelf")
A(1.0, marco=C(pose="cartoon_hang", x=1880, y=GROUND), sfx="record_scratch", t=0.2)
L("marco", "Uh oh.", emo="worried", pre=0.2, post=0.4)
A(1.4, marco=C(pose="fall", y=1500, rot=200), sfx="fall_whistle", t=1.2)

S("jam", "jam_shelf", light="dark", music="action",
  cast={"marco": C(x=960, y=-200, f=1, pose="fall")}, cam=dict(zoom=1.0, x=960, y=540))
A(0.6, marco=C(y=GROUND, pose="stuck"), sfx="splat", fx="jam_splash", t=0.4)
A(1.2, cam=dict(zoom=1.6, x=960, y=760), marco=C(pose="stuck", emo="dizzy"))
L("marco", "I meant to do that.", emo="embarrassed", marco=C(pose="stuck"))
A(1.8, marco=C(pose="struggle"), sfx="squelch")
A(1.0, marco=C(pose="stuck", emo="sad"), sfx="squelch")

S("jam_escape", "jam_shelf", light="dark", music="action",
  cast={"marco": C(x=960, y=GROUND, f=1, pose="stuck")}, cam=dict(zoom=1.3, x=960, y=700))
L("marco", "No problem. Meatball... wiggle!", emo="focused", marco=C(pose="struggle"))
A(1.5, marco=C(pose="spin_stuck"), sfx="squelch", fx="jam_splash")
L("marco", "Meatball... super wiggle!", emo="strain", marco=C(pose="spin_stuck"))
A(1.5, marco=C(pose="spin_stuck"), sfx="squelch", fx="jam_splash", cam=dict(zoom=1.6, x=960, y=760))
A(0.8, marco=C(pose="pop_free", y=500, rot=180), sfx="cork_pop", t=0.4, cam=dict(zoom=1.0, x=960, y=540))
A(0.8, marco=C(pose="sticky", y=GROUND, rot=360, x=1200), sfx="splat_small", t=0.6)
L("marco", "Free! And... extra sticky. Gross. Still a hero!", emo="proud", marco=C(pose="sticky"))
A(1.6, marco=C(pose="sticky_walk", x=2300), sfx="squelch", t=1.5)

S("poppy_alone", "jar_alley", light="dark", music="action",
  cast={"poppy": C(x=-100, y=600, f=1, pose="pop")}, cam=dict(zoom=1.0, x=960, y=540))
L("poppy", "Pop bounce! Pop bounce! Pop... uh oh.", emo="excited", poppy=C(pose="pop", x=500, y=300))
A(0.35, poppy=C(x=900, y=700, rot=120), sfx="boing", t=0.3)
A(0.35, poppy=C(x=1300, y=250, rot=240), sfx="boing", t=0.3)
A(0.35, poppy=C(x=1650, y=650, rot=360), sfx="boing", t=0.3)
L("poppy", "Pop! Pop! Pop!", emo="panic", pre=0.0, poppy=C(x=1100, y=150, rot=480))
A(0.6, poppy=C(x=1400, y=-300, rot=600), sfx="whoosh_up", t=0.5)

S("freezer", "freezer", light="icy", music="icy",
  cast={"chill": C(x=1250, y=GROUND, f=-1), "poppy": C(x=700, y=-200, pose="pop")},
  cam=dict(zoom=1.0, x=960, y=540))
A(1.0, fx="snowfall", sfx="wind")
A(0.6, poppy=C(y=GROUND, pose="faceplant"), sfx="snow_thud", fx="snow_puff", t=0.4)
A(1.5, chill=C(pose="turn_slow", f=-1), cam=dict(zoom=1.3, x=1000, y=640))
L("chill", "Hey... little... buddy.", emo="chill")
L("poppy", "Hi Chill! Bye Chill!", emo="excited", poppy=C(pose="pop", y=500, x=850))
A(0.8, poppy=C(pose="frozen", y=GROUND, x=900), sfx="freeze_zap", fx="frost")
A(1.0, cam=dict(zoom=1.6, x=900, y=720))
L("poppy", "Brrrrr.", emo="cold", pre=0.1, post=0.3)
A(1.8, poppy=C(pose="frozen", x=-300), sfx="slide", t=1.6)
L("chill", "Later... dude.", emo="chill", pre=0.3, post=0.8, chill=C(pose="wave"))

S("brocco_alone", "crisper", light="dark", music="tinker",
  cast={"brocco": C(x=760, y=GROUND, f=1)}, cam=dict(zoom=1.0, x=960, y=540))
A(2.0, brocco=C(pose="build"), sfx="tinker", fx="establish")
A(1.5, brocco=C(pose="build"), sfx="tinker")
L("brocco", "Calculated launch angle. Wind speed zero, because we're in a fridge.", emo="focused",
  brocco=C(pose="glider"), cam=dict(zoom=1.3, x=800, y=620))
L("brocco", "Launching!", emo="happy", brocco=C(pose="glider"))
A(0.5, brocco=C(pose="pull"), sfx="stretch")
A(0.4, brocco=C(pose="fly_back", x=200, y=500, rot=-40), sfx="snap", t=0.3, cam=dict(zoom=1.0, x=960, y=540))
A(0.5, brocco=C(pose="fly_back", x=-200, y=600, rot=-90), t=0.4)

S("olives", "olive_jar", light="dark", music="tinker",
  cast={"brocco": C(x=-200, y=500, pose="fly_back", rot=-90)}, cam=dict(zoom=1.0, x=960, y=540))
A(0.5, brocco=C(x=960, y=700, pose="hidden"), sfx="plop", t=0.4)
A(1.2, cam=dict(zoom=1.5, x=960, y=650), sfx="bubbles")
A(1.0, brocco=C(pose="olive_hat", y=640), sfx="pop_small")
L("brocco", "I'm fine. Everything is fine.", emo="sad", brocco=C(pose="olive_hat"), post=0.8)

S("brocco_balloon", "olive_jar", light="dark", music="tinker",
  cast={"brocco": C(x=960, y=640, pose="olive_hat")}, cam=dict(zoom=1.2, x=960, y=600))
L("brocco", "Plan B. A cling film balloon!", emo="focused", brocco=C(pose="build"))
A(1.8, brocco=C(pose="balloon", y=500), sfx="inflate")
A(2.0, brocco=C(pose="balloon", y=250, x=1100), sfx="float", cam=dict(zoom=1.0, x=960, y=500))
L("brocco", "It's working! It's actually working!", emo="happy", brocco=C(pose="balloon", y=200))
A(0.8, brocco=C(pose="balloon", y=180), fx="toothpick_poke", sfx="tension")
A(0.5, brocco=C(pose="balloon_pop", y=180), sfx="pop_big", fx="flash")
A(1.4, brocco=C(pose="spin_fly", x=-300, y=400, rot=-720), sfx="deflate", t=1.3)

S("swap", "middle_shelf", light="dark", music="villain",
  cast={"cake": C(x=1300, y=GROUND), "lord": C(x=600, y=GROUND, f=1, pose="sneak"),
        "crumb1": C(x=1150, y=GROUND, s=0.8, f=1), "crumb2": C(x=1220, y=GROUND, s=0.75, f=1),
        "crumb3": C(x=1080, y=GROUND, s=0.7, f=1), "tray": C(x=1300, y=GROUND + 10, vis=False)},
  cam=dict(zoom=1.0, x=960, y=540))
A(1.5, fx="establish", sfx="sneak", crumb1=C(pose="push"), crumb2=C(pose="push"), crumb3=C(pose="push"))
A(2.2, cake=C(x=1700), tray=C(vis=True, x=1700), crumb1=C(x=1550, pose="push"), crumb2=C(x=1620, pose="push"),
  crumb3=C(x=1480, pose="push"), sfx="scrape", t=2.0)
A(1.5, lord=C(x=1300, pose="hop"), sfx="boing", cam=dict(zoom=1.3, x=1300, y=560))
A(1.0, lord=C(pose="whipped"), sfx="squirt", fx="whip_cream")
A(0.8, lord=C(pose="candle"), sfx="pop_small")
L("lord", "Ha! Who could tell the difference?", emo="smug", lord=C(pose="pose_cake"))
L("crumb1", "You look beautiful, my Lordship.", emo="happy")
L("crumb2", "You look like a cake, my Lordship.", emo="happy")
L("crumb3", "You look like a snake, my Lordship.", emo="confused")
L("lord", "...Thank you?", emo="confused", post=0.6)
A(1.0, sfx="human_cake_call", fx="muffled_voices", cam=dict(zoom=1.0, x=960, y=540))
A(2.0, sfx="kids_cheer_far", fx="footsteps_shake", lord=C(emo="evil"))

S("regroup", "middle_shelf_left", light="dark", music="tense",
  cast={"marco": C(x=-200, y=GROUND, f=1, pose="sticky"), "poppy": C(x=2100, y=GROUND, f=-1, pose="frozen"),
        "brocco": C(x=960, y=-300, pose="olive_hat")}, cam=dict(zoom=1.0, x=960, y=540))
A(1.2, marco=C(x=760, pose="sticky_walk"), poppy=C(x=1160, pose="thaw"), sfx="squelch", t=1.1)
A(0.8, brocco=C(y=GROUND, x=960, pose="olive_hat"), sfx="bonk", fx="shake_small", t=0.4,
  marco=C(pose="bonk", emo="dizzy"), poppy=C(pose="bonk", emo="dizzy"))
A(1.0, marco=C(pose="idle", emo="annoyed"), poppy=C(pose="idle", emo="annoyed"), brocco=C(pose="idle"))
L("marco", "I had it under control.", emo="smug", marco=C(pose="cocky"))
L("poppy", "I had it under MORE control.", emo="annoyed", poppy=C(pose="arms_cross"))
L("brocco", "We each had it under NO control!", emo="angry", brocco=C(pose="yell"), cam=dict(zoom=1.3, x=960, y=600))
L("brocco", "The humans are coming. One of us can't fix this.", emo="worried", brocco=C(pose="idle"))
L("brocco", "But maybe... all three of us can.", emo="hopeful", cam=dict(zoom=1.5, x=960, y=620), post=0.5)
A(1.5, cam=dict(zoom=1.2, x=960, y=600), marco=C(f=1, emo="thinking"), poppy=C(f=-1, emo="thinking"))
L("marco", "What's the plan, brains?", emo="happy", marco=C(pose="idle"), post=0.6)

# ---------------------------------------------------------------- ACT 3: THE COMBO MOVE
S("combo_plan", "middle_shelf_left", light="dark", music="heroic",
  cast={"marco": C(x=700, y=GROUND, f=1), "poppy": C(x=1220, y=GROUND, f=-1), "brocco": C(x=960, y=GROUND)},
  cam=dict(zoom=1.0, x=960, y=540))
L("brocco", "Poppy, you're the speed. Marco, you're the power. I'm the aim.", emo="focused",
  brocco=C(pose="frost_draw"), fx="frost_plan", cam=dict(zoom=1.2, x=960, y=560))
L("brocco", "Toothpick grappling hook!", emo="proud", brocco=C(pose="gadget"), sfx="hero_sting")
A(1.0, marco=C(pose="hero"), poppy=C(pose="hero"), brocco=C(pose="hero"), sfx="power_up")
L("marco", "Snack Patrol...", emo="proud", pre=0.1, post=0.05)
L("poppy", "Combo...", emo="excited", pre=0.0, post=0.05)
L("brocco", "Time!", emo="proud", pre=0.0, post=0.4)

S("obstacle", "door_shelves", light="dark", music="heroic",
  cast={"marco": C(x=200, y=GROUND, f=1), "poppy": C(x=80, y=GROUND, f=1), "brocco": C(x=320, y=GROUND, f=1),
        "peas": C(x=900, y=GROUND), "crumb1": C(x=1100, y=GROUND, s=0.8, f=-1),
        "crumb2": C(x=1180, y=GROUND, s=0.75, f=-1), "eggs": C(x=1600, y=620, s=0.8, pose="awake")},
  cam=dict(zoom=1.0, x=960, y=540))
L("crumb1", "Halt! Nobody gets past the Great Pea Wall!", emo="sneaky", crumb1=C(pose="block"), cam=dict(zoom=1.4, x=1050, y=650))
L("crumb2", "The Great Bee Wall!", emo="happy", crumb2=C(pose="block"))
L("marco", "Leave the wall to me. Meatball ROLL!", emo="proud", marco=C(pose="tuck"), cam=dict(zoom=1.0, x=960, y=540))
A(0.9, marco=C(pose="roll", x=1000), sfx="roll", t=0.8)
A(0.6, peas=C(pose="scatter"), sfx="peas_scatter", fx="shake_small",
  crumb1=C(pose="tumble", x=1400, y=500, rot=200), crumb2=C(pose="tumble", x=1500, y=450, rot=-200), t=0.5)
A(0.7, crumb1=C(x=2200, y=GROUND), crumb2=C(x=2300, y=GROUND), t=0.6)
L("poppy", "The egg tray! It's swinging!", emo="excited", cam=dict(zoom=1.3, x=1500, y=600), eggs=C(pose="swing"))
L("brocco", "Timing is everything. Poppy, bounce on three. One, two...", emo="focused", brocco=C(pose="fire_hook"))
A(0.5, poppy=C(pose="pop", x=1450, y=400), sfx="pop", t=0.4)
L("brocco", "...I said on three!", emo="annoyed")
A(0.8, poppy=C(pose="pop", x=1700, y=520), sfx="boing", t=0.6)
L("eggs", "Wheee! Do it again! I'm Kevin!", emo="happy", eggs=C(pose="party"))
A(1.4, brocco=C(x=1550, pose="swing_rope"), fx="rope_up", sfx="whoosh", t=1.2)
A(1.0, brocco=C(x=1850, y=GROUND, pose="hero"), marco=C(x=1700), poppy=C(x=1780, y=GROUND, pose="idle"),
  cam=dict(zoom=1.0, x=1300, y=540))
L("marco", "That... was actually awesome.", emo="happy")
L("brocco", "Teamwork. Now let's save that cake!", emo="proud", brocco=C(pose="hero"))
A(1.2, marco=C(x=2400, pose="run"), poppy=C(x=2450, pose="run"), brocco=C(x=2350, pose="run"), t=1.1)

S("combo", "middle_shelf", light="dark", music="heroic",
  cast={"cake": C(x=1750, y=GROUND), "tray": C(x=1750, y=GROUND + 10),
        "lord": C(x=1300, y=GROUND, pose="pose_cake", f=-1),
        "marco": C(x=200, y=GROUND, f=1), "poppy": C(x=100, y=GROUND, f=1), "brocco": C(x=340, y=GROUND, f=1),
        "crumb1": C(x=1450, y=GROUND, s=0.8, f=-1), "crumb2": C(x=1520, y=GROUND, s=0.75, f=-1),
        "crumb3": C(x=1600, y=GROUND, s=0.7, f=-1)},
  cam=dict(zoom=1.0, x=960, y=540))
A(0.8, brocco=C(pose="fire_hook"), sfx="twang", fx="rope_to_tray")
A(0.6, fx="rope_to_tray", sfx="thunk")
A(0.7, poppy=C(pose="squeeze", x=130), marco=C(pose="tuck"), fx="rope_to_tray", cam=dict(zoom=1.4, x=250, y=700))
L("marco", "Snack Attack...", emo="proud", fx="rope_to_tray", pre=0.0, post=0.0)
L("poppy", "COMBO!", emo="excited", fx="rope_to_tray", pre=0.0, post=0.1)
A(0.4, poppy=C(pose="pop"), sfx="pop_big", fx="flash", t=0.1)
A(2.6, marco=C(pose="roll", x=1180), fx="slowmo_speedlines", sfx="slowmo_whoosh", t=2.6,
  cam=dict(zoom=1.2, x=900, y=600))
L("lord", "Oh, crumbs.", emo="shock", lord=C(pose="shock"), fx="slowmo_speedlines",
  cam=dict(zoom=1.8, x=1300, y=520), pre=0.0, post=0.1)
A(0.5, marco=C(pose="roll", x=1500), lord=C(pose="tumble", x=1250, y=520, rot=-120), sfx="bowling", fx="flash",
  crumb1=C(pose="tumble", x=1700, y=500, rot=200), crumb2=C(pose="tumble", x=1800, y=400, rot=-200),
  crumb3=C(pose="tumble", x=1650, y=350, rot=300), t=0.3, cam=dict(zoom=1.0, x=960, y=540))
A(0.8, lord=C(pose="tumble", x=900, y=GROUND, rot=-360), sfx="soft_land", fx="marshmallow",
  crumb1=C(x=2200, y=GROUND), crumb2=C(x=2250, y=GROUND), crumb3=C(x=2150, y=GROUND), t=0.6)
A(1.6, brocco=C(pose="reel"), cake=C(x=1300), tray=C(x=1300), fx="rope_to_tray", sfx="reel", t=1.5,
  marco=C(pose="idle", x=1580), poppy=C(x=500, pose="idle"))
A(1.2, fx="candle_wobble", cam=dict(zoom=1.8, x=1300, y=440), sfx="tension")
A(0.8, fx="candle_still", sfx="ding")
A(0.8, sfx="door_seal", fx="door_glow_start", cam=dict(zoom=1.0, x=960, y=540))
L("brocco", "DOOR!", emo="shock", pre=0.0, post=0.0, fx="golden",
  marco=C(pose="shock"), poppy=C(pose="shock"), brocco=C(pose="shock"))
A(0.3, fx="golden", t=0.12, marco=C(pose="freeze_hero"), poppy=C(pose="freeze"), brocco=C(pose="freeze_hug"),
  lord=C(pose="freeze_awkward", rot=-20))
A(1.4, fx="golden", hand=C(vis=True, x=2400, y=420), sfx="fridge_hum")
A(1.6, fx="golden", hand=C(x=1300, y=500, pose="grab_cake"), cam=dict(zoom=1.05, x=1150, y=520))
A(0.6, fx="golden", hand=C(pose="hold_cake"), cake=C(vis=False), tray=C(vis=False))
A(1.6, fx="golden", hand=C(x=2500, y=300, pose="hold_cake"), sfx="kids_cheer_near")
A(0.8, fx="door_glow_end", sfx="door_close", hand=C(vis=False))

S("lonely", "middle_shelf", light="dark", music="sad",
  cast={"lord": C(x=900, y=GROUND, pose="slump", f=1), "marco": C(x=1580, y=GROUND, f=-1),
        "poppy": C(x=500, y=GROUND, f=1), "brocco": C(x=340, y=GROUND, f=1)},
  cam=dict(zoom=1.0, x=960, y=540))
A(1.8, cam=dict(zoom=1.4, x=900, y=620), lord=C(emo="sad"))
L("lord", "They didn't even look at me.", emo="sad", lord=C(pose="slump"))
L("lord", "Nobody ever remembers me.", emo="sad", cam=dict(zoom=1.6, x=900, y=600), post=0.8)
A(1.2, poppy=C(x=760, pose="hop", emo="curious"), sfx="boing_soft", cam=dict(zoom=1.3, x=830, y=620))
L("poppy", "When's YOUR birthday?", emo="curious", poppy=C(pose="idle"))
L("lord", "I... I don't know. I've been back here so long, I forgot.", emo="sad", post=0.6)
A(1.5, marco=C(x=1200, emo="thinking"), brocco=C(x=560, emo="thinking"), cam=dict(zoom=1.0, x=960, y=540))
A(1.2, marco=C(emo="happy"), brocco=C(emo="happy"), sfx="idea_ding")

S("party", "party", light="party", music="party",
  cast={"lord": C(x=960, y=GROUND, pose="idle", f=1, emo="surprised"), "marco": C(x=1300, y=GROUND, f=-1, pose="hat"),
        "poppy": C(x=640, y=GROUND, f=1, pose="hat"), "brocco": C(x=420, y=GROUND, f=1, pose="hat"),
        "eggs": C(x=1650, y=GROUND, s=0.8, pose="party"), "cupcake": C(x=960, y=GROUND - 20, vis=True)},
  cam=dict(zoom=1.0, x=960, y=540))
A(0.8, fx="confetti", sfx="party_horn")
L("marco", "Happy Forgot-Day, Leftover Lord!", emo="happy", sfx="cheer", fx="confetti",
  poppy=C(pose="bounce"), brocco=C(pose="cheer"), eggs=C(pose="party"))
A(1.5, fx="confetti", cam=dict(zoom=1.5, x=960, y=560), lord=C(emo="touched"))
A(1.2, lord=C(pose="sniffle"), sfx="sniffle")
L("marco", "Dance party!", emo="happy", marco=C(pose="dance"), sfx="party_horn")
A(3.5, marco=C(pose="dance"), poppy=C(pose="dance"), brocco=C(pose="dance"), eggs=C(pose="party"), fx="confetti",
  cam=dict(zoom=1.0, x=960, y=540))
L("lord", "Fine. One dance. Behold... the Casserole Shuffle!", emo="smug", lord=C(pose="dance"))
A(4.0, lord=C(pose="dance"), marco=C(pose="dance"), poppy=C(pose="dance"), brocco=C(pose="dance"), fx="confetti",
  sfx="cheer")
L("brocco", "Okay. That is a good dance.", emo="happy")

L("lord", "This changes NOTHING, Snack Patrol!", emo="angry", lord=C(pose="dramatic"))
A(1.0, lord=C(emo="sheepish", pose="idle"))
L("lord", "...Is there more frosting?", emo="sheepish", post=0.8)
L("poppy", "Pop-tastic!", emo="excited", poppy=C(pose="pop", y=600), sfx="pop", fx="confetti")
A(1.0, poppy=C(pose="idle", y=GROUND), fx="confetti")

# ---------------------------------------------------------------- TAG
S("tag", "party", light="party", music="party_soft",
  cast={"crumb1": C(x=700, y=GROUND, s=0.8, f=1, pose="sing"), "crumb2": C(x=820, y=GROUND, s=0.75, f=1, pose="sing"),
        "crumb3": C(x=600, y=GROUND, s=0.7, f=1, pose="sing"), "lord": C(x=1150, y=GROUND, f=-1),
        "marco": C(x=1450, y=GROUND, f=-1, pose="hat"), "poppy": C(x=1650, y=GROUND, f=-1, pose="hat"),
        "brocco": C(x=380, y=GROUND, f=1, pose="hat")},
  cam=dict(zoom=1.0, x=960, y=540))
L("crumb1", "Happy Wednesday to you! Happy Wednesday to you!", emo="happy", crumb1=C(pose="sing"),
  crumb2=C(pose="sing"), crumb3=C(pose="sing"), cam=dict(zoom=1.5, x=720, y=660))
L("brocco", "It's not Wednesday.", emo="annoyed", cam=dict(zoom=1.3, x=500, y=620))
L("crumb2", "Happy Thursday to you?", emo="confused", cam=dict(zoom=1.5, x=720, y=660))
A(0.8, sfx="door_seal", fx="door_glow_start", cam=dict(zoom=1.0, x=960, y=540))
L("marco", "DOOR!", emo="shock", pre=0.0, post=0.0, fx="golden")
A(0.3, fx="golden", t=0.12, marco=C(pose="freeze"), poppy=C(pose="freeze", rot=15), brocco=C(pose="freeze_hug"),
  lord=C(pose="freeze_awkward"), crumb1=C(pose="freeze"), crumb2=C(pose="freeze"), crumb3=C(pose="freeze"))
A(1.6, fx="golden", hand=C(vis=True, x=2400, y=520), sfx="fridge_hum")
A(1.2, fx="golden", hand=C(x=1150, y=560, pose="grab"), cam=dict(zoom=1.1, x=1100, y=560))
A(1.6, fx="golden", hand=C(x=1500, y=460, pose="grab"), lord=C(x=1500, y=760), sfx="whoosh_soft")
A(1.2, fx="golden_note", lord=C(pose="freeze_note"), sfx="sticky_note")
A(1.4, fx="golden", hand=C(x=2600, y=300, pose="grab"))
A(0.8, fx="door_glow_end", sfx="door_close", hand=C(vis=False))
A(1.2, lord=C(pose="idle", emo="surprised"), cam=dict(zoom=1.6, x=1500, y=640))
L("lord", "They remembered me.", emo="touched", pre=0.3, post=0.5)
A(1.5, lord=C(emo="happy"), sfx="aww")
A(1.0, marco=C(pose="fistbump", x=1250, emo="happy"), brocco=C(pose="fistbump", x=1050), poppy=C(pose="fistbump", x=1150),
  cam=dict(zoom=1.0, x=960, y=540))
A(0.5, poppy=C(pose="pop", y=600), sfx="pop_big", fx="flash")

# ---------------------------------------------------------------- END CARD
S("end", "end_card", light="bright", music="theme_soft",
  cast={"marco": C(x=660, y=1010, s=0.95, pose="wave"), "brocco": C(x=960, y=1010, s=0.95, pose="wave"),
        "poppy": C(x=1260, y=1010, s=0.95, pose="bounce")})
A(6.0, fx="end_text")
