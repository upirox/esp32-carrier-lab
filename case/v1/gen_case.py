"""Generate the OpenSCAD case for the ESP32-C6 lab carrier (coordinates taken from the KiCad board)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'pcb', 'generatori'))
import logo

pts = logo.polygons(24.0)
logo_scad = 'logo_polys = [\n' + ',\n'.join(
    '  [' + ','.join('[%.3f,%.3f]' % (x, -y) for x, y in p) + ']' for p in pts) + '\n];\n'

scad = r'''// =====================================================================
//  ESP32-C6 LAB CARRIER v1.2 - scatola stampabile 3D (OpenSCAD)
//  Coordinate X/Y prese dal PCB KiCad: origine = angolo in alto a sinistra
//  della scheda, X verso destra, Y KiCad verso il basso (qui ky).
//  Parti: "base", "lid" (coperchio), "hatch" (sportello zona DevKit), "all"
//  Esporta ogni parte: imposta part, F6, File > Export > STL.
// =====================================================================
part = "all";           // "base" | "lid" | "hatch" | "all"
$fn = 48;

// ---------- PCB ----------
pcb_w = 92;  pcb_h = 122.5;  pcb_t = 1.6;
hole_dy = 0.5;     // correzione misurata sul pezzo stampato: interasse sul lato lungo +1 mm (114,5 -> 115,5)
pcb_holes = [[4,4-hole_dy],[88,4-hole_dy],[4,118.5+hole_dy],[88,118.5+hole_dy]];

// ---------- scatola ----------
wall    = 2.4;     // spessore pareti
floor_t = 2.4;     // spessore fondo
standoff = 6;      // distanza fondo-PCB (saldature e isolamento lato rete)
above   = 32;      // spazio libero sopra il PCB (IRM-10 = 21,5 mm, dupont ~23 mm)
gap_l   = 8;       // sinistra: antenna DevKit sporge 6,4 mm
gap_r   = 1;       // destra: interruttore e morsetti sul bordo
gap_bot = 7.5;     // basso: piega cavi morsetti J9 + viti coperchio
bay_in  = 23.5;    // vano batteria 18650 (portabatterie 1 cella fino a 78x21 mm)
bay_wall = 2;
gap_top = bay_in + bay_wall + 0.5;
lid_t   = 3;       // spessore coperchio
lip_h   = 3;  lip_t = 1.6;  fit = 0.3;
// viti M2 con dado M2 imprigionato (coperchio e sportello si smontano spesso)
m2_hole = 2.4;     // foro passante vite M2
m2_head = 4.2;     // sede testa vite
nut_af  = 4.4;     // dado M2 (chiave 4 mm) + gioco
nut_h   = 2.0;     // dado M2 (1,6 mm) + gioco
self_tap = 2.6;    // distanziali PCB: vite M3 autofilettante (4.0 per inserti a caldo)

// presa IEC C8 a flangia con 2 viti (Amazon). Montata da fuori, lato lungo in verticale.
// corpo dietro la flangia 12 x 20,5 mm (misurato); flangia 14 x 34 mm, fori a 27 mm (da annuncio)
inlet_kx = 6;  inlet_z = 20;
inlet_body = [12, 20.5];  inlet_clr = 0.4;     // corpo + gioco del foro
inlet_flange = [14, 34];  inlet_pitch = 27;    // flangia e interasse viti M2
inlet_depth = 16;                              // ingombro dietro la flangia, linguette comprese (MISURARE)
inlet_pad = 3;                                 // spessore rinforzo interno con sede dado M2
part_kx = 13;  // parete divisoria presa / batteria
// cavo batteria -> PowerBoost sotto la PCB: esce dal vano a bat_kx, scende fino a bat_ky
// (oltre la fresatura, >6 mm dal rame di rete), attraversa e risale nel vano laterale lato antenna
bat_kx = 80;  bat_ky = 34;  sep_ky = 27;

// breadboard: incastri a coda di rondine (linguetta 3,5 -> 3,9 mm, sporge 1,5 mm, passo 53,5 mm)
rail_t = 3;  rail_h = 9;  dt_root = 3.5;  dt_tip = 3.9;  dt_depth = 1.5;
// sede provata sul campione (B -5): profonda 1,6 mm, segue il profilo della linguetta, 0,05 mm per lato piu' stretta
dt_slot_d = 1.6;  dt_clr = -0.05;
// fianchi lunghi (Y KiCad): coppie a 67 mm per la breadboard intera (2 o 3 linguette)
// e coppie a 53,5 mm per la mezza breadboard
dt_slots   = [-15, 18.5, 52, 85.5, 119,   -8, 45.5,  25.5, 79,  59, 112.5];
// lato corto verso la DevKit (X KiCad): coppia a 67 mm e coppia a 53,5 mm
dt_slots_s = [9, 76,   15.75, 69.25];

// interruttore SW1: asse della boccola sopra il PCB (MISURARE sul pezzo reale)
sw_axis_h = 7;  sw_ky = 71.3;  sw_d = 7;

// ---------- derivati (coordinate KiCad, interno) ----------
x0 = -gap_l;  x1 = pcb_w + gap_r;  y0 = -gap_top;  y1 = pcb_h + gap_bot;
pcb_z = floor_t + standoff;  top_z = pcb_z + pcb_t;
H = top_z + above;            // altezza pareti base
lug = [x1-3.5, y0-wall-3.8];       // colonna esterna in alto a destra (dentro c'e' la batteria)
// colonne Ø7 a 3,3 mm dalle pareti: si compenetrano di 0,2 mm (se tangenti -> modello non manifold)
posts = [[x0+3.3, y0+3.3], lug, [x0+3.3, y1-3.3], [x1-3.3, y1-3.3]];
post_dir = [-90, 90, 0, 180];        // verso della finestra per inserire il dado

// box in coordinate KiCad (ky verso il basso)
module kbox(xa, xb, ya, yb, z0, h) translate([xa, -yb, z0]) cube([xb-xa, yb-ya, h]);
module kcyl(x, y, z0, h, d) translate([x, -y, z0]) cylinder(h=h, d=d);
module wallhole_x(xw, ky, z, d) translate([xw-1, -ky, z]) rotate([0,90,0]) cylinder(h=wall+2, d=d);

// =================== BASE ===================
module base() {
  difference() {
    union() {
      difference() {
        kbox(x0-wall, x1+wall, y0-wall, y1+wall, 0, H);
        kbox(x0, x1, y0, y1, floor_t, H);
      }
      // distanziali PCB
      for (h = pcb_holes) kcyl(h[0], h[1], 0, pcb_z, 7);
      // colonne viti coperchio (+ orecchia esterna per quella in alto a destra)
      for (p = posts) kcyl(p[0], p[1], 0, H, 7);
      kbox(lug[0]-4, lug[0]+4, lug[1]-3.3, y0-wall, 0, H);   // la colonna sporge 0,2: niente tangenza
      // parete del vano batteria
      kbox(x0, x1, -bay_wall-0.5, -0.5, 0, H);
      // guide sul fondo per il cavo batteria sotto la PCB (solo zona bassa tensione)
      for (ky = [8, 28]) for (dx = [-3, 3]) kcyl(bat_kx+dx, ky, 0, pcb_z-1, 2);
      for (kx = [8, 25, 45, 62]) for (dy = [-3, 3]) kcyl(kx, bat_ky+dy, 0, pcb_z-1, 2);
      // separatore nel vano laterale: fili 230 V (verso J1) da una parte, cavo batteria dall'altra
      kbox(x0-0.5, -0.5, sep_ky, sep_ky+2, 0.5, top_z+11.5);   // compenetra la parete
      // parete divisoria tra presa 230 V e batteria
      kbox(part_kx, part_kx+2, y0, -0.5, 0, H);
      // rinforzi interni per le viti della presa C8 (dado M2 imprigionato)
      for (dz = [-inlet_pitch/2, inlet_pitch/2])
        let(za = (inlet_z+dz-4 < floor_t+1) ? 0 : inlet_z+dz-4) kbox(inlet_kx-4, inlet_kx+4, y0-0.5, y0+inlet_pad, za, inlet_z+dz+4-za);
      // guide per breadboard su entrambi i fianchi
      kbox(x1+wall, x1+wall+rail_t, y0-wall, y1+wall, 0, rail_h);
      kbox(x0-wall-rail_t, x0-wall, y0-wall, y1+wall, 0, rail_h);
      kbox(x0-wall, x1+wall, y1+wall, y1+wall+rail_t, 0, rail_h);   // lato corto DevKit
    }
    // fori distanziali e colonne
    for (h = pcb_holes) kcyl(h[0], h[1], floor_t, pcb_z, self_tap);
    for (i = [0:3]) post_nut(posts[i], post_dir[i]);
    // passaggio cavo batteria: basso, sotto il livello della PCB, nella parete del vano (lato 5 V)
    kbox(bat_kx-3, bat_kx+3, -bay_wall-1, 0, floor_t-0.3, pcb_z-0.2-floor_t);   // scende 0,3 nel fondo: niente facce coincidenti
    // fascette per il portabatterie
    for (x = [35, 75]) for (y = [-20, -7]) kbox(x-2, x+2, y-1, y+1, -1, floor_t+2);

    // --- parete superiore: presa IEC C8 (vaschetta) nel vano rete, pins verticali
    translate([inlet_kx, -(y0-wall)+1, inlet_z]) rotate([90,0,0]) linear_extrude(wall+inlet_pad+2) c8_cutout();
    for (dz = [-inlet_pitch/2, inlet_pitch/2]) {
      // foro vite M2 attraverso parete e rinforzo
      translate([inlet_kx, -(y0-wall)+1, inlet_z+dz]) rotate([90,0,0]) cylinder(h=wall+inlet_pad+2, d=m2_hole);
      // sede esagonale del dado, aperta verso l'interno
      translate([inlet_kx, -(y0+inlet_pad)-0.01, inlet_z+dz]) rotate([-90,0,0]) rotate([0,0,30])
        cylinder(h=nut_h, d=nut_af/cos(30), $fn=6);
    }
    // passaggio fili presa -> J1 nella parete del vano
    kbox(-7, -1, -bay_wall-1, 0, top_z+1, 12);
    // --- parete destra: boccola interruttore SW1 (asola verticale)
    hull() for (dz = [-1.5, 1.5]) wallhole_x(x1, sw_ky, top_z+sw_axis_h+dz, sw_d);
    // --- parete destra: ingresso fili morsetti J5 (UPS) e J3 (uscite 5V/3V3)
    kbox(x1-1, x1+wall+1, 39.5, 64,  top_z+1, 8);
    kbox(x1-1, x1+wall+1, 76, 98.5, top_z+1, 8);
    // --- parete inferiore: ingresso fili morsetti J9
    kbox(6, 63, y1-1, y1+wall+1, top_z+1, 8);
    // --- parete inferiore: 2 pretranciati per pressacavi PG7 (sensori, display...)
    for (x = [70, 85]) translate([x, -y1+1, top_z+14]) rotate([90,0,0]) cylinder(h=wall+0.6, d=12.5);
    // --- piedini in gomma (incavi) e asole per montaggio a parete
    for (x = [x0-wall+9, x1+wall-9]) for (y = [y0-wall+9, y1+wall-9]) kcyl(x, y, -1, 1.8, 10.5);
    for (y = [-14, 95]) keyhole(46, y);
    // sedi a coda di rondine (aperte in alto: la breadboard si infila dall'alto)
    for (ky = dt_slots) {
      translate([x1+wall+rail_t+0.01, -ky, -1]) mirror([1,0,0]) linear_extrude(rail_h+2) dt_slot2d();
      translate([x0-wall-rail_t-0.01, -ky, -1]) linear_extrude(rail_h+2) dt_slot2d();
    }
    for (kx = dt_slots_s)
      translate([kx, -(y1+wall+rail_t)-0.01, -1]) rotate([0,0,90]) linear_extrude(rail_h+2) dt_slot2d();
  }
}
module dt_slot2d() {   // sezione della sede: bocca stretta in superficie, larga in fondo
  d = dt_slot_d;  m = dt_root + 2*dt_clr;  t = dt_root + (dt_tip - dt_root)*d/dt_depth + 2*dt_clr;
  polygon([[0, -m/2], [0, m/2], [d, t/2], [d, -t/2]]);
}
module c8_cutout() {   // corpo dietro la flangia, con gioco
  square([inlet_body[0]+inlet_clr, inlet_body[1]+inlet_clr], center=true);
}
// dado M2 imprigionato nella colonna, inserito di lato da una finestra
module post_nut(p, dir) {
  kcyl(p[0], p[1], H-14, 15, m2_hole);
  translate([p[0], -p[1], H-7]) rotate([0,0,dir]) {
    rotate([0,0,30]) cylinder(h=nut_h, d=nut_af/cos(30), $fn=6);
    translate([0, -nut_af/2, 0]) cube([6, nut_af, nut_h]);
  }
}
module keyhole(x, y) {
  kcyl(x, y, -1, floor_t+2, 8.5);
  hull() { kcyl(x, y, -1, floor_t+2, 4.2); kcyl(x, y-9, -1, floor_t+2, 4.2); }
}

// =================== COPERCHIO ===================
// apertura per lo sportello sopra DevKit, dupont, morsetti GPIO, J3, J6
op  = [0, 90, 68, 120.5];          // passante  [xa, xb, ya, yb]
reb = [-1.5, 91.5, 66.5, 122];     // battuta per la flangia dello sportello
reb_d = 1.6;
tabs = [[30,64.5],[60,64.5],[30,124.5],[60,124.5]];   // viti sportello

module lid() {
  translate([0,0,H]) difference() {
    union() {
      kbox(x0-wall, x1+wall, y0-wall, y1+wall, 0, lid_t);
      kbox(lug[0]-4, lug[0]+4, lug[1]-3.5, y0-wall, 0, lid_t);
      // labbro di centraggio
      difference() {
        kbox(x0+fit, x1-fit, y0+fit, y1-fit, -lip_h, lip_h);
        kbox(x0+fit+lip_t, x1-fit-lip_t, y0+fit+lip_t, y1-fit-lip_t, -lip_h-1, lip_h+2);
        for (p = posts) kcyl(p[0], p[1], -lip_h-1, lip_h+1, 8);
        kbox(x0, x1, -bay_wall-0.8, -0.2, -lip_h-1, lip_h+1);
        kbox(part_kx-0.3, part_kx+2.3, y0-1, 0, -lip_h-1, lip_h+1);
      }
      // torrette sotto le linguette dello sportello
      for (t = tabs) kcyl(t[0], t[1], -6, 6, 8);
    }
    // viti coperchio (testa svasata/accolta)
    for (p = posts) { kcyl(p[0], p[1], -1, lid_t+2, m2_hole); kcyl(p[0], p[1], lid_t-1.2, 2, m2_head); }
    // apertura e battuta sportello
    kbox(op[0], op[1], op[2], op[3], -1, lid_t+2);
    kbox(reb[0], reb[1], reb[2], reb[3], lid_t-reb_d, reb_d+1);
    for (t = tabs) { kbox(t[0]-5, t[0]+5, t[1]-3, t[1]+3, lid_t-reb_d, reb_d+1);
                     kcyl(t[0], t[1], -7, lid_t+6, m2_hole);
                     // dado M2 inserito dal basso nella torretta (la vite lo tira contro il fondo della sede)
                     translate([t[0], -t[1], -6.01]) rotate([0,0,30]) cylinder(h=nut_h+0.5, d=nut_af/cos(30), $fn=6); }
    // feritoie di ventilazione sopra l'alimentatore (1,6 mm: dito-sicure)
    for (x = [42:4:74]) kbox(x, x+1.6, 6, 24, -1, lid_t+2);
    // scritta zona rete
    translate([17, -18, lid_t-0.6]) linear_extrude(1) text("230 V ~", size=6, halign="center", valign="center");
  }
}

// =================== SPORTELLO ===================
window = true;    // finestra d'ispezione sulla DevKit
top_lbl = ["G","TX","RX","15","23","22","21","20","19","18","9","G","13","12","G","NC"];
bot_lbl = ["3V3","RST","4","5","6","7","0","1","8","10","11","2","3","5V","G","NC"];
module hatch() {
  translate([0,0,H]) difference() {
    union() {
      // flangia nella battuta
      kbox(reb[0]+fit, reb[1]-fit, reb[2]+fit, reb[3]-fit, lid_t-reb_d, reb_d);
      for (t = tabs) kbox(t[0]-5+fit, t[0]+5-fit, t[1]-3+fit, t[1]+3-fit, lid_t-reb_d, reb_d);
      // tappo nel foro passante
      kbox(op[0]+fit, op[1]-fit, op[2]+fit, op[3]-fit, 0, lid_t-reb_d);
    }
    for (t = tabs) { kcyl(t[0], t[1], -1, lid_t+2, m2_hole); kcyl(t[0], t[1], lid_t-1, 2, m2_head); }
    // feritoie passaggio cavi dupont, sopra le file esterne della DevKit (16 colonne)
    kbox(1.6, 42.7, 76.3, 80.8, -1, lid_t+2);
    kbox(1.6, 42.7, 107.2, 111.7, -1, lid_t+2);
    // nomi dei GPIO incisi sopra ogni colonna
    for (k = [0:15]) {
      translate([3.08+2.54*k, -75.6, lid_t-0.5]) linear_extrude(1)
        rotate(90) text(top_lbl[k], size=1.8, halign="left", valign="center");
      translate([3.08+2.54*k, -112.4, lid_t-0.5]) linear_extrude(1)
        rotate(90) text(bot_lbl[k], size=1.8, halign="right", valign="center");
    }
    // finestra d'ispezione: lastrina trasparente 1 mm (PET/policarbonato) incollata da sotto
    if (window) {
      kbox(4, 50, 85, 103, -1, lid_t+2);
      kbox(2, 52, 83, 105, -1, 1.0+1);
    }
    // logo oxid inciso
    translate([70, -94, lid_t-0.6]) linear_extrude(1) for (p = logo_polys) polygon(p);
  }
}

// =================== ingombri (solo anteprima) ===================
module ghost() {
  color("green", 0.5) translate([0,-pcb_h,pcb_z]) cube([pcb_w, pcb_h, pcb_t]);
  color("gray", 0.6)  kbox(33.4, 79.1, 2, 27.7, top_z, 21.5);        // IRM-10
  color("blue", 0.5)  kbox(1.5, 53.3, 81.3, 106.7, top_z+8.5, 1.6);   // DevKit C6
  color("blue", 0.3)  kbox(-6.4, 1.5, 83.2, 104.8, top_z+8.5, 3);     // antenna
  color("orange",0.6) kbox(3, 39.07, 39, 61.86, top_z+8.5, 1.6);      // PowerBoost
  color("red", 0.5)   kbox(15.5, 92.5, -24, -3, floor_t, 21);         // 18650
  color("black",0.6)  kbox(inlet_kx-inlet_flange[0]/2, inlet_kx+inlet_flange[0]/2, y0-wall-3, y0-wall,
                           inlet_z-inlet_flange[1]/2, inlet_flange[1]);                          // flangia C8
  color("black",0.4)  kbox(inlet_kx-inlet_body[0]/2, inlet_kx+inlet_body[0]/2, y0-wall, y0+inlet_depth-wall,
                           inlet_z-inlet_body[1]/2, inlet_body[1]);                              // corpo C8
}

if (part == "base")  base();
if (part == "lid")   rotate([180,0,0]) translate([0,0,-(H+lid_t)]) lid();
if (part == "hatch") rotate([180,0,0]) translate([0,0,-(H+lid_t)]) hatch();
// vista d'insieme: coperchio e sportello sollevati di 0,2 mm, cosi' le parti non si toccano
// (a contatto CGAL segnala "may not be a valid 2-manifold"). Per l'STL esporta una parte alla volta.
if (part == "all") { base(); %ghost(); color("silver",0.4) translate([0,0,0.2]) lid(); color("gold",0.6) translate([0,0,0.4]) hatch(); }
'''
open(os.path.join(HERE, 'esp32c6-lab-carrier-case.scad'), 'w').write(scad + '\n' + logo_scad)
print('ok', len(pts), 'logo polys')
