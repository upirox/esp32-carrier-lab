"""Generate the OpenSCAD case for the ESP32-C6 lab carrier (coordinates taken from the KiCad board)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'pcb', 'generatori'))
import logo

pts = logo.polygons(24.0)
logo_scad = 'logo_polys = [\n' + ',\n'.join(
    '  [' + ','.join('[%.3f,%.3f]' % (x, -y) for x, y in p) + ']' for p in pts) + '\n];\n'

scad = r'''// =====================================================================
//  ESP32-C6 LAB CARRIER v1.2 - scatola v3 senza UPS (OpenSCAD)
//  Coordinate X/Y prese dal PCB KiCad: origine = angolo in alto a sinistra
//  della scheda, X verso destra, Y KiCad verso il basso (qui ky).
//  Variante della v2 per le carrier senza UPS (JP1 chiuso): niente culle 18650, presa C8 sulla
//  parete destra, niente pretranciati tondi a sinistra, coperchio senza fissaggio della breadboard
//  (si incolla con il suo adesivo). Lunghezza invariata: nel coperchio sta la breadboard 165 x 90.
//  Nella vista d'uso (presa a destra, ESP a sinistra, antenna in alto)
//  X KiCad punta verso il basso e Y KiCad verso sinistra.
//  Parti: "base", "lid" (coperchio-vassoio), "cover" (copertura fissa 230 V),
//         "leg" (gamba ribaltabile del coperchio, stampane 2),
//         "oled_test" (tratto di parete con lo scasso del display, per provare il modulo),
//         "all" (chiusa), "open" (coperchio aperto con breadboard)
//  Esporta ogni parte: imposta part, F6, File > Export > STL.
// =====================================================================
part = "all";           // "base" | "lid" | "cover" | "leg" | "oled_test" | "all" | "open"
$fn = 48;

// ---------- PCB ----------
pcb_w = 92;  pcb_h = 122.5;  pcb_t = 1.6;
hole_dy = 0.5;     // correzione misurata: interasse sul lato lungo 115,5 mm
pcb_holes = [[4,4-hole_dy],[88,4-hole_dy],[4,118.5+hole_dy],[88,118.5+hole_dy]];

// ---------- scatola ----------
wall    = 2.4;     // spessore pareti
floor_t = 2.4;     // spessore fondo
standoff = 6;      // distanza fondo-PCB
above   = 28;      // pareti base sopra il PCB (il vassoio del coperchio aggiunge rim_h)
gap_l   = 18;      // lato antenna (cerniera): antenna DevKit sporge 6,4 mm; +10 mm per le pieghe dei fili 230 V
gap_r   = 1;       // lato morsetti: interruttore e morsetti sul bordo
gap_bot = 12;      // lato DevKit: piega cavi morsetti J9 (lunghezza come la v2: breadboard 165 nel coperchio)
pcb_gap = 5.5;     // PCB -> parete di separazione
bay_wall = 2;
bay_in  = 47;      // vano a destra (ex vano batteria): lunghezza invariata per la breadboard 165 x 90 nel coperchio
fit     = 0.3;
// viti M2
m2_hole = 2.4;  m2_head = 4.2;  nut_af = 4.4;  nut_h = 2.0;
// inserto filettato M2 in ottone, a caldo, in cima alle colonnine di chiusura
// (tipo M2 x 4, diametro 3,6 -> foro 3,2; per altri inserti cambiare qui)
ins2_d = 3.2;  ins2_l = 4;
lug_s   = 10;      // lato delle colonnine di chiusura
m2_tap  = 1.8;     // M2 autofilettante (copertura 230 V)
self_tap = 2.6;    // distanziali PCB: M3 autofilettante

// presa IEC C8 a flangia con 2 viti, lato lungo in verticale
inlet_kx = 6;  inlet_z = 20;
inlet_body = [12, 20.5];  inlet_clr = 0.4;
inlet_flange = [14, 34];  inlet_pitch = 27;
inlet_depth = 16;  inlet_pad = 3;
part_kx = 13;      // parete divisoria vano presa / vano libero
sep_x1  = 84;      // fine della parete di separazione 230 V (copertura fino a 80)
// interruttore SW1
sw_axis_h = 7;  sw_ky = 71.3;  sw_d = 7;
// display OLED SSD1306 0,96" 128 x 64 (SPI, 7 pin) sulla parete frontale (lato SW1), nel vano libero.
// Stesse misure del telaio di prova oled-test-frame.scad (verificato sul modulo vero): sulla faccia interna
// uno scasso grande quanto la scheda lascia davanti al vetro solo una pelle sottile, cosi' il vetro arriva a
// oled_skin mm dalla faccia esterna; la finestra attraversa la pelle, svasata a 45 gradi; i pin dell'header
// hanno una scanalatura in piu'; i pioli entrano nei fori della scheda (fissali a caldo o con colla). Pin in alto.
oled_w  = 25.2;  oled_h = 26;            // scheda: larghezza (lungo la parete) e altezza
oled_clr = 0.3;                          // gioco per lato nello scasso
oled_glass_t = 1.7;                      // vetro + biadesivo, davanti alla scheda
oled_skin = 0.8;                         // pelle davanti al vetro (4 strati da 0,2)
oled_win = [23, 12.5];                   // finestra (area attiva ~21,7 x 10,9)
oled_win_dz = 1.5;                       // centro finestra rispetto al centro scheda (+ = verso i pin)
oled_pin_dy = 0.3;                       // scheda 0,3 mm a destra della finestra, vista da fuori
oled_hx = 22;  oled_hz = 21.6;           // interasse dei fori della scheda
peg_d   = 1.7;  peg_h = 2.5;             // pioli: sporgono di peg_h oltre la scheda
oled_pins = [19, 3.2];                   // scanalatura dei pin: 7 pin passo 2,54 + margine, altezza
oled_pins_top = 2.2;                     // asse dei pin dal bordo superiore della scheda
oled_pins_d = 0;                         // profondita' oltre lo scasso: 0 nella scatola. La parete si stampa in
                                         // verticale, e 0,4 mm di pelle sono meno di un perimetro: il slicer
                                         // la scarta e la scanalatura diventa una feritoia passante. (Nel telaio
                                         // di prova, stampato piatto, 0,4 mm sono 2 strati e reggono.)
                                         // Con 0 i pin hanno lo spazio del vetro (1,7 mm): accorciali a ~1,5 mm.
oled_z  = 19;                            // centro della scheda in altezza (da z 6 a z 32, pin in alto)

// ---------- coperchio-vassoio ----------
lid_t  = 3;        // piano del coperchio
rim_h  = 11;       // bordo del vassoio: breadboard (8,5-9 mm) + battuta superiore
rim_t  = 3.4;      // spessore bordo (sedi a coda di rondine profonde 1,6)
lip_h  = 3;  lip_t = 1.6;     // labbro di centraggio, solo sui lati corti
// cerniera: perno in filamento 1,75 mm
hinge_off = 4;     // asse fuori dalla parete esterna
hinge_r   = 3.5;   // raggio nocche
pin_d     = 2.0;   // foro perno
hinge_n   = 9;     // segmenti (dispari: base agli estremi)
hinge_gap = 0.4;

// inserto a caldo M3 per i perni delle gambe (tipo M3 x 6, diametro esterno 5 -> foro 4,2)
ins_d = 4.2;  ins_l = 6;

// ---------- copertura fissa zona 230 V ----------
cov_z  = 32.5 - 0;            // sotto: alimentatore alto 21,5 mm sul PCB (top 31,5)
cov_t  = 2.2;
cov_x1 = 80;                  // fino a fine alimentatore
cov_y1 = 30.6;                // oltre la fresatura di isolamento
cov_skirt_x1 = 41;            // bordino verticale lungo la fresatura

// ---------- derivati (coordinate KiCad, interno) ----------
bw0 = -pcb_gap;  bw1 = bw0 - bay_wall;          // parete vano: lato PCB / lato batteria
x0 = -gap_l;  x1 = pcb_w + gap_r;  y0 = bw1 - bay_in;  y1 = pcb_h + gap_bot;
pcb_z = floor_t + standoff;  top_z = pcb_z + pcb_t;
H  = top_z + above;           // altezza pareti base
Ht = H + rim_h;               // sotto il piano del coperchio
xa = x0 - wall - hinge_off;   // asse cerniera (x), z = H
L  = (y1+wall) - (y0-wall);   // lunghezza cerniera
seg = (L - (hinge_n-1)*hinge_gap) / hinge_n;
// viti di chiusura sul lato morsetti (orecchie esterne)
lugs = [y0+6, y1-6];
lug_x = x1 + wall + lug_s/2;
// colonnine copertura 230 V
cov_posts = [[x0+2.8, y0+2.8, 6], [x0+2.8, 24, 6], [40, bw0+2.3, 5], [72, bw0+2.3, 5]];
tray_y0 = y0 - wall + rim_t;  tray_y1 = y1 + wall - rim_t;  tc = (tray_y0 + tray_y1)/2;
rim_in  = x0 - wall + rim_t;            // faccia interna del bordo lato cerniera
// vassoio libero: breadboard 165 x 90 incollata con il suo adesivo
// display OLED: centro lungo la parete frontale, nel vano libero, 0,5 mm dalla colonnina di chiusura
oled_ky = (y0 + bw1) / 2 + 2;            // centro della finestra lungo la parete, nel vano libero
oled_bky = oled_ky - oled_pin_dy;
oled_xf = x1 + wall - oled_skin;         // fondo dello scasso (il vetro appoggia qui)        // centro della scheda (a destra vista da fuori = verso ky minori)
function hz(h) = Ht - h;

module kbox(xa_, xb, ya, yb, z0, h) translate([xa_, -yb, z0]) cube([xb-xa_, yb-ya, h]);
module kcyl(x, y, z0, h, d) translate([x, -y, z0]) cylinder(h=h, d=d);
module wallhole_x(xw, ky, z, d) translate([xw-1, -ky, z]) rotate([0,90,0]) cylinder(h=wall+2, d=d);
// profilo 2D (rx = x - xa, rz = z - H) estruso lungo ky da ky0 per len
module hext(ky0, len) translate([xa, -ky0, H]) rotate([90,0,0]) linear_extrude(len) children();

// =================== BASE ===================
module base() {
  union() {
  difference() {
    union() {
      difference() {
        kbox(x0-wall, x1+wall, y0-wall, y1+wall, 0, H);
        kbox(x0, x1, y0, y1, floor_t, H);
      }
      for (h = pcb_holes) kcyl(h[0], h[1], 0, pcb_z, 7);
      // parete di separazione della zona 230 V (sotto la copertura) + divisoria del vano presa.
      // Oltre la copertura la parete finisce: il vano a destra resta libero e aperto verso la PCB.
      kbox(x0, sep_x1, bw1, bw0, 0, H);
      kbox(part_kx, part_kx+2, y0, bw1+0.5, 0, H);
      // rinforzi interni viti presa C8
      for (dz = [-inlet_pitch/2, inlet_pitch/2])
        let(za = (inlet_z+dz-4 < floor_t+1) ? 0 : inlet_z+dz-4) kbox(inlet_kx-4, inlet_kx+4, y0-0.5, y0+inlet_pad, za, inlet_z+dz+4-za);
      // colonnine della copertura 230 V
      for (p = cov_posts) kcyl(p[0], p[1], 0, cov_z, p[2]);
      // orecchie esterne per le viti di chiusura (lato morsetti)
      for (ky = lugs) {
        kbox(x1+wall-0.5, x1+wall+lug_s, ky-lug_s/2, ky+lug_s/2, 0, H);
        kbox(x1+wall+0.3, x1+wall+lug_s, ky-lug_s/2, ky+lug_s/2, H-1, rim_h+1);   // 0,3 mm dal bordo del vassoio
      }
      // cerniera: nocche della base, ciascuna con la sua battuta (fermo a 180 gradi).
      // La battuta c'e' solo sotto le nocche della base: in corrispondenza delle nocche
      // del coperchio deve restare libero lo spazio per il loro raccordo a 45 gradi.
      for (i = [0:2:hinge_n-1]) hext(y0-wall + i*(seg+hinge_gap), seg) {
        circle(r=hinge_r);
        translate([-3, -4.5]) square([7.5, 4.5]);
        polygon([[-4,-4],[4.5,-4],[4.5,-18.5],[-4,-10]]);
      }
    }
    // perno cerniera
    hext(y0-wall-1, L+2) circle(d=pin_d);
    // fori distanziali PCB, colonnine copertura, viti di chiusura
    for (h = pcb_holes) kcyl(h[0], h[1], floor_t, pcb_z, self_tap);
    for (p = cov_posts) kcyl(p[0], p[1], cov_z-10, 11, m2_tap);
    for (ky = lugs) {
      kcyl(lug_x, ky, Ht-14, 15, m2_hole);
      // foro per l'inserto M2 a caldo, dalla cima della colonnina
      kcyl(lug_x, ky, Ht-ins2_l-1, ins2_l+2, ins2_d);
    }
    // parete vano abbassata nel tratto rete: ci appoggia la copertura 230 V
    kbox(x0, part_kx, bw1-0.01, bw0+0.01, cov_z, H);
    // passaggio fili presa -> J1
    kbox(-7, -1, bw1-1, bw0+1, top_z+1, 12);
    // presa IEC C8
    translate([inlet_kx, -(y0-wall)+1, inlet_z]) rotate([90,0,0]) linear_extrude(wall+inlet_pad+2) c8_cutout();
    for (dz = [-inlet_pitch/2, inlet_pitch/2]) {
      translate([inlet_kx, -(y0-wall)+1, inlet_z+dz]) rotate([90,0,0]) cylinder(h=wall+inlet_pad+2, d=m2_hole);
      translate([inlet_kx, -(y0+inlet_pad)-0.01, inlet_z+dz]) rotate([-90,0,0]) rotate([0,0,30])
        cylinder(h=nut_h, d=nut_af/cos(30), $fn=6);
    }
    // display OLED: scasso della scheda, finestra svasata nella pelle, scanalatura dei pin
    kbox(x1-1, oled_xf, oled_bky-oled_w/2-oled_clr, oled_bky+oled_w/2+oled_clr,
         oled_z-oled_h/2-oled_clr, oled_h+2*oled_clr);
    hull() {
      kbox(oled_xf-0.01, oled_xf, oled_ky-oled_win[0]/2, oled_ky+oled_win[0]/2,
           oled_z+oled_win_dz-oled_win[1]/2, oled_win[1]);
      kbox(x1+wall, x1+wall+0.01, oled_ky-oled_win[0]/2-oled_skin, oled_ky+oled_win[0]/2+oled_skin,
           oled_z+oled_win_dz-oled_win[1]/2-oled_skin, oled_win[1]+2*oled_skin);
    }
    if (oled_pins_d > 0)
      kbox(oled_xf-0.01, oled_xf+oled_pins_d, oled_bky-oled_pins[0]/2, oled_bky+oled_pins[0]/2,
           oled_z+oled_h/2-oled_pins_top-oled_pins[1]/2, oled_pins[1]);
    // lato morsetti: interruttore, morsetti J5 e J3
    hull() for (dz = [-1.5, 1.5]) wallhole_x(x1, sw_ky, top_z+sw_axis_h+dz, sw_d);
    kbox(x1-1, x1+wall+1, 39.5, 64,  top_z+1, 8);
    kbox(x1-1, x1+wall+1, 76, 98.5, top_z+1, 8);
    // lato DevKit: morsetti J9
    kbox(6, 63, y1-1, y1+wall+1, top_z+1, 8);
    // piedini e asole a parete
    for (x = [x0-wall+9, x1+wall-9]) for (y = [y0-wall+9, y1+wall-9]) kcyl(x, y, -1, 1.8, 10.5);
    for (y = [55, 95]) keyhole(46, y);
  }
  // display OLED: pioli dal fondo dello scasso attraverso i fori della scheda (aggiunti dopo i tagli)
  for (dy = [-oled_hx/2, oled_hx/2]) for (dz = [-oled_hz/2, oled_hz/2])
    translate([oled_xf+0.01, -(oled_bky+dy), oled_z+dz]) rotate([0,-90,0])
      cylinder(h=oled_glass_t+1.2+peg_h, d=peg_d, $fn=16);
  }
}
module c8_cutout() square([inlet_body[0]+inlet_clr, inlet_body[1]+inlet_clr], center=true);
module keyhole(x, y) {
  kcyl(x, y, -1, floor_t+2, 8.5);
  hull() { kcyl(x, y, -1, floor_t+2, 4.2); kcyl(x, y-9, -1, floor_t+2, 4.2); }
}

// =================== COPERCHIO-VASSOIO ===================
// Chiuso: il bordo poggia sulle pareti. Aperto (ruotato di 180 gradi sulla cerniera):
// e' un vassoio appoggiato alla battuta, con il fondo libero per incollare la breadboard.
module lid() {
  difference() {
    union() {
      kbox(x0-wall, x1+wall, y0-wall, y1+wall, Ht, lid_t);
      difference() {
        kbox(x0-wall, x1+wall, y0-wall, y1+wall, H, rim_h+0.5);
        kbox(x0-wall+rim_t, x1+wall-rim_t, tray_y0, tray_y1, H-1, rim_h+1);
      }
      // orecchie sopra le viti di chiusura
      for (ky = lugs) kbox(x1+wall-0.5, x1+wall+lug_s, ky-lug_s/2, ky+lug_s/2, Ht, lid_t);
      // labbri di centraggio sui lati corti
      difference() {
        union() {
          kbox(x0+fit, x1-fit, y0+fit, y0+fit+lip_t, H-lip_h, lip_h+0.5);
          kbox(x0+fit, x1-fit, y1-fit-lip_t, y1-fit, H-lip_h, lip_h+0.5);
        }
        kbox(inlet_kx-5, inlet_kx+5, y0-1, y0+inlet_pad+1, H-lip_h-1, lip_h+1);   // rinforzo C8
        kbox(part_kx-0.3, part_kx+2.3, y0-1, y0+3, H-lip_h-1, lip_h+1);          // divisoria
      }
      // gambe ribaltabili: rinforzo interno per l'inserto del perno e fermo sulla faccia esterna
      for (ky = lg_ky) {
        kbox(x1+wall-rim_t-6, x1+wall-rim_t+0.5, ky-6, ky+6, H, rim_h+0.5);
        kbox(x1+wall-0.5, x1+wall+lg_t, ky-lg_w/2-4, ky-lg_w/2-0.3, H+1, Ht+lid_t-H-1);
      }
      // nocche del coperchio
      // nocche del coperchio a goccia: il raccordo a 45 gradi verso il bordo le rende
      // stampabili senza supporti (coperchio stampato con il piano sul piatto).
      // Il raccordo e' tagliato all'altezza della battuta (rz = 0): sotto resta solo
      // il cilindro della nocca, cosi' il coperchio appoggia sulle pareti della base.
      for (i = [1:2:hinge_n-1]) hext(y0-wall + i*(seg+hinge_gap), seg) {
        circle(r=hinge_r);
        intersection() {
          hull() {
            circle(r=hinge_r);
            translate([hinge_off, 0]) square([rim_t, hinge_off + hinge_r*sqrt(2)]);
          }
          translate([-hinge_r-1, 0]) square([hinge_r+1+hinge_off+rim_t+1, hinge_off+hinge_r*sqrt(2)+1]);
        }
      }
    }
    hext(y0-wall-1, L+2) circle(d=pin_d);
    // viti di chiusura
    for (ky = lugs) { kcyl(lug_x, ky, Ht-1, lid_t+2, m2_hole); kcyl(lug_x, ky, Ht+lid_t-1.2, 2, m2_head); }
    // fori per gli inserti M3 dei perni delle gambe, dalla faccia esterna del bordo libero
    for (ky = lg_ky) translate([x1+wall+1, -ky, lg_zp]) rotate([0,-90,0]) cylinder(h=ins_l+2, d=ins_d);
    // feritoie sopra l'alimentatore
    for (x = [42:4:74]) kbox(x, x+1.6, 6, 24, Ht-1, lid_t+2);
    // incisioni
    translate([17, -12, Ht+lid_t-0.6]) linear_extrude(1) text("230 V ~", size=6, halign="center", valign="center");
    translate([60, -100, Ht+lid_t-0.6]) linear_extrude(1) for (p = logo_polys) polygon(p);
  }
}

// =================== COPERTURA FISSA ZONA 230 V ===================
// Resta montata quando il coperchio e' aperto: copre presa, morsetto J1, fusibili,
// varistore, X2 e alimentatore. Si toglie (4 viti M2) solo per cablare.
module cover() {
  difference() {
    union() {
      translate([0, 0, cov_z]) linear_extrude(cov_t) polygon([
        [x0+fit, -(y0+fit)], [part_kx-fit, -(y0+fit)], [part_kx-fit, -(bw0+fit)],
        [cov_x1, -(bw0+fit)], [cov_x1, -cov_y1], [x0+fit, -cov_y1]]);
      // bordino lungo la fresatura: sopra il PCB fino a 1 mm dalla scheda, nel vano laterale fino al fondo
      kbox(-0.5, cov_skirt_x1, cov_y1-1.2, cov_y1, top_z+1, cov_z-top_z+0.5);
      kbox(x0+fit, -0.3, cov_y1-1.2, cov_y1, floor_t+0.3, cov_z-floor_t+0.2);
    }
    for (p = cov_posts) { kcyl(p[0], p[1], cov_z-1, cov_t+2, m2_hole); kcyl(p[0], p[1], cov_z+cov_t-1.4, 2, m2_head); }
    kbox(inlet_kx-5, inlet_kx+5, y0-1, y0+inlet_pad+0.5, cov_z-1, cov_t+2);   // rinforzo vite C8
    for (x = [42:4:74]) kbox(x, x+1.6, 6, 24, cov_z-1, cov_t+2);
    translate([17, -12, cov_z+cov_t-0.6]) linear_extrude(1) text("230 V ~", size=6, halign="center", valign="center");
  }
}

// =================== GAMBE RIBALTABILI DEL COPERCHIO ===================
// Due gambe piatte imperniate sulla faccia esterna del bordo libero del coperchio, con una vite M3
// in un inserto a caldo. Chiuse stanno coricate lungo il bordo; con il coperchio aperto si girano
// di 90 gradi verso il tavolo e si appoggiano a un fermo. Il peso passa dal perno alla gamba,
// che lavora di punta; la testa tonda attorno al perno non urta il fermo mentre gira.
// Coordinate del coperchio chiuso: a coperchio aperto il tavolo corrisponde a z = 2*H.
lg_w   = 10;  lg_t = 4;                    // larghezza e spessore della gamba
lg_zp  = H + 7;                            // perno sulla faccia esterna del bordo (tra H e Ht+lid_t)
lg_len = 2*H - lg_zp;                      // dal perno al tavolo (se usi piedini in gomma, aggiungili)
lg_ky  = [-20, 75];                        // lontano dalle colonnine di chiusura
module leg2d() difference() {
  union() { circle(d=lg_w); translate([0, -lg_w/2]) square([lg_len, lg_w]); }
  circle(d=3.4);
}
module leg() linear_extrude(lg_t) leg2d();   // da stampare in piano
// posizione: aperta (verso il tavolo) o chiusa (coricata lungo il bordo)
module leg_on_lid(ky, deployed)
  translate([x1+wall+0.3, -ky, lg_zp])
    multmatrix(deployed ? [[0,0,1,0],[0,-1,0,0],[1,0,0,0],[0,0,0,1]]
                         : [[0,0,1,0],[-1,0,0,0],[0,-1,0,0],[0,0,0,1]]) leg();

// =================== ingombri (solo anteprima) ===================
module ghost() {
  color("green", 0.5) translate([0,-pcb_h,pcb_z]) cube([pcb_w, pcb_h, pcb_t]);
  color("gray", 0.6)  kbox(33.4, 79.1, 2, 27.7, top_z, 21.5);        // IRM-10
  color("blue", 0.5)  kbox(1.5, 53.3, 81.3, 106.7, top_z+8.5, 1.6);   // DevKit C6
  color("blue", 0.3)  kbox(-6.4, 1.5, 83.2, 104.8, top_z+8.5, 3);     // antenna
  color("navy", 0.6)  kbox(oled_xf-oled_glass_t-1.2, oled_xf-oled_glass_t, oled_bky-oled_w/2, oled_bky+oled_w/2,
                           oled_z-oled_h/2, oled_h);                    // OLED
  color("black",0.6)  kbox(inlet_kx-inlet_flange[0]/2, inlet_kx+inlet_flange[0]/2, y0-wall-3, y0-wall,
                           inlet_z-inlet_flange[1]/2, inlet_flange[1]);
  color("black",0.4)  kbox(inlet_kx-inlet_body[0]/2, inlet_kx+inlet_body[0]/2, y0-wall, y0+inlet_depth-wall,
                           inlet_z-inlet_body[1]/2, inlet_body[1]);
}
// coperchio aperto: rotazione di 180 gradi attorno all'asse della cerniera
module opened() translate([xa, 0, H]) rotate([0, -180, 0]) translate([-xa, 0, -H]) children();

if (part == "base")  base();
if (part == "lid")   rotate([180,0,0]) translate([0,0,-(Ht+lid_t)]) lid();
if (part == "cover") rotate([180,0,0]) translate([0,0,-(cov_z+cov_t)]) cover();
if (part == "leg")   leg();
// prova veloce del display: solo il tratto di parete con finestra e pioli (e la striscia di fondo)
if (part == "oled_test") intersection() {
  base();
  kbox(x1-14, x1+wall+0.5, oled_ky-oled_w/2-4, oled_ky+oled_w/2+4, -0.5, oled_z+oled_h/2+3);
}
// vista d'insieme: parti sollevate di 0,2 mm (a contatto CGAL segnala "not 2-manifold")
if (part == "all")  { base(); %ghost(); color("orange",0.7) translate([0,0,0.2]) cover();
                      color("silver",0.5) translate([0,0,0.2]) lid();
                      for (ky = lg_ky) color("green",0.8) translate([0,0,0.2]) leg_on_lid(ky, false); }
if (part == "open") { base(); %ghost(); color("orange",0.7) cover(); color("silver",0.6) opened() lid();
                      for (ky = lg_ky) color("green",0.8) opened() leg_on_lid(ky, true);
                      // breadboard doppia 165 x 90 incollata sul fondo del vassoio
                      %color("white",0.6) opened() kbox(rim_in+1, rim_in+91, tray_y0+1, tray_y0+166, hz(8.5), 8.5); }
'''
open(os.path.join(HERE, 'esp32c6-lab-carrier-case-v3.scad'), 'w').write(scad + '\n' + logo_scad)
print('ok', len(pts), 'logo polys')
