"""Design data: parts, placement, nets for the ESP32-C6 lab carrier."""

W, H = 92.0, 122.5          # board size (mm)
YC = 94.0                   # DevKit centre line
XA = 1.5                    # DevKit antenna-end x (antenna overhangs left edge)
YT = YC - 21.04             # top GPIO terminal row (wires enter from above)
YB = YC + 23.5              # bottom GPIO terminal row (wires enter from board edge)

# ESP32-C6-DevKitC-1 headers (Espressif numbering, pin 1 at antenna end)
J1 = ['+3V3', 'RST', 'IO4', 'IO5', 'IO6', 'IO7', 'IO0', 'IO1', 'IO8', 'IO10',
      'IO11', 'IO2', 'IO3', '+5V_DK', 'GND', None]
J1_LBL = ['3V3', 'RST', '4', '5', '6', '7', '0', '1', '8', '10', '11', '2', '3', '5V', 'G', 'NC']
J3 = ['GND', 'IO16_TX', 'IO17_RX', 'IO15', 'IO23', 'IO22', 'IO21', 'IO20', 'IO19',
      'IO18', 'IO9', 'GND', 'IO13_USB_DP', 'IO12_USB_DN', 'GND', None]
J3_LBL = ['G', 'TX', 'RX', '15', '23', '22', '21', '20', '19', '18', '9', 'G', '13', '12', 'G', 'NC']

# GPIO screw terminals (optional), listed left -> right on the board
TOP_TERM = ['GND', 'IO16_TX', 'IO17_RX', 'IO15', 'IO23', 'IO22', 'IO21', 'IO20', 'IO19',
            'IO18', 'IO9', 'IO13_USB_DP', 'IO12_USB_DN', 'GND']
TOP_TERM_LBL = ['G', 'TX', 'RX', '15', '23', '22', '21', '20', '19', '18', '9', '13', '12', 'G']
BOT_TERM = ['+3V3', 'RST', 'IO4', 'IO5', 'IO6', 'IO7', 'IO0', 'IO1', 'IO8', 'IO10', 'IO11',
            'IO2', 'IO3', '+5V_DK', 'GND']
BOT_TERM_LBL = ['3V3', 'RST', '4', '5', '6', '7', '0', '1', '8', '10', '11', '2', '3', '5V', 'G']

MAINS = ['AC1_IN', 'AC2_IN', 'AC1', 'AC2']
POWER = ['GND', '+5V_PSU', '+5V', '+5V_SW', '+5V_DK', '+3V3', 'VBAT']

TB = 'TerminalBlock_Phoenix'


def p(ref, value, sym, fp, at, nets, note='', dnp=False, sch=None):
    return dict(ref=ref, value=value, sym=sym, fp=fp, at=at, nets=nets, note=note, dnp=dnp, sch=sch)


PARTS = [
    # ---------------- 230 V input ----------------
    p('J1', 'AC 230V', 'CONN2', (TB, 'TerminalBlock_Phoenix_MKDS-1,5-2-5.08_1x02_P5.08mm_Horizontal'),
      (5.2, 15.0, 270), {'1': 'AC1_IN', '2': 'AC2_IN'}, 'Morsetto 2 poli passo 5,08 mm, 250 V'),
    p('F1', 'T1A 250V', 'FUSE', ('Fuse', 'Fuseholder_TR5_Littelfuse_No560_No460'),
      (15.0, 13.0, 0), {'1': 'AC1_IN', '2': 'AC1'}, 'Fusibile TR5 ritardato 1 A + zoccolo TR5'),
    p('F2', 'T1A 250V', 'FUSE', ('Fuse', 'Fuseholder_TR5_Littelfuse_No560_No460'),
      (15.0, 24.5, 0), {'1': 'AC2_IN', '2': 'AC2'}, 'Fusibile TR5 ritardato 1 A + zoccolo TR5'),
    p('RV1', '10D471K', 'VARISTOR', ('Varistor', 'RV_Disc_D12mm_W4.5mm_P7.5mm'),
      (26.0, 14.0, 270), {'1': 'AC1', '2': 'AC2'}, 'Varistore 10 mm 470 V (300 VAC)'),
    p('C1', '100nF X2', 'C', ('Capacitor_THT', 'C_Rect_L13.0mm_W5.0mm_P10.00mm_FKS3_FKP3_MKS4'),
      (30.4, 13.5, 270), {'1': 'AC1', '2': 'AC2'}, 'Opzionale: condensatore X2 305 VAC passo 10 mm', dnp=True),
    p('PS1', 'IRM-10-5 / HLK-5M05B', 'PSU', ('carrier', 'PSU_MeanWell_IRM-10_HiLink_HLK-5M05'),
      (37.0, 13.2, 0), {'1': 'AC1', '2': 'AC2', '3': 'GND', '4': '+5V_PSU'},
      'Montare UNO dei due. Con UPS usare IRM-10-5 (2 A)'),
    # ---------------- 5 V output ----------------
    p('C2', '470uF 10V', 'CP', ('Capacitor_THT', 'CP_Radial_D8.0mm_P3.50mm'),
      (85.0, 20.0, 90), {'1': '+5V_PSU', '2': 'GND'}, 'Elettrolitico low-ESR 105 C'),
    p('C3', '100nF', 'C', ('Capacitor_SMD', 'C_0805_2012Metric'),
      (84.5, 26.0, 0), {'1': '+5V_PSU', '2': 'GND'}, 'X7R 0805'),
    p('R1', '1k', 'R', ('Resistor_SMD', 'R_0805_2012Metric'), (81.4, 9.5, 0),
      {'1': '+5V_PSU', '2': 'LED_A'}, '0805'),
    p('D2', 'LED verde', 'LED', ('LED_SMD', 'LED_0805_2012Metric'), (81.4, 12.5, 0),
      {'1': 'GND', '2': 'LED_A'}, 'LED 0805, presenza 5 V'),
    # ---------------- UPS slot ----------------
    p('U2', 'PowerBoost 1000C', 'POWERBOOST', ('carrier', 'Adafruit_PowerBoost_1000C_Socket'),
      (3.0, 39.0, 0), {'1': '+5V_PSU', '2': 'VBAT', '4': 'UPS_EN', '5': 'GND', '6': 'UPS_LBO',
                       '7': 'GND', '8': '+5V'},
      'Opzionale. Header femmina 1x8 2,54 mm; PowerBoost con pin maschio sotto. Distanziali M2,5', dnp=True),
    p('JP1', 'BYPASS UPS', 'CONN2', ('Connector_PinHeader_2.54mm', 'PinHeader_1x02_P2.54mm_Vertical'),
      (44.0, 41.0, 0), {'1': '+5V_PSU', '2': '+5V'}, 'Pin header 1x2 + jumper: CHIUSO se non c\'e\' UPS'),
    p('J5', 'UPS esterno', 'CONN7', (TB, 'TerminalBlock_Phoenix_PT-1,5-7-3.5-H_1x07_P3.50mm_Horizontal'),
      (86.5, 62.0, 90), {'1': '+5V_PSU', '2': 'GND', '3': '+5V', '4': 'GND', '5': 'VBAT',
                         '6': 'UPS_LBO', '7': 'UPS_EN'},
      'Opzionale: modulo UPS generico (IN+, GND, OUT+, GND, BAT, LBO, EN)', dnp=True),
    p('D1', 'SS34', 'D', ('Diode_SMD', 'D_SMA'), (50.0, 46.0, 0),
      {'1': '+5V_DK', '2': '+5V_SW'}, 'Schottky 3 A 40 V SMA (B340A): protegge da ritorno USB'),
    p('R2', '10k', 'R', ('Resistor_SMD', 'R_0805_2012Metric'), (55.0, 40.0, 0),
      {'1': '+5V_PSU', '2': 'SNS_MAINS'}, 'Partitore rete presente'),
    p('R3', '15k', 'R', ('Resistor_SMD', 'R_0805_2012Metric'), (55.0, 43.0, 0),
      {'1': 'SNS_MAINS', '2': 'GND'}, '5 V -> 3,0 V'),
    p('R4', '100k', 'R', ('Resistor_SMD', 'R_0805_2012Metric'), (60.5, 40.0, 0),
      {'1': 'VBAT', '2': 'SNS_VBAT'}, 'Partitore batteria 1:2'),
    p('R5', '100k', 'R', ('Resistor_SMD', 'R_0805_2012Metric'), (60.5, 43.0, 0),
      {'1': 'SNS_VBAT', '2': 'GND'}, ''),
    p('C4', '100nF', 'C', ('Capacitor_SMD', 'C_0805_2012Metric'), (60.5, 46.0, 0),
      {'1': 'SNS_VBAT', '2': 'GND'}, 'Filtro ADC'),
    p('D3', 'BAT54', 'D', ('Diode_SMD', 'D_SOD-323'), (66.0, 40.0, 0),
      {'1': 'UPS_LBO', '2': 'SNS_LBO'}, 'Traslatore LBO (4,2 V) -> 3,3 V'),
    p('R6', '10k', 'R', ('Resistor_SMD', 'R_0805_2012Metric'), (66.0, 43.0, 0),
      {'1': '+3V3', '2': 'SNS_LBO'}, 'Pull-up'),
    p('J6', 'SENSE', 'CONN3', ('Connector_PinHeader_2.54mm', 'PinHeader_1x03_P2.54mm_Vertical'),
      (86.0, 101.5, 0), {'1': 'SNS_MAINS', '2': 'SNS_VBAT', '3': 'SNS_LBO'},
      'Da collegare con dupont al GPIO scelto'),
    # ---------------- DevKit + I/O ----------------
    p('U1', 'ESP32-C6-DevKitC-1', 'DEVKIT', ('carrier', 'ESP32-C6-DevKitC-1_Socket_Dupont'),
      (XA, YC, 0), {}, '4x header femmina 1x16 2,54 mm (o 2x 2x16)'),
    p('J3', 'USCITE 5V/3V3', 'CONN4', (TB, 'TerminalBlock_Phoenix_MKDS-1,5-4-5.08_1x04_P5.08mm_Horizontal'),
      (86.0, 96.5, 90), {'1': '+5V_SW', '2': 'GND', '3': '+3V3', '4': 'GND'}, 'Morsetto passo 5,08 mm'),
    p('SW1', 'ON/OFF 5V', 'SWITCH', ('carrier', 'Toggle_Switch_100SP1T2B4M6QE'),
      (77.0, 66.6, 270), {'2': '+5V', '1': '+5V_SW'},
      'Levetta ad angolo retto E-Switch 100SP1T2B4M6QE, 5 A: spegne DevKit e uscite, l\'UPS continua a caricare'),
    p('J8', 'GPIO lato TX', 'CONN14', (TB, 'TerminalBlock_Phoenix_PT-1,5-14-3.5-H_1x14_P3.50mm_Horizontal'),
      (10.0 + 13 * 3.5, YT, 180), {}, 'Opzionale: morsetto passo 3,5 mm', dnp=True),
    p('J9', 'GPIO lato 3V3', 'CONN15', (TB, 'TerminalBlock_Phoenix_PT-1,5-15-3.5-H_1x15_P3.50mm_Horizontal'),
      (10.0, YB, 0), {}, 'Opzionale: morsetto passo 3,5 mm', dnp=True),
]

# DevKit nets: pads 1..16 = J1, 17..32 = J3
dk = PARTS[[x['ref'] for x in PARTS].index('U1')]
for i, n in enumerate(J1):
    if n:
        dk['nets'][str(i + 1)] = n
for i, n in enumerate(J3):
    if n:
        dk['nets'][str(17 + i)] = n
j8 = PARTS[[x['ref'] for x in PARTS].index('J8')]
for n in range(1, 15):           # rotated 180: pin1 is rightmost
    j8['nets'][str(n)] = TOP_TERM[14 - n]
j9 = PARTS[[x['ref'] for x in PARTS].index('J9')]
for n in range(1, 16):
    j9['nets'][str(n)] = BOT_TERM[n - 1]

for i, (x, y) in enumerate([(4, 4), (W - 4, 4), (4, H - 4), (W - 4, H - 4)]):
    PARTS.append(p('H%d' % (i + 1), 'M3', 'MH', ('MountingHole', 'MountingHole_3.2mm_M3'), (x, y, 0), {},
                   'Foro M3 fissaggio'))
