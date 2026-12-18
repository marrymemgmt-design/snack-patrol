"""Snack Patrol, Episode 1: "The Cake Caper" (v2, fast cut).

Screenplay as data. Each scene sets a background, lighting and cast.
Beats are spoken lines (L) or short action beats (A). Camera is automatic
(cuts to the speaker, reaction shots, wides) unless a beat sets cam=.
Character state keys: x, y (feet on a 1920x1080 stage), s (scale),
f (facing 1 = right, -1 = left), pose, emo, rot (degrees), vis (visible), hair.
"""

SCENES = []


def S(id, bg, light="dark", cast=None, cam=None, music="none", bumper=False):
    SCENES.append(dict(id=id, bg=bg, light=light, cast=cast or {}, cam=cam or {}, music=music, bumper=bumper, beats=[]))


def L(char, text, emo=None, sfx=None, fx=None, cam=None, pre=0.04, post=0.1, to=None, **chars):
    b = dict(type="line", char=char, text=text, sfx=sfx, fx=fx, cam=cam, pre=pre, post=post, to=to, chars=chars)
    if emo:
        b["chars"].setdefault(char, {})["emo"] = emo
    SCENES[-1]["beats"].append(b)


def A(dur, sfx=None, fx=None, cam=None, t=0.3, pow=None, **chars):
    SCENES[-1]["beats"].append(dict(type="act", dur=dur, sfx=sfx, fx=fx, cam=cam, t=t, pow=pow, chars=chars))


def C(**kw):
    return kw


W = dict(zoom=1.0, x=960, y=540)  # wide shot
G = 860

# ================================================================ TITLE
S("title", "title", light="bright", music="theme_soft",
  cast={"marco": C(x=700, y=1010, s=0.95, pose="hero"), "brocco": C(x=960, y=1010, s=0.95, pose="hero"),
        "poppy": C(x=1220, y=1010, s=0.95, pose="bounce")}, cam=W)
A(3.2, fx="title_in", cam=W, sfx="pop")

# ================================================================ COLD OPEN
S("cold_open", "hq_training", light="dark", music="sneaky",
  cast={"marco": C(x=520, y=G, f=1), "brocco": C(x=820, y=G, f=-1), "poppy": C(x=1100, y=G, f=-1),
        "eggs": C(x=1650, y=620, s=0.9, pose="sleep")}, cam=W)
A(1.0, cam=dict(zoom=1.25, x=800, y=600), marco=C(pose="tiptoe", x=560), sfx="sneak")
L("marco", "Snack Patrol stealth training! Are we ready?", emo="proud", marco=C(pose="hero"))
L("poppy", "Ready! Ready, ready, SO ready!", emo="excited", poppy=C(pose="bounce"))
L("brocco", "Shh! Stealth means quiet, Poppy.", emo="worried")
L("poppy", "Oh. Ready.", emo="happy", poppy=C(pose="idle"))
L("marco", "Rule one: be silent like a ninja.", marco=C(pose="tiptoe", x=620), emo="focused")
L("marco", "Rule two: be invisible like a... a really sneaky ninja.", marco=C(pose="hide", x=660))
L("brocco", "Those are the same rule.", emo="annoyed")
L("marco", "Rule three. The most important rule.", emo="stern", marco=C(pose="idle"))
L("poppy", "Be pop-tastic?", emo="excited", poppy=C(pose="vibrate"))
L("marco", "Do. NOT. Pop.", emo="stern", cam=dict(zoom=2.2, x=560, y=650))
A(0.7, poppy=C(pose="squeeze", emo="strain"), cam=dict(zoom=2.0, x=1100, y=700), sfx="tension")
L("poppy", "Mm-hmm! Not popping! Totally fine!", emo="strain", poppy=C(pose="vibrate"))
A(0.5, poppy=C(pose="vibrate", emo="strain"), fx="shake", cam=dict(zoom=2.6, x=1100, y=720))
L("brocco", "Her face is doing the thing!", emo="scared", brocco=C(hair="up", pose="scared"))
A(0.25, poppy=C(pose="pop", y=500, x=1250), sfx="pop_big", fx="flash", cam=W, t=0.12, pow="POP!")
A(0.3, poppy=C(pose="pop", y=300, x=1700, rot=180), sfx="boing", t=0.22)
A(0.3, poppy=C(pose="pop", y=380, x=820, rot=360), brocco=C(emo="dizzy", pose="bonk"), sfx="bonk", t=0.25, pow="BONK!")
A(0.35, poppy=C(pose="pop", y=600, x=1600, rot=540), sfx="boing", t=0.25)
A(0.5, poppy=C(pose="dizzy", y=640, x=1640, rot=0), eggs=C(pose="awake"), sfx="crash", fx="shake", pow="CRASH!")
L("eggs", "Who's there? Is it morning? I'm scared! I'm Kevin!", emo="scared", eggs=C(pose="panic"))
L("poppy", "Hi Kevin!", emo="happy", poppy=C(emo="dizzy"))
L("brocco", "This is a terrible idea. This was ALWAYS a terrible idea!", emo="scared", brocco=C(pose="scared"))
A(0.6, sfx="door_seal", fx="door_glow_start", cam=W)
L("marco", "DOOR!", emo="shock", pre=0.0, post=0.0, fx="golden",
  marco=C(pose="shock"), poppy=C(pose="shock"), brocco=C(pose="shock"))
A(0.25, fx="golden", t=0.1, marco=C(pose="freeze_upside", rot=180, y=700), poppy=C(pose="freeze", x=1500, y=200, rot=170),
  brocco=C(pose="freeze_hug"), eggs=C(pose="freeze"), cam=W)
A(1.0, fx="golden", sfx="fridge_hum", hand=C(vis=True, x=2300, y=520), cam=dict(zoom=1.0, x=1100, y=540))
A(1.0, fx="golden", hand=C(x=700, y=520, pose="grab"), cam=dict(zoom=1.4, x=760, y=560))
A(0.4, fx="golden", hand=C(pose="hold_bottle"), sfx="grab", cam=dict(zoom=2.2, x=700, y=650))
A(0.9, fx="golden", hand=C(x=2400, y=420, pose="hold_bottle"), cam=W)
A(0.4, sfx="door_close", fx="door_glow_end", hand=C(vis=False))
L("marco", "Nailed it.", emo="proud", cam=dict(zoom=2.0, x=560, y=650))
L("brocco", "You're upside down.", emo="annoyed")
L("marco", "Upside down is a totally valid hero pose.", emo="proud")
L("poppy", "Can I come down now? I'm stuck on the ceiling!", emo="happy", cam=dict(zoom=1.6, x=1500, y=300))

# ================================================================ THEME
S("theme", "theme", light="bright", music="theme",
  cast={"marco": C(x=-300, y=1000, s=1.1), "brocco": C(x=-300, y=1000, s=1.1), "poppy": C(x=-300, y=1000, s=1.1)}, cam=W)
A(2.2, fx="theme_title", cam=W)
A(2.4, marco=C(x=960, pose="roll"), fx="theme_marco", sfx="whoosh", cam=W)
A(0.6, marco=C(pose="hero"), cam=dict(zoom=1.4, x=960, y=760))
A(2.2, marco=C(x=2400, pose="run"), brocco=C(x=960, pose="gadget"), fx="theme_brocco", sfx="whoosh", cam=W)
A(0.6, brocco=C(pose="hero"), cam=dict(zoom=1.4, x=960, y=700))
A(2.2, brocco=C(x=2400, pose="run"), poppy=C(x=960, pose="bounce"), fx="theme_poppy", sfx="whoosh", cam=W)
A(0.6, poppy=C(pose="hero"), cam=dict(zoom=1.5, x=960, y=800))
A(2.4, poppy=C(x=1300), brocco=C(x=960), marco=C(x=620), fx="theme_villain", cam=W)
A(4.0, marco=C(pose="hero"), brocco=C(pose="hero"), poppy=C(pose="hero"), fx="theme_logo", sfx="cheer", cam=W)

# ================================================================ PATROL
S("patrol", "door_shelves", light="dark", music="hq",
  cast={"marco": C(x=-200, y=G, f=1), "brocco": C(x=-350, y=G, f=1), "poppy": C(x=-480, y=G, f=1),
        "grape": C(x=1450, y=G, pose="stuck"), "jelly": C(x=1450, y=G)}, cam=W)
A(1.4, marco=C(x=500, pose="march"), brocco=C(x=350, pose="march"), poppy=C(x=220, pose="march"), sfx="march", t=1.3, cam=W)
L("marco", "Night patrol, sound off! Top shelf?", emo="proud", marco=C(pose="hero"))
L("brocco", "All quiet. Except Mayor Mustard snoring like a leaf blower.", emo="focused", sfx="snore")
L("poppy", "Bottom shelf?", emo="excited")
L("brocco", "Also quiet. Except the pickles. The pickles are always plotting.", emo="worried")
L("marco", "Classic pickles.", emo="stern")
L("grape", "Help! Help! Somebody! I'm stuck in the jelly!", emo="scared", grape=C(pose="struggle"))
L("marco", "A grape in distress! Snack Patrol, ROLL OUT!", emo="proud", marco=C(pose="hero"), sfx="hero_sting")
A(0.6, marco=C(x=1300, pose="roll"), sfx="roll", t=0.55, cam=W)
A(0.5, marco=C(x=1330, pose="stuck"), sfx="splat", fx="jelly_wobble", pow="SPLAT!")
L("marco", "Okay. The jelly got me too.", emo="embarrassed", marco=C(pose="stuck"))
L("poppy", "Don't worry, I've got this! Pop bounce!", emo="excited", poppy=C(pose="pop", x=1200, y=500))
A(0.45, poppy=C(x=1400, y=G - 40, pose="stuck"), sfx="splat", fx="jelly_wobble", t=0.35, pow="SPLOOSH!")
L("poppy", "Ooh, squishy! I like it in here!", emo="happy", poppy=C(pose="stuck"))
L("brocco", "Okay. Nobody move. We do this the smart way.", emo="focused", brocco=C(pose="gadget"))
A(0.8, brocco=C(x=1050, pose="fire_hook"), sfx="twang", fx="rope_to_grape")
A(1.0, brocco=C(pose="reel"), fx="rope_to_grape", sfx="reel", grape=C(x=1150, pose="free"), jelly=C(pose="wobble"))
L("grape", "You saved me! You're my hero! What's your name?", emo="happy", grape=C(pose="hug"))
L("brocco", "Brocco. Snack Patrol's brains.", emo="proud")
L("marco", "And muscle! Hello? Can somebody get the muscle out of the jelly?", emo="embarrassed")
L("poppy", "Five more minutes!", emo="happy")
A(0.9, grape=C(x=2300, pose="run"), sfx="scurry")

# ================================================================ ACT 1: CEREMONY
S("ceremony", "middle_shelf", light="dark", music="pomp", bumper=True,
  cast={"cake": C(x=1300, y=G), "mayor": C(x=760, y=G - 20, f=1), "crowd": C(x=960, y=1080),
        "crumb1": C(x=180, y=G, s=0.8, vis=False), "crumb2": C(x=240, y=G, s=0.75, vis=False),
        "crumb3": C(x=120, y=G, s=0.7, vis=False)}, cam=W)
A(1.2, cam=dict(zoom=1.05, x=1150, y=500), sfx="fanfare")
L("mayor", "Citizens of the Fridge Kingdom! Behold, the Grand Cake!", emo="proud", mayor=C(pose="speech"))
L("crowd", "Ooooh!", emo="happy", crowd=C(pose="clap"), sfx="aww")
L("mayor", "Tomorrow it leaves for the Birthday Party! The greatest honor in the land!", mayor=C(pose="arms_up"))
L("crowd", "Is it chocolate inside?", emo="happy")
L("mayor", "It is vanilla. With sprinkles. And a candle shaped like a seven!", emo="proud")
L("crowd", "Ooooh!", emo="happy", crowd=C(pose="clap"))
L("mayor", "And I, your Mayor, personally... was standing nearby when it arrived.", emo="smug", mayor=C(pose="speech"))
A(1.0, sfx="clap_polite", crowd=C(pose="clap"), cam=W)
A(0.7, crumb1=C(vis=True, x=260), crumb2=C(vis=True, x=330), crumb3=C(vis=True, x=200),
  cam=dict(zoom=2.0, x=270, y=760), sfx="sneak")
L("crumb1", "That's it. That's the cake. The Lordship wants the cake.", emo="sneaky")
L("crumb2", "He wants a RAKE?", emo="confused")
L("crumb3", "He wants to BAKE?", emo="confused")
L("crumb2", "He wants a SNAKE?", emo="confused")
L("crumb1", "Cake! C-A-K-E! Just follow me!", emo="annoyed")
A(0.8, crumb1=C(x=-200), crumb2=C(x=-150), crumb3=C(x=-250), sfx="scurry", cam=dict(zoom=1.5, x=300, y=700))

# ================================================================ LAIR
S("lair", "back_shelf", light="spooky", music="villain",
  cast={"lord": C(x=980, y=G, s=1.1, pose="hidden"), "crumb1": C(x=500, y=G, s=0.8, f=1),
        "crumb2": C(x=600, y=G, s=0.75, f=1), "crumb3": C(x=400, y=G, s=0.7, f=1)}, cam=W)
A(1.0, cam=dict(zoom=1.1, x=960, y=560), sfx="spooky")
L("crumb1", "Lordship! We found it! The biggest cake ever!", emo="happy", crumb1=C(pose="salute"))
A(1.0, lord=C(pose="rise"), sfx="rise", fx="lightning", cam=dict(zoom=1.4, x=980, y=520), pow="KRAKOOM!")
L("lord", "Excellent. Do you know how long I have sat on this shelf?", emo="grumpy", lord=C(pose="dramatic"))
L("crumb3", "Since Tuesday?", emo="confused")
L("lord", "Three. Whole. Weeks! Forgotten! Ignored! Not even a SNIFF!", emo="angry", lord=C(pose="rage"), fx="shake_small")
L("crumb2", "You do smell a little, my Lordship.", emo="happy")
L("lord", "Silence!", emo="angry", fx="lightning", sfx="thunder")
L("lord", "Tomorrow, the humans will open that door, reach for that cake... and find ME instead!", emo="sly",
  lord=C(pose="scheme"))
L("lord", "Then everyone will finally pay attention to the Leftover Lord!", emo="evil", lord=C(pose="arms_up"))
L("lord", "Behold, my delicious revenge! Mwa ha ha ha!", emo="evil", lord=C(pose="laugh"), fx="lightning")
L("crumb1", "Mwa ha ha!", emo="happy", crumb1=C(pose="salute"), crumb2=C(pose="salute"), crumb3=C(pose="salute_wrong"))
A(0.5, crumb3=C(pose="fall", rot=90), sfx="bonk", pow="BONK!")
L("crumb3", "I'm okay!", emo="dizzy")

# ================================================================ REHEARSAL
S("rehearsal", "back_shelf", light="spooky", music="villain",
  cast={"lord": C(x=800, y=G, s=1.1, f=1), "spoon": C(x=1250, y=G),
        "crumb1": C(x=1500, y=G, s=0.8, f=-1), "crumb2": C(x=1600, y=G, s=0.75, f=-1),
        "crumb3": C(x=1700, y=G, s=0.7, f=-1)}, cam=W)
L("lord", "To fool the humans, I must BECOME the cake. Observe, my crumbs.", emo="sly", lord=C(pose="dramatic"))
A(0.5, lord=C(pose="pose_cake"), sfx="ding")
L("lord", "Cake pose number one. Sweet. Innocent. Delicious.", emo="smug")
L("crumb1", "Too grumpy, my Lordship! Two out of ten!", emo="happy", crumb1=C(pose="sign_score"))
A(0.5, lord=C(pose="smile_forced", emo="forced"), sfx="squeak")
L("lord", "Cake pose number two. Very birthday-ish!", emo="forced")
L("crumb2", "You look like a sad sandwich!", emo="happy")
L("lord", "I am NOT a sandwich!", emo="angry", lord=C(pose="rage"), fx="shake_small")
A(0.6, lord=C(pose="spin"), sfx="whoosh")
L("lord", "Cake pose number three. Ta-daaa!", emo="happy", lord=C(pose="ta_da"))
L("crumb3", "Ooh! Like a beautiful cake... snake!", emo="happy", crumb3=C(pose="clap"))
L("lord", "Close enough. Tomorrow, we strike!", emo="evil", lord=C(pose="laugh"), fx="lightning")

# ================================================================ BRIEFING
S("briefing", "hq", light="dark", music="hq",
  cast={"marco": C(x=560, y=G, f=1), "brocco": C(x=980, y=G, f=-1),
        "poppy": C(x=1250, y=G, f=-1), "granny": C(x=2200, y=G, f=-1)}, cam=W)
A(0.8, sfx="hq_beeps", poppy=C(pose="bounce"), cam=W)
L("marco", "Great job tonight, team. Especially me.", emo="proud", marco=C(pose="cocky"))
L("brocco", "You were stuck in jelly for twenty minutes.", emo="annoyed")
L("marco", "Heroically stuck.", emo="proud")
A(1.2, granny=C(x=1600, pose="hobble"), sfx="cane_taps", cam=dict(zoom=1.2, x=1500, y=600))
L("granny", "Children! Children! I've seen crumbs sneaking toward the Grand Cake!", emo="worried", granny=C(pose="idle"))
L("brocco", "Crumbs? That means the Leftover Lord!", emo="scared", brocco=C(hair="up"))
L("granny", "Reminds me of the Great Pickle Panic of last Tuesday, which began, as these things do, with a pickle...",
  emo="happy", granny=C(pose="story"))
L("granny", "Now this pickle had a cousin, who had a cousin, who was a cucumber...", emo="happy")
A(0.6, poppy=C(pose="sleep", emo="sleep"), marco=C(emo="bored"), sfx="snore", cam=dict(zoom=1.8, x=1250, y=700))
L("marco", "Thank you, Granny! Snack Patrol, ROLL OUT!", emo="proud", marco=C(pose="hero"), sfx="hero_sting",
  poppy=C(pose="idle", emo="excited"))
L("brocco", "Wait! We need a plan! I made a map!", emo="worried", brocco=C(pose="map"))
L("brocco", "If we sneak in from the crisper side and use the yogurt cups for cover...", brocco=C(pose="map_point"), emo="focused")
L("marco", "Plans are for people who can't roll. I'll handle it myself.", emo="smug", marco=C(pose="cocky"))
A(0.5, marco=C(x=-300, pose="roll"), sfx="whoosh", t=0.45, cam=W)
L("poppy", "Not if I handle it FIRST!", emo="excited", poppy=C(pose="bounce"))
A(0.5, poppy=C(x=-300, pose="pop", y=600), sfx="pop", t=0.45)
L("brocco", "Nobody is handling anything ALONE!", emo="angry", brocco=C(pose="yell"))
A(0.8, sfx="cricket", cam=dict(zoom=2.0, x=980, y=650))
L("brocco", "Hello?", emo="sad")
L("granny", "Want to hear the end of my pickle story?", emo="happy", cam=dict(zoom=1.6, x=1600, y=650))
L("brocco", "This is a terrible idea.", emo="sad", brocco=C(pose="sigh"))

# ================================================================ ACT 2: MARCO ALONE
S("marco_alone", "shelf_edge", light="dark", music="action", bumper=True,
  cast={"marco": C(x=-200, y=G, f=1)}, cam=W)
L("marco", "Who needs a plan? Meatball... ROLL!", emo="proud", marco=C(pose="tuck", x=200))
A(1.0, marco=C(pose="roll", x=1200), sfx="roll", fx="speedlines", t=0.9, cam=dict(zoom=1.2, x=1000, y=600))
L("marco", "Look at that speed! Look at that form! Perfect ten!", emo="proud", marco=C(pose="roll", x=1700), fx="speedlines")
A(0.3, fx="sign_back_shelf", cam=dict(zoom=1.8, x=1500, y=650))
L("marco", "Wait. The Back Shelf was... back there.", emo="worried", marco=C(pose="roll", x=1900))
A(0.7, marco=C(pose="cartoon_hang", x=1880, y=G), sfx="record_scratch", t=0.15, cam=dict(zoom=2.0, x=1800, y=700))
L("marco", "Uh oh.", emo="worried")
A(1.0, marco=C(pose="fall", y=1500, rot=200), sfx="fall_whistle", t=0.9, cam=dict(zoom=1.4, x=1800, y=800))

S("jam", "jam_shelf", light="dark", music="action",
  cast={"marco": C(x=960, y=-200, f=1, pose="fall")}, cam=W)
A(0.45, marco=C(y=G, pose="stuck"), sfx="splat", fx="jam_splash", t=0.3, pow="SPLAT!")
L("marco", "I meant to do that.", emo="embarrassed", marco=C(pose="stuck"), cam=dict(zoom=1.9, x=960, y=760))
L("marco", "No problem. Meatball... wiggle!", emo="focused", marco=C(pose="struggle"))
A(0.9, marco=C(pose="spin_stuck"), sfx="squelch", fx="jam_splash")
L("marco", "Meatball... SUPER wiggle!", emo="strain", marco=C(pose="spin_stuck"))
A(0.9, marco=C(pose="spin_stuck"), sfx="squelch", fx="jam_splash", cam=dict(zoom=2.3, x=960, y=760))
A(0.5, marco=C(pose="pop_free", y=500, rot=180), sfx="cork_pop", t=0.3, cam=W, pow="FWOOP!")
A(0.5, marco=C(pose="sticky", y=G, rot=360, x=1200), sfx="splat_small", t=0.4)
L("marco", "Free! And extra sticky. Gross. But still a hero!", emo="proud", marco=C(pose="sticky"))
A(0.9, marco=C(pose="sticky_walk", x=2300), sfx="squelch", t=0.85)

# ================================================================ POPPY ALONE
S("poppy_alone", "jar_alley", light="dark", music="action",
  cast={"poppy": C(x=-100, y=600, f=1, pose="pop")}, cam=W)
L("poppy", "Pop bounce! Pop bounce! I'm the fastest snack in the fridge!", emo="excited", poppy=C(pose="pop", x=500, y=300))
A(0.3, poppy=C(x=900, y=700, rot=120), sfx="boing", t=0.25, pow="BOING!")
A(0.3, poppy=C(x=1300, y=250, rot=240), sfx="boing", t=0.25)
L("poppy", "Okay, slowing down now. Any second now. Uh oh!", emo="panic", poppy=C(x=1650, y=650, rot=360))
L("poppy", "Pop! Pop! POP!", emo="panic", poppy=C(x=1100, y=150, rot=480))
A(0.45, poppy=C(x=1400, y=-300, rot=600), sfx="whoosh_up", t=0.4)

S("freezer", "freezer", light="icy", music="icy",
  cast={"chill": C(x=1250, y=G, f=-1), "poppy": C(x=700, y=-200, pose="pop")}, cam=W)
A(0.45, poppy=C(y=G, pose="faceplant"), sfx="snow_thud", fx="snow_puff", t=0.3, pow="FLUMP!")
L("poppy", "Brrr! Where am I? Why is everything so sparkly?", emo="curious", poppy=C(pose="idle"))
A(0.8, chill=C(pose="turn_slow", f=-1), cam=dict(zoom=1.5, x=1200, y=640))
L("chill", "Hey... little... buddy.", emo="chill")
L("poppy", "Hi! I'm Poppy! Who are you? What do you do? Do you like bouncing?", emo="excited")
L("chill", "I'm Chill. I... chill.", emo="chill")
L("poppy", "Cool! I gotta go save a cake! Bye Chill!", emo="excited", poppy=C(pose="pop", y=500, x=850))
A(0.5, poppy=C(pose="frozen", y=G, x=900), sfx="freeze_zap", fx="frost", pow="FREEZE!")
L("poppy", "B-b-b-brrrrr.", emo="cold", cam=dict(zoom=2.2, x=900, y=720))
L("chill", "Yeah... it's like that... up here.", emo="chill")
A(1.1, poppy=C(pose="frozen", x=-300), sfx="slide", t=1.0, cam=W)
L("chill", "Later... dude.", emo="chill", chill=C(pose="wave"))

# ================================================================ BROCCO ALONE
S("brocco_alone", "crisper", light="dark", music="tinker",
  cast={"brocco": C(x=760, y=G, f=1)}, cam=W)
A(1.0, brocco=C(pose="build"), sfx="tinker", cam=dict(zoom=1.6, x=800, y=650))
L("brocco", "Fine. If they won't listen, I'll stop the Leftover Lord myself.", emo="annoyed", brocco=C(pose="build"))
L("brocco", "One lettuce leaf. One rubber band. Calculated launch angle...", emo="focused", brocco=C(pose="glider"))
L("brocco", "Wind speed zero, because we live in a fridge. Launching!", emo="happy")
A(0.4, brocco=C(pose="pull"), sfx="stretch")
A(0.3, brocco=C(pose="fly_back", x=200, y=500, rot=-40), sfx="snap", t=0.25, cam=W, pow="TWANG!")
A(0.4, brocco=C(pose="fly_back", x=-200, y=600, rot=-90), t=0.3)

S("olives", "olive_jar", light="dark", music="tinker",
  cast={"brocco": C(x=-200, y=500, pose="fly_back", rot=-90)}, cam=W)
A(0.4, brocco=C(x=960, y=700, pose="hidden"), sfx="plop", t=0.3, pow="PLOP!")
A(0.6, brocco=C(pose="olive_hat", y=640), sfx="pop_small", cam=dict(zoom=1.7, x=960, y=600))
L("brocco", "I'm fine. Everything is fine.", emo="sad", brocco=C(pose="olive_hat"))
L("brocco", "Plan B. A cling film balloon. Science never fails.", emo="focused", brocco=C(pose="build"))
A(1.0, brocco=C(pose="balloon", y=500), sfx="inflate", cam=W)
A(1.0, brocco=C(pose="balloon", y=250, x=1100), sfx="float")
L("brocco", "It's working! It's actually working! Ha ha!", emo="happy", brocco=C(pose="balloon", y=200))
A(0.5, brocco=C(pose="balloon", y=180), fx="toothpick_poke", sfx="tension", cam=dict(zoom=1.8, x=1100, y=200))
L("brocco", "Is that a toothpick?", emo="worried")
A(0.3, brocco=C(pose="balloon_pop", y=180), sfx="pop_big", fx="flash", pow="POP!")
A(1.0, brocco=C(pose="spin_fly", x=-300, y=400, rot=-720), sfx="deflate", t=0.9, cam=W)

# ================================================================ THE SWAP
S("swap", "middle_shelf", light="dark", music="villain",
  cast={"cake": C(x=1300, y=G), "lord": C(x=600, y=G, f=1, pose="sneak"),
        "crumb1": C(x=1150, y=G, s=0.8, f=1), "crumb2": C(x=1220, y=G, s=0.75, f=1),
        "crumb3": C(x=1080, y=G, s=0.7, f=1), "tray": C(x=1300, y=G + 10, vis=False)}, cam=W)
L("lord", "Push, my crumbs! Push like you've never pushed before!", emo="evil",
  crumb1=C(pose="push"), crumb2=C(pose="push"), crumb3=C(pose="push"))
A(1.2, cake=C(x=1700), tray=C(vis=True, x=1700), crumb1=C(x=1550, pose="push"), crumb2=C(x=1620, pose="push"),
  crumb3=C(x=1480, pose="push"), sfx="scrape", t=1.1)
L("crumb2", "It's so heavy! Why is cake so heavy?", emo="strain")
L("crumb3", "Because it's full of FEELINGS!", emo="happy")
A(0.8, lord=C(x=1300, pose="hop"), sfx="boing", cam=dict(zoom=1.5, x=1300, y=560))
A(0.6, lord=C(pose="whipped"), sfx="squirt", pow="SQUIRT!")
A(0.5, lord=C(pose="candle"), sfx="pop_small")
L("lord", "Ha! Who could tell the difference?", emo="smug", lord=C(pose="pose_cake"))
L("crumb1", "You look beautiful, my Lordship!", emo="happy")
L("crumb2", "You look like a cake, my Lordship!", emo="happy")
L("crumb3", "You look like a snake, my Lordship!", emo="confused")
L("lord", "...Thank you?", emo="confused")
A(0.9, sfx="human_cake_call", fx="muffled_voices", cam=W)
L("lord", "The humans! Places, everyone! Act like dessert!", emo="evil", fx="footsteps_shake", sfx="kids_cheer_far")

# ================================================================ REGROUP
S("regroup", "middle_shelf_left", light="dark", music="tense",
  cast={"marco": C(x=-200, y=G, f=1, pose="sticky"), "poppy": C(x=2100, y=G, f=-1, pose="frozen"),
        "brocco": C(x=960, y=-300, pose="olive_hat")}, cam=W)
A(0.8, marco=C(x=760, pose="sticky_walk"), poppy=C(x=1160, pose="thaw"), sfx="squelch", t=0.75)
A(0.5, brocco=C(y=G, x=960, pose="olive_hat"), sfx="bonk", fx="shake_small", t=0.3,
  marco=C(pose="bonk", emo="dizzy"), poppy=C(pose="bonk", emo="dizzy"), pow="BONK!")
L("marco", "Brocco? Why are you wearing an olive?", emo="confused", marco=C(pose="idle"))
L("brocco", "Why are YOU covered in jam?", emo="annoyed", brocco=C(pose="idle"))
L("poppy", "Why am I an ice cube?", emo="cold", poppy=C(pose="idle"))
L("marco", "Look, I had it totally under control.", emo="smug", marco=C(pose="cocky"))
L("poppy", "I had it under MORE control!", emo="annoyed", poppy=C(pose="arms_cross"))
L("brocco", "We each had it under NO control!", emo="angry", brocco=C(pose="yell"))
L("brocco", "We split up, and we all got splatted, frozen, or pickled.", emo="sad", brocco=C(pose="idle"))
L("marco", "Technically you got olived.", emo="happy")
L("brocco", "The humans are coming. One of us can't fix this.", emo="worried")
L("brocco", "But maybe... all three of us can.", emo="hopeful")
A(0.9, marco=C(emo="thinking"), poppy=C(emo="thinking"), cam=dict(zoom=1.2, x=960, y=600))
L("marco", "You're right. I'm sorry I rolled off without you.", emo="sad")
L("poppy", "Me too! I'm sorry I bounced off without you!", emo="sad")
L("marco", "So... what's the plan, brains?", emo="happy", marco=C(pose="idle"))
L("brocco", "I thought you'd never ask.", emo="proud", brocco=C(pose="hero"))

# ================================================================ PLAN
S("combo_plan", "middle_shelf_left", light="dark", music="heroic",
  cast={"marco": C(x=700, y=G, f=1), "poppy": C(x=1220, y=G, f=-1), "brocco": C(x=960, y=G)}, cam=W)
L("brocco", "Poppy, you're the speed. Marco, you're the power. I'm the aim.", emo="focused",
  brocco=C(pose="frost_draw"), fx="frost_plan")
L("brocco", "Together, we do the Snack Attack Combo!", emo="proud", brocco=C(pose="gadget"), sfx="hero_sting")
L("poppy", "That sounds AMAZING! What is it?", emo="excited")
L("brocco", "Poppy launches Marco, Marco bowls the Lord, I pull the cake back with my grappling hook.", emo="focused")
L("marco", "I love it. I love it so much.", emo="happy")
A(0.6, marco=C(pose="hero"), poppy=C(pose="hero"), brocco=C(pose="hero"), sfx="power_up", cam=dict(zoom=1.3, x=960, y=620))
L("marco", "Snack Patrol...", emo="proud", post=0.02)
L("poppy", "Team...", emo="excited", post=0.02)
L("brocco", "Go!", emo="proud")

# ================================================================ OBSTACLE RUN
S("obstacle", "door_shelves", light="dark", music="heroic",
  cast={"marco": C(x=200, y=G, f=1), "poppy": C(x=80, y=G, f=1), "brocco": C(x=320, y=G, f=1),
        "peas": C(x=900, y=G), "crumb1": C(x=1100, y=G, s=0.8, f=-1),
        "crumb2": C(x=1180, y=G, s=0.75, f=-1), "eggs": C(x=1600, y=620, s=0.8, pose="awake")}, cam=W)
L("crumb1", "Halt! Nobody gets past the Great Pea Wall!", emo="sneaky", crumb1=C(pose="block"))
L("crumb2", "The Great BEE Wall!", emo="happy", crumb2=C(pose="block"))
L("crumb1", "PEA! It's peas!", emo="annoyed")
L("marco", "Leave the wall to me. Meatball ROLL!", emo="proud", marco=C(pose="tuck"))
A(0.6, marco=C(pose="roll", x=1000), sfx="roll", t=0.55, fx="speedlines")
A(0.45, peas=C(pose="scatter"), sfx="peas_scatter", fx="shake_small",
  crumb1=C(pose="tumble", x=1400, y=500, rot=200), crumb2=C(pose="tumble", x=1500, y=450, rot=-200), t=0.4, pow="KA-POW!")
A(0.45, crumb1=C(x=2200, y=G), crumb2=C(x=2300, y=G), t=0.4)
L("crumb2", "We'll tell the Lordship you were mean!", emo="sad")
L("poppy", "Look! The egg tray! It's swinging!", emo="excited", eggs=C(pose="swing"))
L("brocco", "Timing is everything. Poppy, bounce on three. One, two...", emo="focused", brocco=C(pose="fire_hook"))
A(0.35, poppy=C(pose="pop", x=1450, y=400), sfx="pop", t=0.3)
L("brocco", "...I said on THREE!", emo="annoyed")
A(0.5, poppy=C(pose="pop", x=1700, y=520), sfx="boing", t=0.4, pow="BOING!")
L("eggs", "Wheee! Do it again! Do it again! I'm Kevin!", emo="happy", eggs=C(pose="party"))
A(0.9, brocco=C(x=1550, pose="swing_rope"), fx="rope_up", sfx="whoosh", t=0.8)
A(0.6, brocco=C(x=1850, y=G, pose="hero"), marco=C(x=1700), poppy=C(x=1780, y=G, pose="idle"), cam=dict(zoom=1.0, x=1300, y=540))
L("marco", "That was actually awesome.", emo="happy")
L("brocco", "That's teamwork. Now let's save that cake!", emo="proud", brocco=C(pose="hero"))
A(0.7, marco=C(x=2400, pose="run"), poppy=C(x=2450, pose="run"), brocco=C(x=2350, pose="run"), t=0.65)

# ================================================================ ACT 3: THE COMBO
S("combo", "middle_shelf", light="dark", music="heroic", bumper=True,
  cast={"cake": C(x=1750, y=G), "tray": C(x=1750, y=G + 10),
        "lord": C(x=1300, y=G, pose="pose_cake", f=-1),
        "marco": C(x=200, y=G, f=1), "poppy": C(x=100, y=G, f=1), "brocco": C(x=340, y=G, f=1),
        "crumb1": C(x=1450, y=G, s=0.8, f=-1), "crumb2": C(x=1520, y=G, s=0.75, f=-1),
        "crumb3": C(x=1600, y=G, s=0.7, f=-1)}, cam=W)
L("lord", "Snack Patrol! You're too late! I am the cake now!", emo="evil", lord=C(pose="arms_up"))
L("marco", "Nice try, Leftover Lord. That's the worst cake costume I've ever seen.", emo="smug")
L("lord", "How DARE you! It's at least a seven out of ten!", emo="angry", lord=C(pose="rage"))
L("crumb1", "It's a two, my Lordship.", emo="happy")
L("brocco", "Now!", emo="focused")
A(0.5, brocco=C(pose="fire_hook"), sfx="twang", fx="rope_to_tray")
A(0.35, fx="rope_to_tray", sfx="thunk")
A(0.4, poppy=C(pose="squeeze", x=130), marco=C(pose="tuck"), fx="rope_to_tray", cam=dict(zoom=1.8, x=230, y=720))
L("marco", "Snack Attack...", emo="proud", fx="rope_to_tray", post=0.0)
L("poppy", "COMBO!", emo="excited", fx="rope_to_tray", post=0.05)
A(0.3, poppy=C(pose="pop"), sfx="pop_big", fx="flash", t=0.1, pow="POP!")
A(1.6, marco=C(pose="roll", x=1180), fx="slowmo_speedlines", sfx="slowmo_whoosh", t=1.6, cam=dict(zoom=1.3, x=900, y=600))
L("lord", "Oh, crumbs.", emo="shock", lord=C(pose="shock"), fx="slowmo_speedlines", cam=dict(zoom=2.4, x=1300, y=500))
A(0.4, marco=C(pose="roll", x=1500), lord=C(pose="tumble", x=1250, y=520, rot=-120), sfx="bowling", fx="flash",
  crumb1=C(pose="tumble", x=1700, y=500, rot=200), crumb2=C(pose="tumble", x=1800, y=400, rot=-200),
  crumb3=C(pose="tumble", x=1650, y=350, rot=300), t=0.25, cam=W, pow="STRIKE!")
A(0.6, lord=C(pose="tumble", x=900, y=G, rot=-360), sfx="soft_land", fx="marshmallow",
  crumb1=C(x=2200, y=G), crumb2=C(x=2250, y=G), crumb3=C(x=2150, y=G), t=0.45)
L("brocco", "Reeling in the cake!", emo="strain", brocco=C(pose="reel"), cake=C(x=1300), tray=C(x=1300), fx="rope_to_tray",
  sfx="reel", marco=C(pose="idle", x=1580), poppy=C(x=500, pose="idle"))
A(0.9, fx="candle_wobble", cam=dict(zoom=2.4, x=1300, y=430), sfx="tension")
L("poppy", "Don't fall, candle! Don't fall!", emo="scared", fx="candle_wobble")
A(0.5, fx="candle_still", sfx="ding", cam=dict(zoom=2.0, x=1300, y=430))
L("marco", "We did it!", emo="happy", cam=W)
A(0.5, sfx="door_seal", fx="door_glow_start", cam=W)
L("brocco", "DOOR!", emo="shock", post=0.0, fx="golden", marco=C(pose="shock"), poppy=C(pose="shock"), brocco=C(pose="shock"))
A(0.25, fx="golden", t=0.1, marco=C(pose="freeze_hero"), poppy=C(pose="freeze"), brocco=C(pose="freeze_hug"),
  lord=C(pose="freeze_awkward", rot=-20), cam=W)
A(1.0, fx="golden", hand=C(vis=True, x=2400, y=420), sfx="fridge_hum")
A(1.1, fx="golden", hand=C(x=1300, y=500, pose="grab_cake"), cam=dict(zoom=1.2, x=1150, y=520))
A(0.4, fx="golden", hand=C(pose="hold_cake"), cake=C(vis=False), tray=C(vis=False))
A(1.1, fx="golden", hand=C(x=2500, y=300, pose="hold_cake"), sfx="kids_cheer_near", cam=W)
A(0.4, fx="door_glow_end", sfx="door_close", hand=C(vis=False))

# ================================================================ LONELY
S("lonely", "middle_shelf", light="dark", music="sad",
  cast={"lord": C(x=900, y=G, pose="slump", f=1), "marco": C(x=1580, y=G, f=-1),
        "poppy": C(x=500, y=G, f=1), "brocco": C(x=340, y=G, f=1)}, cam=W)
L("marco", "Ha! The cake made it to the party! Snack Patrol wins!", emo="happy", marco=C(pose="cheer"))
L("lord", "They didn't even look at me. Again.", emo="sad", lord=C(pose="slump"))
L("lord", "Nobody ever remembers the Leftover Lord.", emo="sad")
A(0.8, marco=C(pose="idle", emo="sad"), cam=dict(zoom=1.6, x=1500, y=640))
A(0.7, poppy=C(x=760, pose="hop", emo="curious"), sfx="boing_soft")
L("poppy", "Hey, Leftover Lord? When's YOUR birthday?", emo="curious", poppy=C(pose="idle"))
L("lord", "I... I don't know. I've been back here so long, I forgot.", emo="sad")
L("poppy", "That's the saddest thing I've ever heard!", emo="sad")
A(0.6, marco=C(x=1200, emo="thinking"), brocco=C(x=560, emo="thinking"), cam=W)
L("brocco", "Are you thinking what I'm thinking?", emo="happy", sfx="idea_ding")
L("marco", "That we should rename the team Marco Patrol?", emo="happy")
L("brocco", "No.", emo="annoyed")
L("marco", "Party. I meant party.", emo="happy")

# ================================================================ PARTY
S("party", "party", light="party", music="party",
  cast={"lord": C(x=960, y=G, pose="idle", f=1, emo="surprised"), "marco": C(x=1300, y=G, f=-1, pose="hat"),
        "poppy": C(x=640, y=G, f=1, pose="hat"), "brocco": C(x=420, y=G, f=1, pose="hat"),
        "eggs": C(x=1650, y=G, s=0.8, pose="party"), "cupcake": C(x=960, y=G - 20, vis=True),
        "granny": C(x=200, y=G, f=1), "grape": C(x=1500, y=G, f=-1)}, cam=W)
A(0.5, fx="confetti", sfx="party_horn")
L("marco", "Surprise! Happy Forgot-Day, Leftover Lord!", emo="happy", sfx="cheer",
  poppy=C(pose="bounce"), brocco=C(pose="cheer"), eggs=C(pose="party"))
L("lord", "A party? For... me?", emo="touched", lord=C(pose="sniffle"))
L("granny", "Everyone deserves a birthday, dear. Even leftovers.", emo="happy")
L("grape", "And he gets the first cupcake!", emo="happy")
L("lord", "This changes NOTHING, Snack Patrol! I am still your enemy!", emo="angry", lord=C(pose="dramatic"))
A(0.6, lord=C(emo="sheepish", pose="idle"))
L("lord", "...Is there more frosting?", emo="sheepish")
L("poppy", "SO much more frosting!", emo="excited", poppy=C(pose="pop", y=600), sfx="pop")
L("marco", "Dance party!", emo="happy", marco=C(pose="dance"), sfx="party_horn")
A(2.0, marco=C(pose="dance"), poppy=C(pose="dance", y=G), brocco=C(pose="dance"), eggs=C(pose="party"), cam=W)
L("lord", "Fine. One dance. Behold... the Casserole Shuffle!", emo="smug", lord=C(pose="dance"))
A(2.2, lord=C(pose="dance"), marco=C(pose="dance"), poppy=C(pose="dance"), brocco=C(pose="dance"), sfx="cheer",
  cam=dict(zoom=1.5, x=960, y=600))
L("brocco", "Okay. That is a really good dance.", emo="happy")
L("eggs", "Best party ever! I'm Kevin!", emo="happy")

# ================================================================ TAG
S("tag", "party", light="party", music="party_soft",
  cast={"crumb1": C(x=700, y=G, s=0.8, f=1, pose="sing"), "crumb2": C(x=820, y=G, s=0.75, f=1, pose="sing"),
        "crumb3": C(x=600, y=G, s=0.7, f=1, pose="sing"), "lord": C(x=1150, y=G, f=-1),
        "marco": C(x=1450, y=G, f=-1, pose="hat"), "poppy": C(x=1650, y=G, f=-1, pose="hat"),
        "brocco": C(x=380, y=G, f=1, pose="hat")}, cam=W)
L("crumb1", "Happy Wednesday to you! Happy Wednesday to you!", emo="happy",
  crumb1=C(pose="sing"), crumb2=C(pose="sing"), crumb3=C(pose="sing"))
L("brocco", "It's not Wednesday.", emo="annoyed")
L("crumb2", "Happy Thursday to you?", emo="confused")
L("crumb3", "Happy Snake Day to you!", emo="happy")
A(0.5, sfx="door_seal", fx="door_glow_start", cam=W)
L("marco", "DOOR!", emo="shock", post=0.0, fx="golden")
A(0.25, fx="golden", t=0.1, marco=C(pose="freeze"), poppy=C(pose="freeze", rot=15), brocco=C(pose="freeze_hug"),
  lord=C(pose="freeze_awkward"), crumb1=C(pose="freeze"), crumb2=C(pose="freeze"), crumb3=C(pose="freeze"), cam=W)
A(1.0, fx="golden", hand=C(vis=True, x=2400, y=520), sfx="fridge_hum")
A(0.8, fx="golden", hand=C(x=1150, y=560, pose="grab"), cam=dict(zoom=1.3, x=1100, y=560))
A(1.0, fx="golden", hand=C(x=1500, y=460, pose="grab"), lord=C(x=1500, y=760), sfx="whoosh_soft")
A(1.0, fx="golden_note", lord=C(pose="freeze_note"), sfx="sticky_note", cam=dict(zoom=2.0, x=1500, y=500))
A(0.9, fx="golden", hand=C(x=2600, y=300, pose="grab"), cam=W)
A(0.4, fx="door_glow_end", sfx="door_close", hand=C(vis=False))
L("lord", "Leftover Night... tomorrow? They... they remembered me!", emo="touched", lord=C(pose="idle"),
  cam=dict(zoom=1.8, x=1500, y=620))
L("poppy", "Yay! Happy Remember-Day!", emo="excited")
L("marco", "Snack Patrol... does it again!", emo="proud", marco=C(pose="fistbump", x=1250), brocco=C(pose="fistbump", x=1050),
  poppy=C(pose="fistbump", x=1150), cam=W)
A(0.4, poppy=C(pose="pop", y=600), sfx="pop_big", fx="flash", pow="POP!")

# ================================================================ END
S("end", "end_card", light="bright", music="theme_soft",
  cast={"marco": C(x=660, y=1010, s=0.95, pose="wave"), "brocco": C(x=960, y=1010, s=0.95, pose="wave"),
        "poppy": C(x=1260, y=1010, s=0.95, pose="bounce")}, cam=W)
A(5.0, fx="end_text", cam=W)
