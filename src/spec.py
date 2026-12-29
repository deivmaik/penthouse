"""Penthouse: the one set of dimensions. Metres. x east, y north (away from the glass), z up.
z = 0 is the finished floor of the lower level. The plans, the section, the areas and the 3D model all read this file."""

LEVEL = {"lower": 0.0, "upper": 3.60}
LOW_CEIL = 3.20            # clear height under the upper floor
ROOF_CEIL = 7.00           # clear height of the double height, and top of the upper rooms
SLAB, ROOF_T, BASE_T = 0.40, 0.45, 0.40
IN = (0.0, 0.0, 20.5, 12.4)            # inside faces of the envelope
EXT = 0.50                             # west, north and east walls
GL = 0.15                              # curtain wall zone, y -0.15..0
VOID = (0.0, 0.0, 10.0, 8.8)           # the double height
SW = (10.0, 10.3)                      # the walnut wall that carries the stair
P = 0.15                               # partitions
CLAD = 0.05                            # marble on the west wall
UPPER_CLEAR = ROOF_CEIL - LEVEL["upper"]

# id, name, polygon of the inside faces, label point, note
ROOMS = {
 "lower": [
  ("living",  "Living room",  [(0,0),(10,0),(10,12.4),(0,12.4)], "7.00 m high; 3.20 m under the gallery"),
  ("dining",  "Dining",       [(10.3,0),(15.2,0),(15.2,6.4),(10.3,6.4)], ""),
  ("kitchen", "Kitchen",      [(15.2,0),(20.5,0),(20.5,6.4),(15.2,6.4)], ""),
  ("hall",    "Entrance hall",[(10.3,6.55),(13.05,6.55),(13.05,12.4),(10.3,12.4)], ""),
  ("wc",      "Guest toilet", [(13.2,6.55),(15.4,6.55),(15.4,8.85),(13.2,8.85)], ""),
  ("pantry",  "Pantry",       [(15.55,6.55),(20.5,6.55),(20.5,8.85),(15.55,8.85)], ""),
  ("vest1",   "Lobby",        [(13.2,9.0),(15.2,9.0),(15.2,10.25),(13.2,10.25)], ""),
  ("lift1",   "Lift",         [(13.2,10.4),(15.2,10.4),(15.2,12.4),(13.2,12.4)], ""),
  ("esc1",    "Escape stair", [(15.35,9.0),(20.5,9.0),(20.5,12.4),(15.35,12.4)], ""),
 ],
 "upper": [
  ("study",   "Study",        [(0,8.8),(6.0,8.8),(6.0,12.4),(0,12.4)], ""),
  ("gallery", "Gallery",      [(6.0,8.8),(10,8.8),(10,12.4),(6.0,12.4)], ""),
  ("landing", "Landing",      [(10.3,6.55),(11.6,6.55),(11.6,9.0),(13.05,9.0),(13.05,12.4),(10.3,12.4)], ""),
  ("bedroom", "Main bedroom", [(10.3,0),(16.4,0),(16.4,6.4),(10.3,6.4)], ""),
  ("bath",    "Bathroom",     [(16.55,0),(20.5,0),(20.5,6.4),(16.55,6.4)], ""),
  ("dressing","Dressing room",[(11.75,6.55),(20.5,6.55),(20.5,8.85),(11.75,8.85)], ""),
  ("vest2",   "Lobby",        [(13.2,9.0),(15.2,9.0),(15.2,10.25),(13.2,10.25)], ""),
  ("lift2",   "Lift",         [(13.2,10.4),(15.2,10.4),(15.2,12.4),(13.2,12.4)], ""),
  ("esc2",    "Escape stair", [(15.35,9.0),(20.5,9.0),(20.5,12.4),(15.35,12.4)], ""),
 ]}

# Walls as solid boxes in plan (x0,y0,x1,y1). Openings are cut from them below.
WALLS = {
 "lower": [
  ("w_west",-EXT,-GL,0,12.4+EXT), ("w_north",0,12.4,20.5,12.4+EXT), ("w_east",20.5,-GL,20.5+EXT,12.4+EXT),
  ("w_stair",10.0,0,10.3,12.4),
  ("p_south",10.3,6.4,20.5,6.55), ("p_hall",13.05,6.55,13.2,12.4), ("p_wc",15.4,6.55,15.55,8.85),
  ("p_core",13.2,8.85,20.5,9.0), ("p_lift",13.2,10.25,15.2,10.4), ("p_esc",15.2,9.0,15.35,12.4)],
 "upper": [
  ("w_west",-EXT,-GL,0,12.4+EXT), ("w_north",0,12.4,20.5,12.4+EXT), ("w_east",20.5,-GL,20.5+EXT,12.4+EXT),
  ("w_stair",10.0,0,10.3,12.4),
  ("p_south",10.3,6.4,20.5,6.55), ("p_bath",16.4,0,16.55,6.4), ("p_dress",11.6,6.55,11.75,8.85),
  ("p_core",11.6,8.85,20.5,9.0), ("p_hall",13.05,9.0,13.2,12.4), ("p_lift",13.2,10.25,15.2,10.4), ("p_esc",15.2,9.0,15.35,12.4)],
}
# id, floor, wall, from, to (along the wall), z0, z1 above that floor, kind, swing
# swing for hinged doors: (hinge end 'a' or 'b' of the from-to range, side '+' or '-' across the wall)
OPENINGS = [
 ("o_enfilade","lower","w_stair",0.5,2.7,0,2.6,"open",None),
 ("o_hall","lower","w_stair",9.6,11.8,0,2.6,"open",None),
 ("o_dining","lower","p_south",10.9,12.5,0,2.6,"open",None),
 ("d_pantry","lower","p_south",17.6,18.5,0,2.4,"slide",None),
 ("d_wc","lower","p_hall",7.25,8.10,0,2.4,"door",("a","+")),
 ("d_vest1","lower","p_hall",9.20,10.10,0,2.4,"door",("b","+")),
 ("d_lift1","lower","p_hall",10.90,11.90,0,2.4,"lift",None),
 ("d_esc1","lower","p_esc",9.20,10.10,0,2.4,"door",("a","+")),
 ("win_living_w","lower","w_west",9.5,11.7,0.45,2.8,"window",None),
 ("win_kitchen_e","lower","w_east",0.8,5.4,1.05,2.8,"window",None),
 ("o_landing","upper","w_stair",9.5,10.9,0,2.6,"open",None),
 ("d_bed","upper","p_south",10.50,11.40,0,2.6,"door",("b","-")),
 ("d_dress_bed","upper","p_south",14.90,15.80,0,2.6,"slide",None),
 ("d_bath","upper","p_south",17.00,17.90,0,2.6,"slide",None),
 ("d_dress","upper","p_dress",7.25,8.15,0,2.6,"slide",None),
 ("d_vest2","upper","p_hall",9.20,10.10,0,2.4,"door",("b","+")),
 ("d_lift2","upper","p_hall",10.90,11.90,0,2.4,"lift",None),
 ("d_esc2","upper","p_esc",9.20,10.10,0,2.4,"door",("a","+")),
 ("win_study_w","upper","w_west",9.5,11.7,0.45,2.8,"window",None),
 ("win_bath_e","upper","w_east",0.8,2.8,0.45,2.8,"window",None),
 ("win_dress_e","upper","w_east",7.2,8.2,0.45,2.8,"window",None),
]
# The glass: mullion centre lines. Living is one sheet of glazing 7 m high.
MULLIONS_LIVING = [0.0,2.5,5.0,7.5,10.0]
TRANSOM_LIVING = 3.60
MULLIONS_EAST_LOWER = [10.3,12.75,15.2,17.85,20.5]
MULLIONS_EAST_UPPER = [10.3,13.35,16.4,18.45,20.5]

# The floating stair: straight, along the walnut wall, rising north to the gallery
RISERS = 20; RISE = LEVEL["upper"]/RISERS; GOING = 0.28; TREAD = 0.31; TREAD_T = 0.08
STAIR_X = (8.8, 10.0)
STAIR_Y0 = VOID[3] - (RISERS-1)*GOING      # 3.48
GUARD_H = 1.10
# Fireplace in the marble wall
FIRE = dict(y0=4.2, y1=6.2, z0=0.55, z1=1.20, depth=0.38)
HEARTH = dict(y0=2.6, y1=7.8, z0=0.22, z1=0.38, depth=0.48)

# Furniture: id, floor, label, centre, size (dx, dy) in plan, top height
FURN = {
 "sofa":      ("lower",(5.55,5.20),(1.10,4.20),0.70),
 "table_a":   ("lower",(3.35,4.70),(1.00,1.30),0.34),
 "table_b":   ("lower",(3.35,5.95),(0.80,0.95),0.27),
 "chair_1":   ("lower",(2.05,2.10),(0.84,0.86),0.72),
 "chair_2":   ("lower",(3.65,1.95),(0.84,0.86),0.72),
 "side_1":    ("lower",(2.85,1.85),(0.40,0.40),0.48),
 "rug":       ("lower",(3.65,4.65),(5.10,6.00),0.02),
 "piano":     ("lower",(6.95,1.70),(2.10,1.50),1.02),
 "stool_p":   ("lower",(8.42,1.70),(0.36,0.80),0.48),
 "dining_t":  ("lower",(12.75,3.10),(1.10,3.00),0.75),
 "island":    ("lower",(17.55,3.00),(1.10,3.20),0.92),
 "desk":      ("upper",(3.00,10.05),(2.20,0.85),0.74),
 "bed":       ("upper",(11.52,3.30),(2.18,2.00),0.58),
 "tub":       ("upper",(18.55,1.35),(1.90,0.95),0.58),
}
CHANDELIER = dict(x=4.2, y=5.0, z0=3.00, z1=5.25)

def area(poly):
    return abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(poly,poly[1:]+poly[:1])))/2

if __name__ == "__main__":
    for f,rs in ROOMS.items():
        t=0
        for r in rs:
            a=area(r[2]); t+=a; print(f"{f:6} {r[1]:14} {a:7.2f}")
        print(f, "net", round(t,2), "(void", round(area([(0,0),(10,0),(10,8.8),(0,8.8)]),2),")")
    print("stair start y", STAIR_Y0, "rise", RISE, "pitch 2R+G", 2*RISE+GOING)
