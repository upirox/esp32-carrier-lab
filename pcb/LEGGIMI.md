# ESP32-C6 Lab Carrier v1.2 — progetto KiCad (cartella `kicad/`)

Scheda portante per **ESP32-C6-DevKitC-1** (Espressif) con alimentatore 230 VAC → 5 V integrato,
doppia fila femmina per i dupont, morsetti opzionali e slot UPS.

Dimensioni: **92 × 122,5 mm**, 2 layer, 4 fori M3 agli angoli (4 mm dal bordo).

## File
| File | Contenuto |
|---|---|
| `esp32c6-lab-carrier.kicad_pro` | Progetto con le classi di net (MAINS, POWER, Default) |
| `esp32c6-lab-carrier.kicad_sch` | Schema elettrico, con collegamenti tramite etichette di net |
| `esp32c6-lab-carrier.kicad_pcb` | PCB **sbrogliata**, con piano di massa e DRC pulito: è la versione inviata a JLCPCB (formato KiCad 10) |
| `esp32c6-lab-carrier.kicad_dru` | Regole DRC: 6 mm tra rete e bassa tensione, 2,4 mm tra i due poli di rete |
| `carrier.pretty/`, `carrier.kicad_sym` | Impronte e simboli custom (alimentatore doppio, zoccolo DevKit, PowerBoost) |
| `BOM.csv` | Distinta componenti (separatore `;`) |
| `../immagini/` | Anteprime di piazzamento, schema e sbroglio |

Novità v1.1: tolti Q1/R7/R8 e il segnale UPS_OFF (SENSE ora a 3 pin), tolta la scritta di pericolo, aggiunto il logo.
Novità v1.2: interruttore a levetta SW1 (E-Switch 100SP1T2B4M6QE, 5 A) sul bordo destro, sulla linea 5 V dopo UPS/JP1: spegne DevKit e morsetto J3, l'UPS continua a caricare la batteria. D1 ora è un B340A (SMA).

Schema, simboli e impronte sono in formato KiCad 6; il PCB sbrogliato è salvato con KiCad 10, quindi serve KiCad 10 o successivo per aprirlo.

## Disposizione
- **In alto a sinistra, zona 230 V** (bordata in serigrafia): J1 "~ ~" non polarizzato, F1 e F2 (T1A, uno per polo),
  RV1 10D471K, C1 X2 opzionale. Sotto c'è una **fresatura** di separazione.
- **PS1**: impronta doppia **IRM-10-5 / HLK-5M05B**, si monta un solo modulo. Con l'UPS serve l'IRM-10-5 (2 A).
- **Uscita 5 V**: C2 470 µF + C3 100 nF, LED di presenza.
- **Slot UPS**: PowerBoost 1000C a innesto (U2), oppure modulo generico sul morsetto J5
  (IN+ GND OUT+ GND BAT LBO EN). **Senza UPS chiudi il jumper JP1.**
- **SENSE (J6)**, da collegare con un dupont al GPIO che preferisci:
  - RETE: 3,0 V quando c'è la rete
  - VBAT: tensione batteria divisa per 2
  - LBO: va a 0 quando la batteria è scarica
- **DevKit**: l'antenna sporge dal bordo sinistro. Le USB sono verso destra e davanti hanno solo componenti bassi.
  Le file interne tengono la DevKit, quelle esterne servono per i dupont; le etichette dei pin sono in serigrafia.
- **Logo oxid** in serigrafia (20 mm) a destra della DevKit; c'è anche come impronta `carrier:Logo_oxid_20mm`.
- **SW1 ON/OFF 5V** sul bordo destro: la leva sporge di circa 5 mm dal bordo, per uscire da un foro nel case.
- **J8/J9**: morsetti GPIO opzionali, passo 3,5 mm. **J3**: uscite 5V/3V3/GND, passo 5,08 mm.

## Sbroglio
Fatto con Freerouting e completato a mano: piste di rete corte e dirette, piano di massa su entrambi i lati solo nella zona
a bassa tensione, niente rame sotto l'antenna e sotto l'alimentatore. Il DRC con le regole del `.kicad_dru` è pulito
(l'unico avviso residuo, `starved_thermal` su C4, si può escludere).

## Note di montaggio e verifiche
- **ESP32-C6-DevKitC-1**: ho preso le quote dal layout Espressif v1.2 (file a 22,86 mm, primo pin a 12,12 mm dal lato USB).
  Prova la posizione dei pin stampando la PCB in scala 1:1 e appoggiandoci la scheda.
- **HLK-5M05B**: piedinatura presa dalle impronte HLK-5M05 (serie 5M, stesse dimensioni e pin). Controlla sul datasheet della versione "B".
- **PowerBoost 1000C**: coordinate prese dai file di Adafruit (Rev B). I pin maschio vanno saldati **sotto** il PowerBoost,
  con i componenti verso l'alto. Si fissa con distanziali M2,5 nei due fori.
- Con un condensatore X2 (C1) maggiore di 100 nF serve una resistenza di scarica.
