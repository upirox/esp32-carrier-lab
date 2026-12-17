# ESP32 Carrier Lab

Scheda portante da laboratorio per **ESP32-C6-DevKitC-1** con alimentatore **230 V → 5 V integrato**,
doppia fila di header femmina per i dupont, morsetti a vite, slot **UPS** (Adafruit PowerBoost 1000C o modulo generico)
e scatole stampabili in 3D (OpenSCAD).

![Sbroglio della PCB](pcb/immagini/sbroglio.png)

> ⚠️ **La scheda lavora a 230 V.** Montaggio, collaudo e uso sono a tuo rischio. Non toccare la zona di rete con la
> scheda collegata, collauda sempre sotto un interruttore differenziale e usa la scatola con la copertura della zona 230 V.

## Contenuto

| Cartella | Cosa c'è |
|---|---|
| [`pcb/kicad/`](pcb/kicad) | Progetto KiCad: schema, PCB sbrogliata (inviata a JLCPCB), regole DRC, simboli e impronte custom |
| [`pcb/LEGGIMI.md`](pcb/LEGGIMI.md) | Descrizione della scheda, disposizione e note di montaggio |
| [`pcb/BOM.csv`](pcb/BOM.csv) | Distinta componenti |
| [`pcb/generatori/`](pcb/generatori) | Script Python che generano schema e piazzamento (base non sbrogliata) |
| [`ordini/`](ordini) | Carrelli DigiKey in CSV (componenti base e opzionali) |
| [`case/v1/`](case/v1) | Scatola v1: coperchio fisso con sportello, code di rondine per le breadboard sui lati |
| [`case/v2/`](case/v2) | Scatola v2: coperchio-vassoio a cerniera per le breadboard, culle per 2 × 18650, copertura fissa 230 V |
| [`case/strumenti/`](case/strumenti) | Script di controllo e disegni di verifica |
| [`esphome/`](esphome) | Configurazione ESPHome di esempio (SHT45 + LED RGB della DevKit) |

## La scheda (v1.2)

- **92 × 122,5 mm**, 2 layer, 4 fori M3 agli angoli.
- **Ingresso 230 V non polarizzato** (J1), un fusibile T1A per polo, varistore 10D471K, condensatore X2 opzionale.
  Isolamento rinforzato ≥ 6 mm tra rete e bassa tensione, con fresatura.
- **Alimentatore**: impronta doppia per **Mean Well IRM-10-5** oppure **Hi-Link HLK-5M05B**.
- **DevKit** su header femmina con una seconda fila per i dupont; morsetti GPIO opzionali a passo 3,5 mm (J8, J9).
- **Slot UPS**: PowerBoost 1000C a innesto o saldato (U2), oppure modulo generico sul morsetto J5.
  **Senza UPS il jumper JP1 va chiuso; con l'UPS va lasciato aperto.**
- **SENSE (J6)**: presenza rete, tensione batteria (÷2) e LBO, da collegare ai GPIO con un dupont.
  D3 e R6 (LBO) sono opzionali: la tensione batteria su VBAT basta.
- **SW1**: interruttore a levetta sui 5 V verso la DevKit; D1 permette di tenere collegati insieme USB e rete.
- Logo *oxid* in serigrafia.

### Note dal primo montaggio (per la prossima revisione)

- **Morsetti GPIO e PowerBoost**: la fila di morsetti a vite della DevKit dal lato del PowerBoost è troppo vicina
  al suo pettine, e con l'UPS montato è scomoda da usare. Sulle schede con UPS si usano di fatto i dupont;
  per i progetti che usano i morsetti conviene una carrier senza UPS (JP1 chiuso).
  Nella prossima revisione: allontanare U2 dai morsetti, oppure spostarlo sull'altro lato.
- **Spegnimento della batteria**: il PowerBoost si accende appena vede la batteria e non c'è un interruttore.
  Per spegnerlo basta collegare **EN a GND** sul morsetto J5 (posizione 7 → posizione 4) con un ponticello o un
  microswitch; conviene farlo prima di innestare il PowerBoost o collegare la batteria, così non lo si inserisce
  sotto tensione. Nella prossima revisione: impronta per un interruttore EN–GND sulla scheda.

### Riprodurre o modificare

Apri `pcb/kicad/esp32c6-lab-carrier.kicad_pro` con **KiCad 10** (il PCB sbrogliato è salvato in quel formato).
Per i Gerber usa una cartella relativa, per esempio `gerber/`.

Gli script in `pcb/generatori/` ricreano schema e piazzamento di partenza (non sbrogliati) in `pcb/generatori/generato/`.
Servono Python 3 e la libreria ufficiale delle impronte KiCad:

```sh
export KICAD_FOOTPRINTS=/percorso/kicad-footprints
cd pcb/generatori
python3 gen_pcb.py && python3 gen_sch.py
```

`design.py` contiene componenti, posizioni e collegamenti: per una variante con un'altra DevKit
si cambia soprattutto lo zoccolo e la piedinatura.

## Scatole (OpenSCAD)

Ogni scatola è un singolo file `.scad` con tutti i parametri in cima. Imposta `part`, premi F6 ed esporta l'STL.
Per esportare tutte le parti in un colpo solo (un STL per parte, in una cartella `stl/` accanto al `.scad`):

```sh
cd case/strumenti
./esporta_stl.sh ../v3/esp32c6-lab-carrier-case-v3.scad base lid cover leg
```

I file `.scad` sono generati dagli script `gen_case*.py` accanto, che prendono le coordinate dalla PCB e il logo
da `pcb/generatori/`.

**v1** — [`case/v1/esp32c6-lab-carrier-case.scad`](case/v1/esp32c6-lab-carrier-case.scad)
- parti: `base`, `lid`, `hatch`;
- presa IEC C8 a flangia (viti M2 con dado imprigionato), vano per una 18650 o un portabatterie;
- code di rondine per le breadboard su tre lati, provate con i campioni `dovetail-test*.scad` (scelta: B −5);
- sportello con le etichette dei GPIO e finestra d'ispezione; coperchio con viti M2 e dadi imprigionati.

**v2** — [`case/v2/esp32c6-lab-carrier-case-v2.scad`](case/v2/esp32c6-lab-carrier-case-v2.scad)
- parti: `base`, `lid`, `cover`, `clamp`, `knob` (×2), `leg` (×2) (anteprime: `all`, `open`);
- +5 mm tra PCB e vano batteria; **culle per 2 × 18650 in parallelo** con contatti a piastrina 13 × 11 mm
  con linguetta a saldare (molla per il −, cupola per il +), montati con la linguetta verso l'alto;
- **coperchio-vassoio a cerniera** sul lato dell'antenna (perno in filamento da 1,75 mm): aperto a 180° appoggia
  su una battuta e diventa il piano per una **breadboard doppia 165 × 90 mm**;
- la breadboard entra sotto due dentini (lato cerniera e lato corto verso la batteria) e viene spinta e trattenuta
  da una **barra di serraggio** sul lato corto opposto, con inserti a caldo M3 (6 × Ø5) e due pomelli
  per viti **M3 × 20 a testa esagonale**; allentando i pomelli la barra arretra di 5 mm e la breadboard si sfila
  senza smontarla;
- **copertura fissa della zona 230 V**, che resta montata anche con il coperchio aperto;
- chiusura con due viti M2 × 10 su **inserti filettati M2 in ottone**, montati a caldo in cima alle colonnine;
- due **gambe ribaltabili** imperniate (vite M3 su inserto a caldo) sulla faccia esterna del bordo libero del
  coperchio: a scatola chiusa stanno coricate lungo il bordo, a coperchio aperto si girano di 90° fino al tavolo
  contro un fermo, così con la breadboard montata la scatola non si ribalta;
- cavo batteria → PowerBoost sotto la PCB, lontano dalla zona di rete (vedi `v2_fili_batteria.png`).

![Scatola v2](case/v2/v2_schema.png)

**Batterie**: le due 18650 vanno **in parallelo** (il PowerBoost lavora con una sola cella), uguali tra loro e portate
alla stessa tensione prima di inserirle.

**v3 (senza UPS)** — [`case/v3/esp32c6-lab-carrier-case-v3.scad`](case/v3/esp32c6-lab-carrier-case-v3.scad)
Variante della v2 per le carrier senza PowerBoost (JP1 chiuso), con le stesse dimensioni esterne:
- parti: `base`, `lid`, `cover`, `leg` (×2), `oled_test` (prova del display) (anteprime: `all`, `open`);
- **niente culle 18650**: al loro posto un vano libero, aperto verso la PCB oltre la copertura 230 V;
  la presa C8 resta sulla parete destra, chiusa nel suo vanetto sotto la copertura;
- **display OLED SSD1306 0,96" (128 × 64, SPI)** sulla parete frontale (lato SW1), nel vano libero, con lo stesso
  montaggio della placca di [esp32-nuki-fingerprint](https://github.com/upirox/esp32-nuki-fingerprint): finestra
  23 × 12,5 svasata verso l'esterno e quattro colonnine Ø4 alte 1,7 mm (il vetro) con piolo Ø1,7 nei fori della
  scheda (interasse 22 × 21,6, misurato sul modulo). Cavi con dupont volanti. Prova veloce: [`case/v3/oled-test-frame.scad`](case/v3/oled-test-frame.scad), stampato piatto;
- **niente pretranciati tondi** sul lato sinistro (resta la feritoia dei morsetti J9);
- **coperchio senza fissaggio della breadboard**: niente dentini, barra e pomelli; la breadboard 165 × 90 si incolla
  sul fondo del vassoio con il suo adesivo;
- cerniera, copertura 230 V, chiusura con inserti M2 e gambe ribaltabili come la v2.

![Scatola v3](case/v3/v3_schema.png)

## ESPHome

[`esphome/carrier-c6-sht45-led.yaml`](esphome/carrier-c6-sht45-led.yaml): SHT45 su I²C (GPIO21/22) e LED RGB della
DevKit (GPIO8) che diventa blu, giallo o rosso secondo la temperatura. Chiavi e password vanno in `secrets.yaml`
(`api_encryption_key`, `wifi_ssid`, `wifi_password`, `fallback_ap_password`).

## Licenza

Uso libero, **a proprio rischio e senza alcuna garanzia** (dettagli in [`LICENSE`](LICENSE)):

- **hardware** (PCB, scatole, BOM, immagini): [CERN-OHL-P-2.0](LICENSE-HARDWARE);
- **software** (script Python, configurazioni ESPHome): [MIT](LICENSE-SOFTWARE).

Il logo *oxid* è escluso dalle licenze: nelle versioni derivate va rimosso.
