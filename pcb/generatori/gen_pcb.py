import copy, json, math, os, sys
from sx import Q, dump, find, findall, uid, rot
import footprints
from design import *

# di default scrive in generatori/generato (non sovrascrive il PCB sbrogliato in pcb/kicad)
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'generato')
os.makedirs(OUT, exist_ok=True)
PROJ = 'esp32c6-lab-carrier'

# ---- nets ----
nets = []
for prt in PARTS:
    for n in prt['nets'].values():
        if n not in nets:
            nets.append(n)
nets.sort(key=lambda n: (n not in MAINS, n not in POWER, n))
NET = {n: i + 1 for i, n in enumerate(nets)}

SYMUUID = {prt['ref']: str(uid()) for prt in PARTS}
json.dump(SYMUUID, open(os.path.join(OUT, '.symuuid.json'), 'w'))


def place(prt):
    lib, name = prt['fp']
    fp = copy.deepcopy(footprints.get(lib, name))
    x, y, r = prt['at']
    head = fp[:2]
    rest = [c for c in fp[2:] if not (isinstance(c, list) and c[0] in ('layer', 'at', 'tstamp', 'path'))]
    out = head + [['layer', Q('F.Cu')], ['tstamp', uid()], ['at', x, y] + ([r] if r else [])]
    for c in rest:
        if isinstance(c, list) and c[0] == 'fp_text':
            if c[1] == 'reference':
                c[2] = Q(prt['ref'])
                if prt['ref'] in ('J8', 'J9') and 'hide' not in c:
                    c.insert(5, 'hide')
            elif c[1] == 'value':
                c[2] = Q(prt['value'])
            at = find(c, 'at')
            la = float(at[3]) if len(at) > 3 else 0
            del at[3:]
            if (la + r) % 360:
                at.append((la + r) % 360)
        if isinstance(c, list) and c[0] == 'pad':
            num = str(c[1])
            at = find(c, 'at')
            la = float(at[3]) if len(at) > 3 else 0
            del at[3:]
            if (la + r) % 360:
                at.append((la + r) % 360)
            c[:] = [k for k in c if not (isinstance(k, list) and k[0] in ('net', 'tstamp'))]
            n = prt['nets'].get(num)
            if n:
                c.append(['net', NET[n], Q(n)])
            c.append(['tstamp', uid()])
        out.append(c)
    out.insert(4, ['path', Q('/' + SYMUUID[prt['ref']])])
    if prt['dnp']:
        out.insert(5, ['property', Q('DNP'), Q('opzionale')])
    return out


def gr_line(x1, y1, x2, y2, layer='Edge.Cuts', w=0.1):
    return ['gr_line', ['start', x1, y1], ['end', x2, y2], ['layer', Q(layer)], ['width', w], ['tstamp', uid()]]


def gr_text(t, x, y, size=1.0, layer='F.SilkS', angle=0, just=None):
    e = ['effects', ['font', ['size', size, size], ['thickness', round(size * 0.15, 3)]]]
    if just:
        e.append(['justify', just])
    return ['gr_text', Q(t), ['at', x, y] + ([angle] if angle else []), ['layer', Q(layer)], ['tstamp', uid()], e]


def zone_keepout(pts, tracks='allowed', vias='allowed', pour='not_allowed', name='keepout'):
    return ['zone', ['net', 0], ['net_name', Q('')], ['layers', 'F&B.Cu'], ['tstamp', uid()], ['name', Q(name)],
            ['hatch', 'edge', 0.508], ['connect_pads', ['clearance', 0]], ['min_thickness', 0.254],
            ['keepout', ['tracks', tracks], ['vias', vias], ['pads', 'allowed'], ['copperpour', pour],
             ['footprints', 'allowed']],
            ['fill', ['thermal_gap', 0.508], ['thermal_bridge_width', 0.508]],
            ['polygon', ['pts'] + [['xy', x, y] for x, y in pts]]]


def rect_lines(x1, y1, x2, y2, layer, w=0.1):
    return [gr_line(x1, y1, x2, y1, layer, w), gr_line(x2, y1, x2, y2, layer, w),
            gr_line(x2, y2, x1, y2, layer, w), gr_line(x1, y2, x1, y1, layer, w)]


def build():
    layers = [['layers', [0, Q('F.Cu'), 'signal'], [31, Q('B.Cu'), 'signal'],
               [32, Q('B.Adhes'), 'user', Q('B.Adhesive')], [33, Q('F.Adhes'), 'user', Q('F.Adhesive')],
               [34, Q('B.Paste'), 'user'], [35, Q('F.Paste'), 'user'],
               [36, Q('B.SilkS'), 'user', Q('B.Silkscreen')], [37, Q('F.SilkS'), 'user', Q('F.Silkscreen')],
               [38, Q('B.Mask'), 'user'], [39, Q('F.Mask'), 'user'],
               [40, Q('Dwgs.User'), 'user', Q('User.Drawings')], [41, Q('Cmts.User'), 'user', Q('User.Comments')],
               [42, Q('Eco1.User'), 'user', Q('User.Eco1')], [43, Q('Eco2.User'), 'user', Q('User.Eco2')],
               [44, Q('Edge.Cuts'), 'user'], [45, Q('Margin'), 'user'],
               [46, Q('B.CrtYd'), 'user', Q('B.Courtyard')], [47, Q('F.CrtYd'), 'user', Q('F.Courtyard')],
               [48, Q('B.Fab'), 'user'], [49, Q('F.Fab'), 'user']]]
    pcb = ['kicad_pcb', ['version', 20211014], ['generator', 'pcbnew'],
           ['general', ['thickness', 1.6]], ['paper', Q('A4')],
           ['title_block', ['title', Q('ESP32-C6 lab carrier con alimentatore 230V')], ['rev', Q('1.0')],
            ['comment', 1, Q('Piazzamento e regole pronti, sbroglio da completare')]]] + layers
    pcb.append(['setup', ['pad_to_mask_clearance', 0]])
    pcb.append(['net', 0, Q('')])
    for n in nets:
        pcb.append(['net', NET[n], Q(n)])
    for prt in PARTS:
        pcb.append(place(prt))
    # board outline
    pcb += rect_lines(0, 0, W, H, 'Edge.Cuts')
    # isolation slot under the mains section
    pcb += rect_lines(2.0, 29.2, 41.0, 31.2, 'Edge.Cuts')
    # antenna area: no copper pour
    pcb.append(zone_keepout([(0, YC - 13), (6, YC - 13), (6, YC + 13), (0, YC + 13)], name='antenna'))
    # nothing of other nets under PSU body
    pcb.append(zone_keepout([(40.5, 2.5), (69.5, 2.5), (69.5, 27.0), (40.5, 27.0)],
                            tracks='not_allowed', vias='not_allowed', name='sotto_alimentatore'))
    # mains area outline on silk
    pcb += rect_lines(0.8, 7.0, 34.0, 28.6, 'F.SilkS', 0.2)
    T = [gr_text('~', 1.6, 15.0, 1.5), gr_text('~', 1.6, 20.1, 1.5),
         gr_text('F1 F2: T1A 250V TR5   RV1: 10D471K', 21.0, 33.2, 0.9),
         gr_text('JP1 chiuso = senza UPS', 52.0, 36.8, 0.9),
         gr_text('UPS: alimentatore IRM-10-5 (2A)', 57.0, 30.0, 0.9),
         gr_text('ESP32-C6 LAB CARRIER v1.2', 67.0, 109.5, 1.2),
         gr_text('IO8 IO9 IO15 = strapping', 68.0, 79.5, 0.8),
         gr_text('IO12/IO13 = USB D-/D+', 68.0, 81.3, 0.8)]
    T += [gr_text('ON/OFF 5V', 74.5, 71.5, 0.9, just='right')]
    T = [t for t in T if t]
    for i, n in enumerate(['IN+', 'GND', 'OUT+', 'GND', 'BAT', 'LBO', 'EN']):
        T.append(gr_text(n, 81.6, 62.0 - 3.5 * i, 0.8, just='right'))
    for i, n in enumerate(['+5V', 'GND', '3V3', 'GND']):
        T.append(gr_text(n, 80.0, 96.5 - 5.08 * i, 0.9, just='right'))
    for i, n in enumerate(['RETE', 'VBAT', 'LBO']):
        T.append(gr_text(n, 84.4, 101.5 + 2.54 * i, 0.8, just='right'))
    T.append(gr_text('SENSE', 80.0, 100.3, 0.8, just='right'))
    for i, n in enumerate(TOP_TERM_LBL):
        T.append(gr_text(n, 10.0 + 3.5 * i, YT - 5.9, 0.8))
    for i, n in enumerate(BOT_TERM_LBL):
        T.append(gr_text(n, 10.0 + 3.5 * i, YC + 18.6, 0.8))
    pcb += T
    import logo
    for poly in logo.polygons(20.0):
        pcb.append(['gr_poly', ['pts'] + [['xy', round(67.0 + x, 3), round(96.0 + y, 3)] for x, y in poly],
                    ['layer', Q('F.SilkS')], ['width', 0], ['fill', 'solid'], ['tstamp', uid()]])
    return pcb


pcb = build()
open(os.path.join(OUT, PROJ + '.kicad_pcb'), 'w').write(dump(pcb) + '\n')

# ---- project file with net classes ----
def ncls(name, clr, tw, nl):
    return {"name": name, "clearance": clr, "track_width": tw, "via_diameter": 0.8, "via_drill": 0.4,
            "microvia_diameter": 0.3, "microvia_drill": 0.1, "diff_pair_width": 0.2, "diff_pair_gap": 0.25,
            "bus_width": 12.0, "line_style": 0, "schematic_color": "rgba(0, 0, 0, 0.000)",
            "pcb_color": "rgba(0, 0, 0, 0.000)", "wire_width": 6, "nets": nl}

pro = {"board": {"design_settings": {"defaults": {}, "rules": {"min_clearance": 0.2, "min_track_width": 0.2,
                                                                "min_copper_edge_clearance": 0.5}}},
       "meta": {"filename": PROJ + ".kicad_pro", "version": 1},
       "net_settings": {"classes": [ncls("Default", 0.2, 0.3, []),
                                    ncls("MAINS", 2.4, 1.5, MAINS),
                                    ncls("POWER", 0.25, 1.0, POWER)], "meta": {"version": 2}},
       "pcbnew": {"last_paths": {}}, "schematic": {"legacy_lib_dir": "", "legacy_lib_list": []},
       "sheets": [], "text_variables": {}}
json.dump(pro, open(os.path.join(OUT, PROJ + '.kicad_pro'), 'w'), indent=2)

open(os.path.join(OUT, PROJ + '.kicad_dru'), 'w').write('''(version 1)
# Isolamento rinforzato 230 V: >= 6 mm tra rete e bassa tensione (rame e fori)
(rule "MAINS vs SELV"
  (condition "A.NetClass == 'MAINS' && B.NetClass != 'MAINS'")
  (constraint clearance (min 6mm))
  (constraint hole_clearance (min 6mm)))
# Rete verso bordo scheda e fresatura
(rule "MAINS vs bordo"
  (condition "A.NetClass == 'MAINS'")
  (constraint edge_clearance (min 3mm)))
# Distanza tra conduttori di rete (isolamento funzionale tra i poli)
(rule "MAINS L-N"
  (condition "A.NetClass == 'MAINS' && B.NetClass == 'MAINS'")
  (constraint clearance (min 2.4mm))
  (constraint hole_clearance (min 2.4mm)))
''')

# ---- custom footprint library ----
lib = os.path.join(OUT, 'carrier.pretty')
os.makedirs(lib, exist_ok=True)
import logo
lf = ['footprint', Q('Logo_oxid_20mm'), ['layer', 'F.Cu'], ['descr', Q('Logo oxid, serigrafia 20 mm')],
      ['attr', 'board_only', 'exclude_from_pos_files', 'exclude_from_bom'],
      ['fp_text', 'reference', Q('LOGO'), ['at', 0, 12], ['layer', 'F.SilkS'], 'hide',
       ['effects', ['font', ['size', 1, 1], ['thickness', 0.15]]]],
      ['fp_text', 'value', Q('Logo_oxid_20mm'), ['at', 0, 13.5], ['layer', 'F.Fab'], 'hide',
       ['effects', ['font', ['size', 1, 1], ['thickness', 0.15]]]]]
for poly in logo.polygons(20.0):
    lf.append(['fp_poly', ['pts'] + [['xy', round(x, 3), round(y, 3)] for x, y in poly],
               ['layer', 'F.SilkS'], ['width', 0], ['fill', 'solid']])
open(os.path.join(lib, 'Logo_oxid_20mm.kicad_mod'), 'w').write(dump(lf) + '\n')
for name, fn in footprints.CUSTOM.items():
    f = fn()
    f[0] = 'footprint'; f[1] = Q(name)
    open(os.path.join(lib, name + '.kicad_mod'), 'w').write(dump(f) + '\n')
open(os.path.join(OUT, 'fp-lib-table'), 'w').write(
    '(fp_lib_table\n  (lib (name "carrier")(type "KiCad")(uri "${KIPRJMOD}/carrier.pretty")(options "")(descr "Impronte progetto"))\n)\n')
print('nets', len(nets), 'parts', len(PARTS))
