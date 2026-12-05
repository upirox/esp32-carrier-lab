"""Custom footprints + loader for KiCad library footprints."""
import math, os
from sx import Q, parse, find, findall

# libreria ufficiale KiCad delle impronte (git clone https://gitlab.com/kicad/libraries/kicad-footprints)
LIB = os.environ.get('KICAD_FOOTPRINTS', '/usr/share/kicad/footprints')


def _arc_to_lines(node):
    """Old-style fp_arc (start=centre, end, angle) -> list of fp_line."""
    c = find(node, 'start'); e = find(node, 'end'); a = find(node, 'angle')
    layer = find(node, 'layer'); w = find(node, 'width')
    cx, cy, ex, ey, ang = float(c[1]), float(c[2]), float(e[1]), float(e[2]), float(a[1])
    r = math.hypot(ex - cx, ey - cy); a0 = math.atan2(ey - cy, ex - cx)
    n = max(2, int(abs(ang) / 15) + 1)
    pts = [(cx + r * math.cos(a0 + math.radians(ang) * i / n), cy + r * math.sin(a0 + math.radians(ang) * i / n))
           for i in range(n + 1)]
    return [['fp_line', ['start', round(pts[i][0], 4), round(pts[i][1], 4)],
             ['end', round(pts[i + 1][0], 4), round(pts[i + 1][1], 4)], layer, w] for i in range(n)]


def load(lib, name):
    path = os.path.join(LIB, lib + '.pretty', name + '.kicad_mod')
    fp = parse(open(path).read())
    out = ['footprint', Q(lib + ':' + name)]
    for c in fp[2:]:
        if isinstance(c, list) and c[0] == 'fp_arc' and find(c, 'angle'):
            out += _arc_to_lines(c)
        elif isinstance(c, list) and c[0] in ('tedit',):
            continue
        else:
            out.append(c)
    return out


def _line(x1, y1, x2, y2, layer, w=0.12):
    return ['fp_line', ['start', x1, y1], ['end', x2, y2], ['layer', layer], ['width', w]]


def _rect(x1, y1, x2, y2, layer, w=0.12):
    return [_line(x1, y1, x2, y1, layer, w), _line(x2, y1, x2, y2, layer, w),
            _line(x2, y2, x1, y2, layer, w), _line(x1, y2, x1, y1, layer, w)]


def _text(kind, txt, x, y, layer, size=1.0, th=0.15, hide=False, angle=0):
    t = ['fp_text', kind, Q(txt), ['at', x, y] + ([angle] if angle else []), ['layer', layer]]
    if hide:
        t.append('hide')
    t.append(['effects', ['font', ['size', size, size], ['thickness', th]]])
    return t


def _tht(num, x, y, size, drill, shape='circle'):
    return ['pad', Q(num), 'thru_hole', shape, ['at', x, y], ['size', size, size], ['drill', drill],
            ['layers', '*.Cu', '*.Mask']]


def _hdr(name, descr):
    return ['footprint', Q('carrier:' + name), ['layer', 'F.Cu'], ['descr', Q(descr)],
            ['attr', 'through_hole']]


def psu_combo():
    f = _hdr('PSU_MeanWell_IRM-10_HiLink_HLK-5M05',
             'Impronta combinata Mean Well IRM-10-xx (45,7x25,4) e Hi-Link HLK-5M05/5M05B (38x23). '
             'Montarne solo uno. Ingresso AC non polarizzato.')
    f += [_text('reference', 'PS1', 19, -12.6, 'F.SilkS'), _text('value', 'IRM-10-5/HLK-5M05B', 19, 0, 'F.Fab')]
    # pads: 1=AC (shared), 2=AC, 3=-V, 4=+V
    f += [_tht('1', 0, 0, 3.0, 1.5, 'rect'), _tht('2', 0, 10.75, 3.0, 1.5),
          _tht('3', 38.5, 10.75, 3.0, 1.5), _tht('4', 38.5, 2.75, 3.0, 1.5),
          _tht('2', 0, 6.0, 2.4, 1.2), _tht('3', 33.6, -6.0, 2.4, 1.2), _tht('4', 33.6, 12.0, 2.4, 1.2)]
    f += _rect(-3.6, -11.2, 42.1, 14.2, 'F.SilkS')              # IRM-10 body
    f += _rect(-2.2, -8.5, 35.8, 14.5, 'F.Fab', 0.1)            # HLK-5M05 body
    f += _rect(-3.6, -11.2, 42.1, 14.2, 'F.Fab', 0.1)
    f += _rect(-3.85, -11.45, 42.35, 14.75, 'F.CrtYd', 0.05)
    f += [_text('user', '~', 2.6, 0, 'F.SilkS', 1.2), _text('user', '~', 2.6, 8.4, 'F.SilkS', 1.2),
          _text('user', '+V', 38.5, 0.2, 'F.SilkS', 0.9), _text('user', '-V', 38.5, 13.2, 'F.SilkS', 0.9),
          _text('user', 'HLK+', 33.6, 9.7, 'F.SilkS', 0.7), _text('user', 'HLK-', 33.6, -8.3, 'F.SilkS', 0.7),
          _text('user', 'IRM-10-5  o  HLK-5M05B', 19, 2.5, 'F.SilkS', 1.2),
          _text('user', 'con UPS: solo IRM-10-5', 19, 5.0, 'F.SilkS', 0.9)]
    return f


def devkit_socket():
    """ESP32-C6-DevKitC-1: origin = antenna end of DevKit PCB, centre line. Antenna points to -x.
    Inner rows (+-11.43) hold the DevKit, outer rows (+-13.97) are for dupont wires."""
    from design import J1_LBL, J3_LBL
    f = _hdr('ESP32-C6-DevKitC-1_Socket_Dupont',
             'Zoccolo ESP32-C6-DevKitC-1 (2x16, file a 22,86 mm) con fila parallela per dupont. '
             'Pad 1-16 = J1, 17-32 = J3 (numerazione Espressif).')
    f += [_text('reference', 'U1', 26, -2, 'F.Fab'), _text('value', 'ESP32-C6-DevKitC-1', 26, 2, 'F.Fab')]
    for k in range(16):
        x = 1.58 + k * 2.54
        shape = 'rect' if k == 0 else 'circle'
        for y in (11.43, 13.97):
            f.append(_tht(str(1 + k), x, y, 1.7, 1.0, shape))       # J1 bottom
            f.append(_tht(str(17 + k), x, -y, 1.7, 1.0, shape))     # J3 top
        f.append(_text('user', J3_LBL[k], x, -16.1, 'F.SilkS', 0.8, 0.13))
        f.append(_text('user', J1_LBL[k], x, 16.1, 'F.SilkS', 0.8, 0.13))
    x0, x1 = 1.58 - 1.27, 1.58 + 15 * 2.54 + 1.27
    for s in (1, -1):
        f += _rect(x0, s * 10.16, x1, s * 15.24, 'F.SilkS')
    f += _rect(0, -12.7, 51.8, 12.7, 'F.Fab', 0.1)                 # DevKit PCB
    f += _rect(-6.4, -10.8, 0, 10.8, 'F.Fab', 0.1)                 # antenna overhang
    f += [_text('user', 'ESP32-C6-DevKitC-1', 22, -3, 'F.SilkS', 1.2),
          _text('user', '<- ANTENNA fuori scheda', 22, 0, 'F.SilkS', 1.0),
          _text('user', 'USB ->', 46, 3, 'F.SilkS', 1.0)]
    f += _rect(-6.65, -15.5, 52.05, 15.5, 'F.CrtYd', 0.05)
    return f


def powerboost():
    """Adafruit PowerBoost 1000C (Rev B) seen from top, origin = top-left corner of its PCB."""
    f = _hdr('Adafruit_PowerBoost_1000C_Socket',
             'Slot Adafruit PowerBoost 1000C: header 1x8 (USB BAT VS EN GND LBO GND 5V), fori M2,5. '
             'Coordinate da Adafruit-PowerBoost-1000C Rev B.brd')
    f += [_text('reference', 'U2', 18, 8, 'F.SilkS'), _text('value', 'PowerBoost 1000C', 18, 11, 'F.Fab')]
    names = ['USB', 'BAT', 'VS', 'EN', 'G', 'LBO', 'G', '5V']
    for i in range(8):
        x = 12.827 + i * 2.54
        f.append(_tht(str(i + 1), x, 21.59, 1.7, 1.0, 'rect' if i == 0 else 'circle'))
        f.append(_text('user', names[i], x, 19.2, 'F.SilkS', 0.7, 0.12))
    for (x, y) in ((2.54, 2.54), (2.54, 20.32)):
        f.append(['pad', Q(''), 'np_thru_hole', 'circle', ['at', x, y], ['size', 2.7, 2.7], ['drill', 2.7],
                  ['layers', '*.Cu', '*.Mask']])
    f += _rect(0, 0, 36.068, 22.86, 'F.SilkS')
    f += _rect(11.5, 20.3, 31.4, 22.9, 'F.SilkS')
    f += [_text('user', 'UPS: PowerBoost 1000C (opz.)', 18, 5, 'F.SilkS', 1.0),
          _text('user', 'batteria 18650 protetta ->JST', 18, 14, 'F.SilkS', 0.8)]
    f += _rect(-0.25, -0.25, 36.32, 23.11, 'F.CrtYd', 0.05)
    return f


CUSTOM = {'PSU_MeanWell_IRM-10_HiLink_HLK-5M05': psu_combo,
          'ESP32-C6-DevKitC-1_Socket_Dupont': devkit_socket,
          'Adafruit_PowerBoost_1000C_Socket': powerboost}


def toggle():
    f = load('Digikey', 'Toggle_Switch_100SP1T2B4M6QE')
    f[1] = Q('carrier:Toggle_Switch_100SP1T2B4M6QE')
    return f


CUSTOM['Toggle_Switch_100SP1T2B4M6QE'] = toggle


def get(lib, name):
    if lib == 'carrier':
        return CUSTOM[name]()
    return load(lib, name)
