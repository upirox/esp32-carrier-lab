// Telaio di prova del display OLED SSD1306 0,96" (SPI, 7 pin) per la scatola v3.
// Riproduce il tratto di parete frontale della v3: stessa finestra, stesse colonnine, stesso spessore (2,4 mm).
// Si stampa piatto, con la faccia esterna sul piatto (nessun supporto), in pochi minuti.
// Le misure sono le stesse di gen_case_v3.py: se qui correggi qualcosa, riporta il valore anche li'.
//
// Orientamento: guardando il pezzo come sta sul piatto (dall'alto) vedi la faccia interna;
// la scritta "PIN" indica il lato dei pin. Visto da fuori (da sotto) e' come sulla scatola.

$fn = 48;

wall    = 2.4;               // spessore della parete frontale della scatola
frame   = [36, 34];          // dimensioni del telaio (larghezza, altezza)

oled_w  = 25.2;  oled_h = 26;          // scheda
oled_win = [23, 12.5];                 // finestra sulla faccia interna
oled_win_bev = 1;                      // svasatura: +1 mm per lato sulla faccia esterna
oled_win_dz = 1.5;                     // centro finestra rispetto al centro scheda (+ = verso i pin)
oled_pin_dy = 0.3;                     // scheda 0,3 mm a destra della finestra, vista da fuori
oled_glass_t = 1.7;                    // altezza delle colonnine = spessore del vetro
oled_hx = 22;  oled_hz = 21.6;         // interasse dei fori della scheda
peg_d = 1.7;  peg_h = 3.5;  oled_post_d = 4;

// Coordinate: y verso i pin, x verso destra vista da DENTRO (dall'alto sul piatto).
// "A destra vista da fuori" = x negativo.
bx = -oled_pin_dy;          // centro scheda
by = -oled_win_dz;          // la finestra e' a y = 0, la scheda 1,5 mm piu' in basso

difference() {
  translate([-frame[0]/2, by - frame[1]/2, 0]) cube([frame[0], frame[1], wall]);
  // finestra svasata: larga sulla faccia esterna (z = 0), stretta sulla faccia interna
  hull() {
    translate([0, 0, -0.01]) linear_extrude(0.01)
      square([oled_win[0] + 2*oled_win_bev, oled_win[1] + 2*oled_win_bev], center = true);
    translate([0, 0, wall]) linear_extrude(0.02) square(oled_win, center = true);
  }
  // scritta sul lato dei pin, incisa sulla faccia interna
  translate([0, by + frame[1]/2 - 3.2, wall - 0.5]) linear_extrude(1)
    text("PIN", size = 3, halign = "center", valign = "center");
}
// colonnine con piolo
for (sx = [-1, 1], sy = [-1, 1])
  translate([bx + sx*oled_hx/2, by + sy*oled_hz/2, wall - 0.01]) {
    cylinder(d = oled_post_d, h = oled_glass_t + 0.01);
    cylinder(d = peg_d, h = oled_glass_t + peg_h, $fn = 16);
  }
// sagoma della scheda (solo anteprima F5)
%translate([bx - oled_w/2, by - oled_h/2, wall + oled_glass_t]) cube([oled_w, oled_h, 1.2]);
