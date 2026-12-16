// OC Print Forge preflight, original parametric blank. Units: mm.
x=60.0; y=20.0; z=8.0; wall=2.4;
slots=4; slot_w=5.0; $fn=64;
difference() {
  cube([x,y,z]);
  for(i=[0:slots-1])
    translate([wall+i*(slot_w+wall), wall, wall])
      cube([slot_w, y-2*wall, z]);
}
