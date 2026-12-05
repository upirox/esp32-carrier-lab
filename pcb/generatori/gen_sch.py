import json, os, sys
from sx import Q, dump, uid
from design import *

# di default scrive in generatori/generato (non sovrascrive il PCB sbrogliato in pcb/kicad)
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'generato')
PROJ = 'esp32c6-lab-carrier'
SYMUUID = json.load(open(os.path.join(OUT, '.symuuid.json')))
G = 2.54


def eff(size=1.27, hide=False, just=None):
    e = ['effects', ['font', ['size', size, size]]]
    if just:
        e.append(['justify'] + just.split())
    if hide:
        e.append('hide')
    return e


def stroke(w=0.254):
    return ['stroke', ['width', w], ['type', 'default'], ['color', 0, 0, 0, 0]]


# ---------- symbol definitions: name -> (graphics, pins[(num,name,x,y,angle)]) ----------
def two_pin(n1='~', n2='~'):
    return ([['rectangle', ['start', -1.016, -2.54], ['end', 1.016, 2.54], stroke(), ['fill', ['type', 'none']]]],
            [('1', n1, 0, 3.81, 270), ('2', n2, 0, -3.81, 90)])


def box(left, right, w=10.16):
    n = max(len(left), len(right), 1)
    h = n * G
    top = (n - 1) / 2 * G
    pins = []
    for i, (num, nm) in enumerate(left):
        pins.append((num, nm, -(w / 2 + G), round(top - i * G, 3), 0))
    for i, (num, nm) in enumerate(right):
        pins.append((num, nm, w / 2 + G, round(top - i * G, 3), 180))
    g = [['rectangle', ['start', -w / 2, top + G / 2 + 0.0], ['end', w / 2, top - h + G / 2], stroke(),
          ['fill', ['type', 'background']]]]
    return g, pins


def conn(n):
    return box([(str(i + 1), 'Pin_%d' % (i + 1)) for i in range(n)], [], 5.08)


SYMS = {
    'CONN2': conn(2), 'CONN3': conn(3), 'CONN4': conn(4), 'CONN7': conn(7), 'CONN14': conn(14), 'CONN15': conn(15),
    'FUSE': two_pin(), 'VARISTOR': two_pin(), 'C': two_pin(), 'CP': two_pin('+', '-'), 'R': two_pin(),
    'LED': two_pin('K', 'A'), 'D': two_pin('K', 'A'),
    'NMOS': box([('1', 'G')], [('3', 'D'), ('2', 'S')], 7.62),
    'PSU': box([('1', 'AC~'), ('2', 'AC~')], [('4', '+V'), ('3', '-V')], 12.7),
    'POWERBOOST': box([('1', 'USB'), ('2', 'BAT'), ('3', 'VS'), ('4', 'EN')],
                      [('8', '5V'), ('5', 'GND'), ('6', 'LBO'), ('7', 'GND')], 12.7),
    'DEVKIT': box([(str(i + 1), J1_LBL[i]) for i in range(16)],
                  [(str(17 + i), J3_LBL[i]) for i in range(16)], 15.24),
    'SWITCH': box([('2', 'COM')], [('1', 'ON'), ('3', 'NC')], 7.62),
    'MH': ([['rectangle', ['start', -2.54, 2.54], ['end', 2.54, -2.54], stroke(), ['fill', ['type', 'none']]]], []),
}
REFP = {'CONN2': 'J', 'CONN3': 'J', 'CONN4': 'J', 'CONN7': 'J', 'CONN14': 'J', 'CONN15': 'J', 'FUSE': 'F', 'VARISTOR': 'RV',
        'C': 'C', 'CP': 'C', 'R': 'R', 'LED': 'D', 'D': 'D', 'NMOS': 'Q', 'PSU': 'PS', 'POWERBOOST': 'U',
        'DEVKIT': 'U', 'MH': 'H', 'SWITCH': 'SW'}


def libsym(name, prefix='carrier:'):
    g, pins = SYMS[name]
    s = ['symbol', Q(prefix + name)]
    if name not in ('DEVKIT', 'POWERBOOST', 'PSU', 'NMOS', 'LED', 'D', 'CP', 'SWITCH'):
        s.append(['pin_names', ['offset', 0.254], 'hide'])
    else:
        s.append(['pin_names', ['offset', 0.508]])
    s += [['in_bom', 'yes'], ['on_board', 'yes'],
          ['property', Q('Reference'), Q(REFP[name]), ['id', 0], ['at', 0, 0, 0], eff()],
          ['property', Q('Value'), Q(name), ['id', 1], ['at', 0, 0, 0], eff()],
          ['property', Q('Footprint'), Q(''), ['id', 2], ['at', 0, 0, 0], eff(hide=True)],
          ['property', Q('Datasheet'), Q(''), ['id', 3], ['at', 0, 0, 0], eff(hide=True)],
          ['symbol', Q(name + '_0_1')] + g,
          ['symbol', Q(name + '_1_1')] + [
              ['pin', 'passive', 'line', ['at', x, y, a], ['length', G if abs(x) > 2 else 1.27],
               ['name', Q(nm), eff()], ['number', Q(num), eff()]] for num, nm, x, y, a in pins]]
    return s


# ---------- placement on A3 ----------
def gx(n): return round(n * G, 3)

POS = {
    # row 1: mains + PSU
    'J1': (12, 22), 'F1': (24, 22), 'F2': (30, 22), 'RV1': (36, 22), 'C1': (42, 22), 'PS1': (56, 22),
    'C2': (72, 22), 'C3': (78, 22), 'R1': (84, 22), 'D2': (90, 22),
    # row 2: UPS slot + sense
    'U2': (16, 50), 'JP1': (34, 50), 'J5': (46, 50), 'D1': (60, 50), 'R2': (68, 50), 'R3': (74, 50),
    'R4': (80, 50), 'R5': (86, 50), 'C4': (92, 50), 'D3': (98, 50), 'R6': (104, 50), 'J6': (118, 50), 'SW1': (134, 50),
    # row 3: DevKit + I/O
    'U1': (28, 88), 'J3': (64, 82), 'J8': (86, 88), 'J9': (110, 88),
    'H1': (130, 80), 'H2': (136, 80), 'H3': (142, 80), 'H4': (148, 80),
}

items = []
inst = []
for prt in PARTS:
    ref = prt['ref']; sym = prt['sym']; X, Y = (gx(v) for v in POS[ref])
    su = Q(SYMUUID[ref])
    g, pins = SYMS[sym]
    tall = max([abs(p[3]) for p in pins] + [2.54])
    fpid = '%s:%s' % prt['fp']
    two = len(pins) == 2 and pins[0][2] == 0
    rx, ry = (X + 2.54, Y - 1.27) if two else (X, Y - tall - 2.54)
    vx, vy = (X + 2.54, Y + 1.27) if two else (X, Y + tall + 2.54)
    s = ['symbol', ['lib_id', Q('carrier:' + sym)], ['at', X, Y, 0], ['unit', 1],
         ['in_bom', 'yes'], ['on_board', 'yes'], ['uuid', su],
         ['property', Q('Reference'), Q(ref), ['id', 0], ['at', rx, ry, 0], eff(just='left' if two else None)],
         ['property', Q('Value'), Q(prt['value']), ['id', 1], ['at', vx, vy, 0], eff(just='left' if two else None)],
         ['property', Q('Footprint'), Q(fpid), ['id', 2], ['at', X, Y, 0], eff(hide=True)],
         ['property', Q('Datasheet'), Q(''), ['id', 3], ['at', X, Y, 0], eff(hide=True)],
         ['property', Q('Note'), Q(prt['note']), ['id', 4], ['at', X, Y, 0], eff(hide=True)]]
    if prt['dnp']:
        s.append(['property', Q('DNP'), Q('opzionale'), ['id', 5], ['at', vx, vy + 2.54, 0],
                  eff(just='left' if two else None)])
    for num, nm, px, py, a in pins:
        s.append(['pin', Q(num), ['uuid', uid()]])
    items.append(s)
    inst.append(['path', Q('/' + su), ['reference', Q(ref)], ['unit', 1], ['value', Q(prt['value'])],
                 ['footprint', Q(fpid)]])
    # labels at pin ends
    for num, nm, px, py, a in pins:
        x, y = round(X + px, 3), round(Y - py, 3)
        net = prt['nets'].get(num)
        if not net:
            items.append(['no_connect', ['at', x, y], ['uuid', uid()]])
            continue
        la, just = {0: (180, 'right bottom'), 180: (0, 'left bottom'),
                    270: (90, 'left bottom'), 90: (270, 'right bottom')}[a]
        items.append(['label', Q(net), ['at', x, y, la], eff(just=just), ['uuid', uid()]])


def text(t, x, y, size=2.0):
    return ['text', Q(t), ['at', gx(x), gx(y), 0], eff(size, just='left bottom'), ['uuid', uid()]]


notes = [
    text('INGRESSO 230 VAC - fusibile su entrambi i poli (polarita\' indifferente)', 6, 13, 2.0),
    text('PS1: impronta doppia IRM-10-5 / HLK-5M05B - montarne UNO. Con UPS usare IRM-10-5 (2 A).', 6, 15, 1.5),
    text('Isolamento >= 6 mm tra rete e bassa tensione (regole in .kicad_dru, fresatura sotto F1/F2)', 6, 16.5, 1.5),
    text('UPS: PowerBoost 1000C a innesto (U2) oppure modulo generico su J5. Senza UPS chiudere JP1.', 6, 40, 2.0),
    text('Segnali SENSE su J6 da collegare con dupont al GPIO scelto: RETE (5V presente), VBAT/2, LBO (basso = batteria scarica)', 6, 42, 1.5),
    text('ESP32-C6-DevKitC-1 (Espressif) - doppia fila femmina per lato: interna DevKit, esterna dupont', 6, 66, 2.0),
    text('IO8, IO9, IO15 = strapping; IO12/IO13 = USB D-/D+ nativa. J8/J9 morsetti 3,5 mm opzionali.', 6, 68, 1.5),
]

sch = ['kicad_sch', ['version', 20211123], ['generator', 'eeschema'], ['uuid', uid()], ['paper', Q('A3')],
       ['title_block', ['title', Q('ESP32-C6 lab carrier con alimentatore 230V')], ['date', Q('2026-11-07')],
        ['rev', Q('1.0')]],
       ['lib_symbols'] + [libsym(n) for n in SYMS]] + notes + items + \
      [['sheet_instances', ['path', Q('/'), ['page', Q('1')]]], ['symbol_instances'] + inst]
open(os.path.join(OUT, PROJ + '.kicad_sch'), 'w').write(dump(sch) + '\n')

# standalone symbol library
lib = ['kicad_symbol_lib', ['version', 20211014], ['generator', 'kicad_symbol_editor']] + \
      [libsym(n, '') for n in SYMS]
open(os.path.join(OUT, 'carrier.kicad_sym'), 'w').write(dump(lib) + '\n')
open(os.path.join(OUT, 'sym-lib-table'), 'w').write(
    '(sym_lib_table\n  (lib (name "carrier")(type "KiCad")(uri "${KIPRJMOD}/carrier.kicad_sym")(options "")(descr "Simboli progetto"))\n)\n')
print('schematic ok', len(items))
