// Campione di prova: sedi a coda di rondine per breadboard
// Stampa in piedi come nella scatola (sedi verticali, aperte in alto e in basso).
// Campione 2 (dopo la prova: migliore A0 = gioco 0, ma serviva 0,5 mm piu' profonda e ballava ancora).
// Lato A = profondita' sede 1,75 mm, lato B = 1,6 mm.
// Numeri incisi sopra: gioco per lato in centesimi di mm, ora negativo (0, -5, -10, -15) = sede piu' stretta della linguetta.
// La sede ora segue il profilo della linguetta (3,5 mm alla bocca, si allarga verso 3,9 mm),
// invece di essere piu' profonda e larga della linguetta come nella versione attuale.

dt_root  = 3.5;    // linguetta: larghezza alla base (verso la breadboard)
dt_tip   = 3.9;    // linguetta: larghezza in punta
dt_depth = 1.5;    // linguetta: sporgenza

clrs    = [0, -0.05, -0.10, -0.15]; // gioco per lato sulla larghezza (negativo = interferenza)
depth_a = 1.75;                    // lato A
depth_b = 1.6;                     // lato B

L = 54;  T = 7;  Hh = 9;           // barretta (altezza = guide della scatola)
x_first = 9;  pitch = 12;
$fn = 32;

// sezione della sede: bocca sulla faccia (y=0), profondita' verso l'interno (y>0)
module slot2d(depth, clr) {
  m = dt_root + 2*clr;                                        // bocca
  t = dt_root + (dt_tip - dt_root) * depth / dt_depth + 2*clr; // fondo
  polygon([[-m/2, -0.01], [m/2, -0.01], [t/2, depth], [-t/2, depth]]);
}

difference() {
  cube([L, T, Hh]);
  for (i = [0 : len(clrs)-1]) {
    x = x_first + i*pitch;
    // lato A (faccia anteriore)
    translate([x, 0, -1]) linear_extrude(Hh+2) slot2d(depth_a, clrs[i]);
    // lato B (faccia posteriore)
    translate([x, T, -1]) mirror([0,1,0]) linear_extrude(Hh+2) slot2d(depth_b, clrs[i]);
    // etichetta gioco
    translate([x, T/2, Hh-0.5]) linear_extrude(1)
      text(str(round(clrs[i]*100)), size=2.4, halign="center", valign="center", font="Liberation Sans:style=Bold");
  }
  // lettere dei lati
  translate([3, 1.6, Hh-0.5]) linear_extrude(1)
    text("A", size=2.4, halign="center", valign="center", font="Liberation Sans:style=Bold");
  translate([3, T-1.6, Hh-0.5]) linear_extrude(1)
    text("B", size=2.4, halign="center", valign="center", font="Liberation Sans:style=Bold");
}
