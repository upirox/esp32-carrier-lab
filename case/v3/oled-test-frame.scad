// Telaio di prova del display OLED SSD1306 0,96" (SPI, 7 pin) per la scatola v3.
// Tratto di parete frontale (2,4 mm) con lo scasso: sulla faccia interna una tasca grande quanto la scheda,
// profonda in modo che davanti al vetro resti solo una pelle sottile. Il vetro appoggia sulla pelle e
// arriva a oled_skin mm dalla faccia esterna. La finestra attraversa la pelle; i pin dell'header, che
// sporgono davanti alla scheda, hanno una scanalatura in piu'. Misure della scheda prese dalla placca del
// lettore d'impronte (modulo vero).
// Si stampa piatto, faccia esterna sul piatto, senza supporti.
// Quando la prova va bene, gli stessi valori passano in gen_case_v3.py.
//
// Guardando il pezzo sul piatto (dall'alto) vedi la faccia interna; "PIN" indica il lato dei pin.

$fn = 48;

wall    = 2.4;               // spessore della parete frontale della scatola
frame   = [36, 34];          // dimensioni del telaio (larghezza, altezza)

oled_w  = 25.2;  oled_h = 26;          // scheda
oled_clr = 0.3;                        // gioco per lato nella tasca
oled_glass_t = 1.7;                    // vetro + biadesivo, davanti alla scheda
oled_skin = 0.8;                       // pelle davanti al vetro (4 strati da 0,2): distanza vetro -> esterno
oled_win = [23, 12.5];                 // finestra (area attiva ~21,7 x 10,9)
oled_win_dz = 1.5;                     // centro finestra rispetto al centro scheda (+ = verso i pin)
oled_pin_dy = 0.3;                     // scheda 0,3 mm a destra della finestra, vista da fuori
oled_hx = 22;  oled_hz = 21.6;         // interasse dei fori della scheda
peg_d = 1.7;  peg_h = 2.5;             // pioli nei fori (sporgono oltre la scheda: fissali a caldo o con colla)
pins_w = 19;  pins_h = 3.2;            // scanalatura dei pin: 7 pin passo 2,54 + margine
pins_top = 2.2;                        // asse dei pin dal bordo superiore della scheda
pins_d  = 0.4;                         // profondita' oltre la tasca (resta 0,4 mm di pelle davanti ai pin)

pocket = wall - oled_skin;             // profondita' della tasca dalla faccia interna

// Coordinate: y verso i pin, x verso destra vista da DENTRO (dall'alto sul piatto).
// "A destra vista da fuori" = x negativo.
bx = -oled_pin_dy;          // centro scheda
by = -oled_win_dz;          // la finestra e' a y = 0, la scheda 1,5 mm piu' in basso

union() {
  difference() {
    translate([-frame[0]/2, by - frame[1]/2, 0]) cube([frame[0], frame[1], wall]);
    // tasca della scheda (scasso)
    translate([bx - oled_w/2 - oled_clr, by - oled_h/2 - oled_clr, oled_skin])
      cube([oled_w + 2*oled_clr, oled_h + 2*oled_clr, pocket + 0.01]);
    // finestra nella pelle, svasata a 45 gradi verso l'esterno
    hull() {
      translate([0, 0, -0.01]) linear_extrude(0.01)
        square([oled_win[0] + 2*oled_skin, oled_win[1] + 2*oled_skin], center = true);
      translate([0, 0, oled_skin]) linear_extrude(0.02) square(oled_win, center = true);
    }
    // scanalatura dei pin
    translate([bx - pins_w/2, by + oled_h/2 - pins_top - pins_h/2, oled_skin - pins_d])
      cube([pins_w, pins_h, pins_d + 0.02]);
    // scritta sul lato dei pin, incisa sulla faccia interna sopra la tasca
    translate([0, by + oled_h/2 + oled_clr + (frame[1] - oled_h)/4, wall - 0.5]) linear_extrude(1)
      text("PIN", size = 2.2, halign = "center", valign = "center");
  }
  // pioli: dal fondo della tasca attraverso i fori della scheda
  for (sx = [-1, 1], sy = [-1, 1])
    translate([bx + sx*oled_hx/2, by + sy*oled_hz/2, oled_skin - 0.01])
      cylinder(d = peg_d, h = oled_glass_t + 1.2 + peg_h, $fn = 16);
}
// sagoma di vetro e scheda (solo anteprima F5)
%translate([bx - oled_w/2, by - oled_h/2, oled_skin + oled_glass_t]) cube([oled_w, oled_h, 1.2]);
