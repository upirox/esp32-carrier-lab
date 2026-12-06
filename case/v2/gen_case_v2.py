"""Generate the OpenSCAD case for the ESP32-C6 lab carrier (coordinates taken from the KiCad board)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'pcb', 'generatori'))
import logo

pts = logo.polygons(24.0)
logo_scad = 'logo_polys = [\n' + ',\n'.join(
    '  [' + ','.join('[%.3f,%.3f]' % (x, -y) for x, y in p) + ']' for p in pts) + '\n];\n'

scad = r'''// =====================================================================
//  ESP32-C6 LAB CARRIER v1.2 - scatola v2 con coperchio a cerniera (OpenSCAD)
//  Coordinate X/Y prese dal PCB KiCad: origine = angolo in alto a sinistra
//  della scheda, X verso destra, Y KiCad verso il basso (qui ky).
//  Nella vista d'uso (vano batteria a destra, ESP a sinistra, antenna in alto)
//  X KiCad punta verso il basso e Y KiCad verso sinistra.
//  Parti: "base", "lid" (coperchio-vassoio), "cover" (copertura fissa 230 V),
//         "clamp" (barra di serraggio breadboard), "knob" (pomello, stampane 2),
//         "leg" (gamba del coperchio aperto, stampane 2),
//         "all" (chiusa), "open" (coperchio aperto con breadboard)
//  Esporta ogni parte: imposta part, F6, File > Export > STL.
// =====================================================================
part = "all";           // "base" | "lid" | "cover" | "clamp" | "knob" | "leg" | "all" | "open"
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
gap_bot = 12;      // lato DevKit: piega cavi morsetti J9; +4,5 mm perche' la barra possa arretrare
pcb_gap = 5.5;     // PCB -> parete vano batteria (v1: 0,5 mm; +5 mm)
bay_wall = 2;
bay_in  = 47;      // vano: 2 culle per 18650 stampate nel fondo (celle in parallelo)
// culle 18650 con contatti a piastrina con linguetta (molla -, bottone +):
// piastrina 13 x 11 mm, linguetta 3 x 7 mm montata verso l'alto (si salda sopra la testata),
// molla libera 10,7 mm, cupola 1,8 mm, dentini laterali 1,2 mm che bloccano la piastrina
cell_d   = 19.2;   // sede cella (18650 fino a 18,8 mm)
cont_w   = 13;  cont_h = 11;
win_w    = 9.5;    // finestra nel labbro per molla e cupola
slot_w   = 0.8;    // fessura per la piastrina (spessore 0,3-0,5 mm)
lip_w    = 0.8;    // labbro davanti alla piastrina, con finestra per molla/bottone
plate_D  = 74;     // distanza tra le facce delle piastrine: celle 65-69,5 mm (molla 7,2-2,7 mm)
kA       = 17;     // faccia della piastrina lato molla (-), vicino alla presa C8
kB       = kA + plate_D;   // faccia della piastrina lato bottone (+), lato morsetti
end_top  = 18.5;   // altezza testate: piastrina a filo, linguetta sporge 7 mm per saldare
saddles  = [32, 54, 72];
fit     = 0.3;
// viti M2
m2_hole = 2.4;  m2_head = 4.2;  nut_af = 4.4;  nut_h = 2.0;
// dado M2 annegato nelle colonnine di chiusura: si inserisce durante una pausa di stampa
nut_e_af = 4.2;  nut_e_h = 2.0;
lug_s   = 10;      // lato delle colonnine di chiusura
m2_tap  = 1.8;     // M2 autofilettante (copertura 230 V)
self_tap = 2.6;    // distanziali PCB: M3 autofilettante

// presa IEC C8 a flangia con 2 viti, lato lungo in verticale
inlet_kx = 6;  inlet_z = 20;
inlet_body = [12, 20.5];  inlet_clr = 0.4;
inlet_flange = [14, 34];  inlet_pitch = 27;
inlet_depth = 16;  inlet_pad = 3;
part_kx = 13;      // parete divisoria vano presa / vano batteria
// cavo batteria -> PowerBoost sotto la PCB
bat_kx = 80;  bat_ky = 34;
// interruttore SW1
sw_axis_h = 7;  sw_ky = 71.3;  sw_d = 7;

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

// breadboard: bloccata tra il bordo lato cerniera e una barra di serraggio (2 viti M3)
// breadboard doppia 165 x 90: lato lungo contro il bordo lato cerniera, una testa contro il bordo
// corto lato batteria (entrambi con dentino), l'altra testa spinta e trattenuta dalla barra
bb_w    = 90;      // larghezza breadboard
bb_len  = 165;     // lunghezza breadboard
bb_tab  = 1.5;     // eventuali linguette sulla testa verso la barra
bb_lip  = 9.3;     // altezza dal fondo del vassoio dei dentini di ritenuta (breadboard 8,5-9 mm; +0,2 dopo la prova)
rim_lip = 1.2;     // dentini sul bordo lato cerniera e sul bordo corto lato batteria
cl_lip  = 3;       // dentino della barra (copre le linguette e 1,5 mm di breadboard)
cl_w    = 14;  cl_h0 = 5;  cl_h1 = 11;   // barra: corpo 14 + dentino 3 = 17 mm; quota sotto/sopra dal fondo
cl_s0 = 4;  cl_s1 = 10;                   // asole: centri a 4..10 mm dalla faccia che spinge (2,3 mm di materiale ai lati)
blk_h   = 5;                              // blocchetti con inserto filettato M3 in ottone
m3_hole = 3.4;
// inserto a caldo M3: foro e profondita' (tipo M3 x 5,7, diametro 4,6 -> foro 4,0;
// per inserti M3 x 4 diametro 5 usare ins_d = 4.2, ins_l = 4)
ins_d = 4.0;  ins_l = 5.7;
hex_af = 5.7;   // sede della testa esagonale M3 (chiave 5,5 + gioco)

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
nut_top = Ht - 6;                       // cielo della sede del dado annegato (pausa di stampa qui)
// colonnine copertura 230 V
cov_posts = [[x0+2.8, y0+2.8, 6], [x0+2.8, 24, 6], [40, bw0+2.3, 5], [72, bw0+2.3, 5]];
tray_y0 = y0 - wall + rim_t;  tray_y1 = y1 + wall - rim_t;  tc = (tray_y0 + tray_y1)/2;
rim_in  = x0 - wall + rim_t;            // faccia interna del bordo lato cerniera
bb_y1   = tray_y0 + bb_len;            // testa della breadboard verso la barra
cl_b0   = bb_y1 + bb_tab;               // faccia della barra che spinge (posizione nominale)
scr_y   = cl_b0 + cl_s1 - 1;            // asse viti M3: la barra va da 1 mm piu' stretta a 5 mm indietro
blk_x   = [rim_in + 19, rim_in + 75];   // blocchetti (asse viti) lungo la barra
cl_x0   = rim_in + 1;  cl_x1 = rim_in + bb_w - 1;   // estensione della barra
bb_x1   = rim_in + bb_w;               // bordo della breadboard verso il bordo libero del vassoio
bb_free = 1.7;                          // spazio libero oltre la breadboard: per sfilarla va spostata di 1,2 mm
st_x0   = bb_x1 + bb_free;              // inizio della striscia occupata (guida gambe, rinforzi asole)
cell_z  = floor_t + 1 + cell_d/2;       // asse celle
cells_y = [(y0+bw1)/2 - 10.5, (y0+bw1)/2 + 10.5];
// quota "h" sopra il fondo del vassoio aperto  ->  z a coperchio chiuso
function hz(h) = Ht - h;

module kbox(xa_, xb, ya, yb, z0, h) translate([xa_, -yb, z0]) cube([xb-xa_, yb-ya, h]);
module kcyl(x, y, z0, h, d) translate([x, -y, z0]) cylinder(h=h, d=d);
module wallhole_x(xw, ky, z, d) translate([xw-1, -ky, z]) rotate([0,90,0]) cylinder(h=wall+2, d=d);
// profilo 2D (rx = x - xa, rz = z - H) estruso lungo ky da ky0 per len
module hext(ky0, len) translate([xa, -ky0, H]) rotate([90,0,0]) linear_extrude(len) children();

// =================== BASE ===================
module base() {
  difference() {
    union() {
      difference() {
        kbox(x0-wall, x1+wall, y0-wall, y1+wall, 0, H);
        kbox(x0, x1, y0, y1, floor_t, H);
      }
      for (h = pcb_holes) kcyl(h[0], h[1], 0, pcb_z, 7);
      // culle 18650: testate con i contatti e selle
      kbox(part_kx+1, kA+lip_w, y0, bw1+0.5, 0, end_top);
      kbox(kB-lip_w, x1+0.5, y0, bw1+0.5, 0, end_top);
      for (sx = saddles) difference() {
        kbox(sx-1.2, sx+1.2, y0-0.5, bw1+0.5, 0, cell_z+1.5);
        for (cy = cells_y) translate([sx-2, -cy, cell_z]) rotate([0,90,0]) cylinder(h=4, d=cell_d);
        // passaggio fili batteria sul fondo, lungo la parete del vano
        kbox(sx-2, sx+2, bw1-3.2, bw1+1, floor_t-0.3, 3.3);
      }
      // parete vano batteria + divisoria vano presa
      kbox(x0, x1, bw1, bw0, 0, H);
      kbox(part_kx, part_kx+2, y0, bw1+0.5, 0, H);
      // guide sul fondo per il cavo batteria sotto la PCB
      for (ky = [8, 28]) for (dx = [-3, 3]) kcyl(bat_kx+dx, ky, 0, pcb_z-1, 2);
      for (kx = [8, 25, 45, 62]) for (dy = [-3, 3]) kcyl(kx, bat_ky+dy, 0, pcb_z-1, 2);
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
      // sede chiusa del dado M2: si mette in pausa la stampa a nut_top e si inserisce il dado
      translate([lug_x, -ky, nut_top-nut_e_h]) rotate([0,0,30]) cylinder(h=nut_e_h, d=nut_e_af/cos(30), $fn=6);
    }
    // parete vano abbassata nel tratto rete: ci appoggia la copertura 230 V
    kbox(x0, part_kx, bw1-0.01, bw0+0.01, cov_z, H);
    // passaggi: cavo batteria (basso, lato 5 V) e fili presa -> J1
    kbox(bat_kx-3, bat_kx+3, bw1-1, bw0+1, floor_t-0.3, pcb_z-0.2-floor_t);
    kbox(-7, -1, bw1-1, bw0+1, top_z+1, 12);
    // culle: fessure delle piastrine (linguetta in alto), finestre nei labbri, segni di polarita'
    for (cy = cells_y) {
      kbox(kA-slot_w, kA, cy-cont_w/2-0.15, cy+cont_w/2+0.15, cell_z-cont_h/2-0.3, H);
      kbox(kA-0.01, kA+lip_w+0.01, cy-win_w/2, cy+win_w/2, cell_z-win_w/2, H);
      kbox(kB, kB+slot_w, cy-cont_w/2-0.15, cy+cont_w/2+0.15, cell_z-cont_h/2-0.3, H);
      kbox(kB-lip_w-0.01, kB+0.01, cy-win_w/2, cy+win_w/2, cell_z-win_w/2, H);
      translate([kA+5, -cy, floor_t-0.6]) linear_extrude(1) text("-", size=7, halign="center", valign="center");
      translate([kB-5, -cy, floor_t-0.6]) linear_extrude(1) text("+", size=7, halign="center", valign="center");
    }
    // presa IEC C8
    translate([inlet_kx, -(y0-wall)+1, inlet_z]) rotate([90,0,0]) linear_extrude(wall+inlet_pad+2) c8_cutout();
    for (dz = [-inlet_pitch/2, inlet_pitch/2]) {
      translate([inlet_kx, -(y0-wall)+1, inlet_z+dz]) rotate([90,0,0]) cylinder(h=wall+inlet_pad+2, d=m2_hole);
      translate([inlet_kx, -(y0+inlet_pad)-0.01, inlet_z+dz]) rotate([-90,0,0]) rotate([0,0,30])
        cylinder(h=nut_h, d=nut_af/cos(30), $fn=6);
    }
    // lato morsetti: interruttore, morsetti J5 e J3
    hull() for (dz = [-1.5, 1.5]) wallhole_x(x1, sw_ky, top_z+sw_axis_h+dz, sw_d);
    kbox(x1-1, x1+wall+1, 39.5, 64,  top_z+1, 8);
    kbox(x1-1, x1+wall+1, 76, 98.5, top_z+1, 8);
    // lato DevKit: morsetti J9 e 2 pretranciati PG7
    kbox(6, 63, y1-1, y1+wall+1, top_z+1, 8);
    for (x = [70, 85]) translate([x, -y1+1, top_z+14]) rotate([90,0,0]) cylinder(h=wall+0.6, d=12.5);
    // piedini e asole a parete
    for (x = [x0-wall+9, x1+wall-9]) for (y = [y0-wall+9, y1+wall-9]) kcyl(x, y, -1, 1.8, 10.5);
    for (y = [55, 95]) keyhole(46, y);
  }
}
module c8_cutout() square([inlet_body[0]+inlet_clr, inlet_body[1]+inlet_clr], center=true);
module keyhole(x, y) {
  kcyl(x, y, -1, floor_t+2, 8.5);
  hull() { kcyl(x, y, -1, floor_t+2, 4.2); kcyl(x, y-9, -1, floor_t+2, 4.2); }
}

// =================== COPERCHIO-VASSOIO ===================
// Chiuso: il bordo poggia sulle pareti. Aperto (ruotato di 180 gradi sulla cerniera):
// e' un vassoio appoggiato alla battuta: la breadboard sta contro il bordo lato cerniera
// (sotto un dentino) e la barra di serraggio la spinge e la trattiene dall'altro lato.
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
      // dentini di ritenuta: bordo lato cerniera e bordo corto lato batteria (la breadboard ci entra sotto)
      kbox(rim_in-0.5, rim_in+rim_lip, tray_y0, tray_y1, H, hz(bb_lip)-H);
      kbox(rim_in, x1+wall-rim_t, tray_y0-0.5, tray_y0+rim_lip, H, hz(bb_lip)-H);
      // guida per riporre le gambe: due sponde con dentino, fermo a un capo, dentino d'arresto all'altro
      kbox(ch_x0-1, ch_x0, st_y0-1.5, st_y1, hz(leg_t+1.4), leg_t+1.4+0.5);
      kbox(ch_x0-0.01, ch_x0+0.6, st_y0-1.5, st_y1, hz(leg_t+1.4), 1.0);
      kbox(x1+wall-rim_t-0.6, x1+wall-rim_t+0.5, st_y0-1.5, st_y1, hz(leg_t+1.4), 1.0);
      kbox(ch_x0-1, x1+wall-rim_t+0.5, st_y0-1.5, st_y0, hz(leg_t+1.4), leg_t+1.4+0.5);
      kbox(ch_x0, x1+wall-rim_t, st_y1-1.2, st_y1-0.6, hz(0.3), 0.8);
      // rinforzi sotto le asole delle gambe (nella striscia libera oltre la breadboard)
      for (ky = leg_ky) kbox(st_x0, x1+wall-rim_t+0.5, ky-5, ky+5, Ht-2, 2.5);
      // blocchetti per le viti della barra (oltre la testa della breadboard)
      for (kx = blk_x) kbox(kx-7, kx+7, cl_b0+0.5, tray_y1+0.5, hz(blk_h), blk_h+0.5);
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
    // asole per la lingua delle gambe, sulla faccia esterna del piano
    for (ky = leg_ky) kbox(leg_kx-tng_w/2-pk_clr, leg_kx+tng_w/2+pk_clr, ky-tng_t/2-pk_clr, ky+tng_t/2+pk_clr,
                           Ht+lid_t-tng_h-0.2, tng_h+1);
    // blocchetti barra: foro cieco per l'inserto a caldo (scende nel piano, che resta chiuso sotto)
    for (kx = blk_x) kcyl(kx, scr_y, hz(blk_h)-1, ins_l+2, ins_d);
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

// =================== BARRA DI SERRAGGIO ===================
// In coordinate del coperchio chiuso (si ribalta con lui). Attraversa il vassoio sul lato corto lato DevKit;
// b0 = faccia che spinge la testa della breadboard verso il bordo corto opposto.
module clamp(b0 = cl_b0) {
  difference() {
    union() {
      kbox(cl_x0, cl_x1, b0, b0+cl_w, hz(cl_h1), cl_h1-cl_h0);              // corpo, appoggia sui blocchetti
      kbox(cl_x0, cl_x1, b0-cl_lip, b0+0.5, hz(cl_h1), cl_h1-bb_lip);       // dentino sopra la testa
    }
    // asole: con le viti allentate la barra arretra di 5 mm e libera la testa della breadboard
    for (kx = blk_x) hull() for (dy = [cl_s0, cl_s1]) kcyl(kx, b0+dy, hz(cl_h1)-1, cl_h1-cl_h0+2, m3_hole);
    // smusso d'invito sotto il dentino
    translate([cl_x0-1, -(b0-cl_lip), hz(bb_lip)]) rotate([0,90,0]) linear_extrude(cl_x1-cl_x0+2)
      polygon([[-0.01,0],[0.8,0],[-0.01,-(cl_lip-0.01)]]);
  }
}
// pomello per vite M3 x 20 a testa esagonale (ISO 4017, chiave 5,5): la testa entra nella sede
// esagonale dall'alto e non puo' girare; una goccia di colla la tiene in posizione.
// Gambo libero sotto il pomello: 20 - (knob_h - 2,4) = 12,4 mm -> 6 nella barra + 6,4 nell'inserto
knob_h = 10;
module knob() {
  difference() {
    union() {
      cylinder(h=knob_h, d=12);
      for (a = [0:30:330]) rotate(a) translate([6,0,0]) cylinder(h=knob_h, d=2.4, $fn=12);
    }
    translate([0,0,-1]) cylinder(h=knob_h+2, d=m3_hole);
    translate([0,0,knob_h-2.4]) cylinder(h=3, d=hex_af/cos(30), $fn=6);
  }
}

// =================== GAMBE DEL COPERCHIO APERTO ===================
// Con il coperchio aperto e la breadboard la scatola si sbilancia: due gambe stanno sotto il bordo
// libero del vassoio, dal tavolo al piano del coperchio, e lo reggono di punta (compressione).
// La lingua in cima entra in un'asola del piano: tiene la gamba in posizione, non porta il peso.
// Quando non servono le gambe si infilano, coricate, in una guida nella striscia libera del vassoio
// (tra breadboard e bordo libero): restano nel coperchio anche a scatola chiusa.
// Coordinate del coperchio chiuso: a coperchio aperto il tavolo corrisponde a z = 2*H.
leg_w   = 8;   leg_t = 5;                    // sezione gamba (lungo kx e lungo ky)
leg_h   = 2*H - (Ht + lid_t);                // dal tavolo al piano del coperchio aperto
                                             // (se metti i piedini in gomma, aggiungi qui il loro spessore)
tng_w   = 5;   tng_t = 3;   tng_h = 2.4;     // lingua
pk_clr  = 0.2;                               // gioco dell'asola
leg_kx  = x1+wall-rim_t - leg_w/2 - 2;       // vicino al bordo libero, nella striscia oltre la breadboard
ch_x0   = x1+wall-rim_t - leg_w - 0.8;       // sponda interna della guida gambe
leg_ky  = [-20, 85];
st_y0   = -8;  st_y1 = st_y0 + 2*(leg_h+tng_h) + 1.5;   // guida: fermo a st_y0, ingresso a st_y1
module leg_at(ky) {                          // anteprima, in coordinate del coperchio chiuso
  kbox(leg_kx-leg_w/2, leg_kx+leg_w/2, ky-leg_t/2, ky+leg_t/2, Ht+lid_t, leg_h);
  kbox(leg_kx-tng_w/2, leg_kx+tng_w/2, ky-tng_t/2, ky+tng_t/2, Ht+lid_t-tng_h, tng_h+0.1);
}
module leg() {                               // da stampare coricata
  cube([leg_h, leg_w, leg_t]);
  translate([leg_h-0.1, (leg_w-tng_w)/2, (leg_t-tng_t)/2]) cube([tng_h+0.1, tng_w, tng_t]);
}

// =================== ingombri (solo anteprima) ===================
module ghost() {
  color("green", 0.5) translate([0,-pcb_h,pcb_z]) cube([pcb_w, pcb_h, pcb_t]);
  color("gray", 0.6)  kbox(33.4, 79.1, 2, 27.7, top_z, 21.5);        // IRM-10
  color("blue", 0.5)  kbox(1.5, 53.3, 81.3, 106.7, top_z+8.5, 1.6);   // DevKit C6
  color("blue", 0.3)  kbox(-6.4, 1.5, 83.2, 104.8, top_z+8.5, 3);     // antenna
  color("orange",0.6) kbox(3, 39.07, 39, 61.86, top_z+11, 1.6);       // PowerBoost
  for (cy = cells_y) color("red", 0.5) translate([kA+lip_w+1.5, -cy, cell_z]) rotate([0,90,0]) cylinder(h=65, d=18.4);   // 18650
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
if (part == "clamp") translate([0,0,-hz(cl_h1)]) clamp();      // stampata con il dentino sul piatto
if (part == "knob")  knob();
if (part == "leg")   leg();
// vista d'insieme: parti sollevate di 0,2 mm (a contatto CGAL segnala "not 2-manifold")
if (part == "all")  { base(); %ghost(); color("orange",0.7) translate([0,0,0.2]) cover();
                      color("silver",0.5) translate([0,0,0.2]) lid(); }
if (part == "open") { base(); %ghost(); color("orange",0.7) cover(); color("silver",0.6) opened() lid();
                      color("gold",0.8) opened() clamp();
                      for (ky = leg_ky) color("green",0.8) opened() leg_at(ky);
                      // (le gambe, quando non servono, stanno coricate nella guida del vassoio)
                      for (kx = blk_x) color("gold") opened() translate([kx, -scr_y, hz(cl_h1)]) rotate([180,0,0]) knob();
                      // breadboard doppia 165 x 90: contro il bordo lato cerniera e il bordo corto lato batteria
                      %color("white",0.6) opened() kbox(rim_in, rim_in+bb_w, tray_y0, bb_y1, hz(8.5), 8.5); }
'''
open(os.path.join(HERE, 'esp32c6-lab-carrier-case-v2.scad'), 'w').write(scad + '\n' + logo_scad)
print('ok', len(pts), 'logo polys')
