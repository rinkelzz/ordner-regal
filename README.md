# Ordner-Regal für Synology

[![Buy Me a Coffee](https://img.shields.io/badge/Buy%20me%20a%20coffee-☕-FFDD00?style=for-the-badge&logo=buymeacoffee&logoColor=black)](https://buymeacoffee.com/lapalutschi)
[![Installieren über paket.lapalutschi.de](https://img.shields.io/badge/Paket--Zentrum-paket.lapalutschi.de-2b6cb0?style=for-the-badge&logo=synology&logoColor=white)](#installation-auf-der-synology)

[![Tests](https://github.com/rinkelzz/ordner-regal/actions/workflows/ci.yml/badge.svg)](https://github.com/rinkelzz/ordner-regal/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/rinkelzz/ordner-regal?include_prereleases)](https://github.com/rinkelzz/ordner-regal/releases)
[![Lizenz: MIT](https://img.shields.io/badge/Lizenz-MIT-blue.svg)](LICENSE)

Ein **virtuelles Ordner-Regal** für die Synology NAS: Regale mit Fächern, darin farbige Aktenordner mit Registern –
und in die Register legst du Dokumente aus deinen freigegebenen Ordnern. **Die Dateien bleiben, wo sie sind**; das
Regal merkt sich nur, wo sie liegen, und findet sie über ihren Fingerabdruck wieder, wenn sie verschoben werden.
Wer was sieht, richtet sich nach den **Rechten in DSM**. Für zu Hause (Versicherungen, Steuer, Verträge) und fürs
Büro (Ablage pro Kunde auf dessen NAS).

> **Stand 0.5:** Regale, Fächer, Ordner und Register, Dokumente aus Freigaben ablegen, Vorschau, Schlagworte,
> Rechte pro Regal und aus DSM, Wiederfinden verschobener Dateien, **Scanner-Eingang** mit Verschieben in den
> Zielordner, **Volltextsuche** in PDF, Office und Textdateien, **Fristen & Wiedervorlage** mit Mail-Erinnerung und
> **Freigaben durchsuchen / NAS-Ordner übernehmen**.
> Siehe [Fahrplan](#fahrplan).

![Regal](docs/screenshots/regal.png)

## Inhalt

- [Funktionen](#funktionen)
- [Rechte](#rechte)
- [Fahrplan](#fahrplan)
- [Installation auf der Synology](#installation-auf-der-synology)
- [Freigaben einrichten](#freigaben-einrichten)
- [Updates über das Paket-Zentrum](#updates-über-das-paket-zentrum)
- [Datensicherung](#datensicherung)
- [Von unterwegs erreichbar machen (Reverse Proxy)](#von-unterwegs-erreichbar-machen-reverse-proxy)
- [Port ändern](#port-ändern)
- [Entwicklung](#entwicklung)

## Funktionen

### Regal

- **Regale** (z. B. „Privat“, „Haus & Grundstück“, „Praxis“) mit beliebig vielen **Fächern**.
- **Ordner** mit Rückenschild, Farbe und Breite (schmal, normal, breit) – per **Ziehen umstellen**, auch in ein
  anderes Fach (mit Maus, Stift oder Finger – am Touchscreen kurz gedrückt halten). Ein roter Punkt am Rücken zeigt, wenn eine Datei fehlt.
- **Register** im Ordner (z. B. Kfz, Hausrat, Haftpflicht) mit eigener Farbe und Reihenfolge.
- **Dokumente ablegen:** Datei-Auswahl direkt aus den freigegebenen Ordnern (mit Filter, Vorschau und Hinweis
  „im Regal“), mehrere Dateien auf einmal, mit Datum und Schlagworten. PDF, Bilder, Text, Office – alles, was in einer
  Freigabe liegt.
- **Ein Dokument, mehrere Orte:** Die Rechnung kann in „Steuer 2025 › Belege“ **und** in „Garantien“ liegen.
  Verschieben oder zusätzlich ablegen per Dialog oder durch Ziehen auf ein Register (mit Strg/Alt: zusätzlich).
- **Vorschau** von PDF und Bildern direkt im Ordner, Öffnen in neuem Tab, Herunterladen.
- **Titel, Datum, Notiz und Schlagworte** pro Dokument – ändern nur die Ablage, nie die Datei.
- **Suche** in der Kopfzeile (Taste `/`) über Titel, Dateiname, Notiz, Schlagworte und den **Volltext** (siehe unten);
  Schlagwort-Wolke zum Filtern.
- **Wiederfinden:** Jede Nacht (oder per Knopf) prüft das Regal, ob die Dateien noch da sind. Verschobene oder
  umbenannte Dateien findet es in den eingeschalteten Freigaben über den SHA-256-Fingerabdruck wieder.

### Freigaben durchsuchen & NAS-Ordner übernehmen (0.5)

- **Freigaben durchsuchen** (Verwaltung → Freigaben): zählt die Dateien in jeder eingeschalteten Freigabe und zeigt,
  wie viele davon **noch nicht im Regal** liegen. Läuft im Hintergrund, zusätzlich jede Nacht.
- **📂 Aus NAS-Ordner übernehmen:** Einen Ordner wählen (z. B. `homes/tim.rinkel/Drive/Arbeit`) – er wird ein
  Regal-Ordner, **Unterordner werden Register**, Dateien werden Dokumente (Dateien direkt im Ordner landen in
  „Allgemein“). Die Dateien bleiben, wo sie sind.
- **Zielordner einlesen:** Auch bei einem von Hand angelegten Ordner: Zielordner setzen und „📂 Inhalt einlesen“ –
  vorhandene Register mit gleichem Namen werden genutzt, für weitere Unterordner entstehen neue Register.
- **Verknüpft halten:** Neue Dateien und Unterordner kommen nachts und per „↻ Jetzt abgleichen“ dazu. Von Hand
  umsortierte Dokumente bleiben, wo sie sind; die Verknüpfung lässt sich jederzeit lösen.

![Übernommen](docs/screenshots/uebernommen.png)

### Scanner-Eingang (0.2)

- **Eingänge:** Ordner, in die der Scanner speichert (z. B. `Scans/Eingang`), trägt der Admin unter
  Verwaltung → Freigaben ein. Neue Dateien erscheinen im Reiter **📥 Eingang** (mit Zähler) und als Ablagekorb im Regal.
- **Einsortieren:** Datei auf einen Ordnerrücken ziehen – oder Regal, Ordner und Register wählen. Titel, Datum (aus dem
  Dateinamen oder dem Dateidatum), Schlagworte und der **neue Dateiname** (`2025-10-03 Rechnung Mediamarkt.pdf`) sind
  vorbelegt und änderbar.
- **Zielordner:** Jeder Regal-Ordner hat einen Zielordner in einer Freigabe, ein Register kann einen eigenen haben.
  Beim Einsortieren wird die Datei dorthin **verschoben**. Fehlt der Zielordner, fragt das Regal nach (und merkt ihn
  sich auf Wunsch); „Nur verknüpfen“ lässt die Datei im Scan-Ordner.
- **Sicher:** Am Ziel wird nie überschrieben („Name (2).pdf“), verschieben darf nur, wer in DSM auf Quelle und Ziel
  schreiben darf, und jedes Verschieben steht im Änderungsprotokoll.

![Eingang](docs/screenshots/eingang.png)

### Volltextsuche (0.3)

- Das Regal liest den Text von **PDF**, **Word/Excel/PowerPoint** (docx, xlsx, pptx), **LibreOffice** (odt, ods, odp)
  und **Textdateien** (txt, md, csv …) – im Hintergrund, kurz nach dem Ablegen; geänderte Dateien bei der nächsten
  Runde. Auch Dateien in den **Eingängen** werden gelesen und gefunden.
- **Treffer mit Textausschnitt** und markiertem Suchwort im Dropdown; **Enter** öffnet eine Ergebnisseite mit Filtern
  nach Regal und Schlagwort und den Treffern im Eingang.
- Mit SQLite-**FTS5** (Wortanfänge, ohne Akzent-Unterschiede) – auf einer NAS ohne FTS5 sucht das Regal einfacher im
  gespeicherten Text.
- **PDFs ohne Text** (reine Bild-Scans) werden mit „kein Text“ markiert. Texterkennung (OCR) bringt das Regal ohne
  native Bibliotheken nicht mit – am Scanner „Durchsuchbares PDF“ einschalten, dann klappt es automatisch.

![Suche](docs/screenshots/suche.png)

| Geöffneter Ordner | Dokumente ablegen |
|---|---|
| ![Ordner](docs/screenshots/ordner.png) | ![Ablegen](docs/screenshots/ablegen.png) |

### Fristen & Wiedervorlage (0.4)

- **Fristen am Dokument:** Kündigungsfrist, Läuft ab, Wiedervorlage, Zahlung fällig, Garantie endet – oder mit eigenem
  Namen. Mit Notiz (steht in der Mail) und optional **wiederkehrend** (monatlich, viertel-, halbjährlich, jährlich):
  „Erledigt“ springt dann auf den nächsten Termin.
- **Erinnerungs-Mails** an die Empfänger der Frist – Benutzer (an ihre Adresse unter „Mein Zugang“, nur solange sie das
  Dokument sehen dürfen) und weitere Adressen: so viele Tage **vorher** wie eingestellt, **am Tag selbst**, und solange
  nicht erledigt **nachfassen** (Standard alle 7 Tage). Dazu eine **wöchentliche Sammelmail** (Standard montags).
- **Reiter „⏰ Fristen“** mit Zähler: überfällig, diese Woche, nächste 30 Tage, später; „Erledigt“-Ansicht, „nur meine“.
- Im Regal: **oranger Punkt** am Ordnerrücken (rot: überfällig), Fristen in der Seitenleiste, ⏰ an den Dokumenten.

![Fristen](docs/screenshots/fristen.png)

| Am Handy |
|---|
| ![Handy](docs/screenshots/handy.png) |

### Plattform

- **Eigenes Fenster in DSM** mit Single Sign-on: DSM-Benutzer sind ohne weitere Anmeldung drin.
- **Anmeldung** mit eigenem Konto oder DSM-Konto (inklusive Zwei-Faktor-Code), Login-Sperre gegen Durchprobieren.
- **Name und Logo** in Kopfzeile und Anmeldung, vier Designs (Klassisch, Synology DSM, Dunkel, Warm & groß),
  für Handy und Desktop.
- **Nächtliche Datensicherung** in einen freigegebenen Ordner (für Hyper Backup), Wiederherstellen per Klick.
- **Updates über das Paket-Zentrum** – die App ist ihre eigene Paketquelle.
- **Änderungsprotokoll** aller wichtigen Aktionen, als CSV exportierbar.
- **Port** in der App änderbar, Mailversand über den eigenen SMTP-Server.

## Rechte

Zwei Ebenen, die beide passen müssen:

1. **Regal:** Benutzer mit **Vollzugriff** sehen und bearbeiten alle Regale und die Verwaltung. Alle anderen bekommen
   pro Regal **ansehen** oder **bearbeiten** (Ordner anlegen, umstellen, Dokumente ablegen) – oder ein Regal ist für
   alle sichtbar.
2. **Freigabe (wie in DSM):** Ein Dokument sieht nur, wer die Freigabe, in der die Datei liegt, auch in DSM lesen darf.
   Bei DSM-Benutzern übernimmt das Regal die Rechte bei jeder Anmeldung aus DSM (im DSM-Fenster bei jedem Öffnen,
   beim Login mit DSM-Passwort am Handy bei der Anmeldung). Dokumente ohne Berechtigung bleiben ausgeblendet – der
   Ordner zeigt nur „+n ausgeblendet“. Für **eigene Konten** ohne DSM hakt der Admin die Freigaben pro Benutzer an.

![Rechte am Regal](docs/screenshots/rechte.png)

Grenzen: Das Regal prüft die Rechte **pro Freigabe**, nicht pro Unterordner. Wer in DSM einzelne Unterordner einer
Freigabe sperrt, sollte für solche Dokumente eine eigene Freigabe nehmen. Ausnahme ist **`homes`**: Dort sieht – wie in
DSM – jeder nur seinen eigenen Ordner `homes/<benutzername>`; wer in DSM die ganze Freigabe `homes` lesen darf
(Administratoren), sieht alle. So kann z. B. jeder seinen eigenen Scanner-Eingang in `homes/<name>/Scans` haben.

## Fahrplan

| Version | Inhalt | Stand |
|---|---|---|
| **0.1** | Regale, Fächer, Ordner, Register, Ablegen aus Freigaben, Vorschau, Schlagworte, Suche, Rechte aus DSM, Wiederfinden | ✅ |
| **0.2** | **Scanner-Eingang:** Eingangsordner, Einsortieren per Ziehen auf den Ordnerrücken, Verschieben in den **Zielordner** von Ordner/Register, Dateiname-Vorschlag | ✅ |
| **0.3** | **Volltextsuche** in PDF, Office und Textdateien (auch im Eingang), Treffer mit Ausschnitt, Ergebnisseite | ✅ |
| **0.4** | **Fristen & Wiedervorlage** mit Wiederholung, Empfängern pro Frist, Mails vorher/am Tag/nachfassen, Sammelmail | ✅ |
| **0.5** | **Freigaben durchsuchen** (Dateien / noch nicht im Regal), **NAS-Ordner übernehmen** mit Abgleich | ✅ |

## Installation auf der Synology

Voraussetzung: DSM 7. Ein Paket für alle Modelle – **Intel/AMD** und **ARM** (ARMv8, ARMv7).

1. **Paketquelle einrichten (einmalig, empfohlen):** DSM → **Paket-Zentrum** → **Einstellungen**
   - **Allgemein → Vertrauensebene:** „Beliebiger Herausgeber“ (die Pakete sind nicht von Synology signiert),
   - **Paketquellen → Hinzufügen:** Name `Lapalutschi Apps`, Ort `https://paket.lapalutschi.de`.
2. Im Paket-Zentrum unter **Community** „Ordner-Regal“ auswählen → **Installieren**. Updates erscheinen danach
   automatisch dort – ebenso alle anderen Lapalutschi-Apps.

   *Ohne Internet:* unter [Releases](https://github.com/rinkelzz/ordner-regal/releases) die neueste `ordnerregal-<version>-0001-noarch.spk` herunterladen →
   Paket-Zentrum → **Manuelle Installation** → SPK auswählen → Hinweis zu Drittanbieter-Paketen bestätigen.
3. Im Assistenten eingeben:
   - ein Passwort für den Benutzer `admin` (mindestens 8 Zeichen),
   - optional einen **Namen** für die Kopfzeile (z. B. „Familie Rinkel“ oder den Firmennamen),
   - den **Port** (Standard `8800` – nur ändern, wenn er schon belegt ist).
4. „Ordner-Regal“ erscheint im DSM-Hauptmenü.

Das Paket nutzt das Python der NAS (3.8 bis 3.13). Fehlt es, bricht die Installation mit einem Hinweis ab –
dann im Paket-Zentrum „Python 3.9“ installieren. Die Daten liegen unter `/var/packages/ordnerregal/var/` und
bleiben bei Updates erhalten. **Beim Deinstallieren werden sie gelöscht** – deshalb die
[Datensicherung](#datensicherung) einrichten.

## Freigaben einrichten

Das Paket läuft unter DSM 7 als eigener Benutzer `ordnerregal` und sieht zunächst keine Freigaben. Für jede Freigabe,
aus der Dokumente ins Regal sollen:

1. **Systemsteuerung → Freigegebener Ordner** → Ordner auswählen → **Bearbeiten → Berechtigungen**.
2. Oben links im Auswahlfeld **System-interner Benutzer** wählen → bei `ordnerregal` **Lesen/Schreiben** setzen
   (Lesen reicht zum Anzeigen; das Einsortieren aus dem Scanner-Eingang braucht Schreibrechte auf Eingang und Zielordner).
3. In der App unter **Verwaltung → Freigaben** die Freigabe einschalten.

![Freigaben](docs/screenshots/freigaben.png)

Danach entscheidet DSM, welche Benutzer die Dokumente sehen (siehe [Rechte](#rechte)). Darunter trägst du die
**Eingänge** ein, z. B. den Ordner, in den dein Scanner per SMB/FTP speichert.

## Updates über das Paket-Zentrum

Ist die Paketquelle `Lapalutschi Apps` (`https://paket.lapalutschi.de`) eingerichtet (siehe [Installation](#installation-auf-der-synology)),
bietet das Paket-Zentrum neue Versionen von selbst an – unter **Installiert** mit „Aktualisieren“ oder automatisch,
wenn dort automatische Updates eingeschaltet sind. Daten und Einstellungen bleiben erhalten.

Ohne Internet ist die App ihre eigene Paketquelle: Name `Ordner-Regal`, Ort `http://127.0.0.1:8800/spk` (bei geändertem Port entsprechend – die genaue Adresse steht in der App unter **Verwaltung → System → Updates**). Funktioniert, solange die App läuft. Bitte nicht beide Quellen gleichzeitig eintragen.

Ein DSM-Update auf Xpenology/Arc-Loader setzt die Paketquellen manchmal zurück – mit der zentralen Quelle muss dann
nur ein Eintrag neu angelegt werden.

Bei der eingebauten Quelle prüft die App etwa alle 30 Minuten (oder per „Jetzt prüfen“), lädt eine neue SPK auf die NAS und bietet sie dort an.
Die Paketquelle antwortet nur im lokalen Netz.

## Datensicherung

Die App sichert ihre Datenbank (Regale, Ordner, Register, Verweise, Schlagworte – **nicht die Dokumente selbst**,
die sichert Hyper Backup mit den Freigaben) jede Nacht (Standard 2 Uhr) in den Paketordner. Weil DSM diesen Ordner beim
Deinstallieren löscht und Hyper Backup ihn nicht erfasst, gehört zusätzlich ein **freigegebener Ordner** dazu:

1. **Systemsteuerung → Freigegebener Ordner** → z. B. `backup` → **Bearbeiten → Berechtigungen** →
   oben **System-interner Benutzer** wählen → `ordnerregal` **Lesen/Schreiben** geben.
2. In der App unter **Verwaltung → System → Datensicherung** den Ordner eintragen, z. B.
   `/volume1/backup/ordnerregal` (die App prüft die Schreibrechte), und die Aufbewahrung in Tagen festlegen.
3. Den freigegebenen Ordner in Hyper Backup aufnehmen.

Sicherungen lassen sich dort auch von Hand erstellen, herunterladen, wiederherstellen und löschen (die neueste ist
geschützt); vor dem Wiederherstellen wird der aktuelle Stand automatisch gesichert. Das **Mail-Passwort wird nicht
mitgesichert**. Den Ordner bitte **nicht für alle freigeben**.

## Von unterwegs erreichbar machen (Reverse Proxy)

Die Weboberfläche gibt es standardmäßig nur im DSM-Fenster und über **https** – unverschlüsseltes `http://NAS:8800`
aus dem Netz zeigt eine Hinweisseite (die Paketquelle funktioniert trotzdem). Wer im eigenen LAN doch über
http arbeiten will: Verwaltung → System → Zugriff.

Für den Zugriff von außen braucht die App eine eigene https-Adresse, z. B. `https://regal.meinedomain.de`:

1. DNS-Eintrag für die Subdomain auf die NAS zeigen lassen (z. B. CNAME auf die DDNS-Adresse).
2. **Systemsteuerung → Sicherheit → Zertifikat**: Let's-Encrypt-Zertifikat für die Subdomain.
3. **Systemsteuerung → Anmeldeportal → Erweitert → Reverse Proxy**: Quelle `HTTPS regal.meinedomain.de:443`,
   Ziel `HTTP localhost:8800`.
4. In der App unter **Verwaltung → Einstellungen → Öffentliche Adresse** genau diese Adresse eintragen.

**Eigener Proxy auf einem anderen Gerät** (z. B. Nginx Proxy Manager, auf den der Router 80/443 weiterleitet):
Proxy Host mit Ziel `http://<IP der NAS>:8800` und Let's-Encrypt-Zertifikat anlegen und unter
**Verwaltung → System → Eigener Reverse Proxy** die IP des Proxys eintragen – sonst sieht die App alle Zugriffe mit
dessen Adresse.

Für private Dokumente ist ein **VPN** zur NAS meist die bessere Wahl als eine öffentliche Adresse.
Den Port im Router **nie** direkt freigeben. Greift jemand per `http://` von außerhalb des Heimnetzes zu, zeigt die
App einen Warnhinweis.

## Port ändern

Unter **Verwaltung → System → Port** einen neuen Port eintragen (1025–65535, nicht von DSM belegt). Die App prüft,
ob er frei ist, speichert ihn in `/var/packages/ordnerregal/var/config.env` und startet sich selbst neu.
Im DSM-Fenster geht es danach einfach weiter. Anpassen musst du nur, was du selbst eingerichtet hast:
die **Paketquelle** im Paket-Zentrum und das **Ziel im Reverse Proxy**.

## Entwicklung

```bash
pip install -r requirements-dev.txt
pytest -q                                    # alle Tests
ORG_DATA_DIR=./data ORG_SHARE_ROOTS=/pfad/zu/testvolume python -m app.main   # http://localhost:8800
```

Beim ersten Start ohne `ORG_ADMIN_PASSWORD` steht das Admin-Passwort in `data/ERSTES_ADMIN_PASSWORT.txt`.
Die SPK baut `./synology/build_spk.sh` (lädt die Abhängigkeiten für Python 3.8–3.13 und alle Prozessoren von PyPI).

- **Technik:** Python + FastAPI + SQLite, statisches HTML/CSS/JS ohne Build-Schritt, keine nativen Bibliotheken
  (PDF-Text mit [pypdf](https://github.com/py-pdf/pypdf), Office per ZIP/XML aus der Standardbibliothek).
  Das Fundament (Anmeldung, DSM-Fenster, Sicherung, Updates) stammt aus [IT-Dokumentation](https://github.com/rinkelzz/it-doku) (MIT).
- **Datenbank-Migrationen** über `PRAGMA user_version` in `app/db.py`: Neue Tabellen und Spalten kommen immer als
  neuer, nummerierter Schritt dazu; jeder Schritt läuft in einer eigenen Transaktion. 
- **Tests** laufen bei jedem Push auf Python 3.8 und 3.13 (GitHub Actions „Tests“).
- **Release:** Version in `app/__init__.py` und `CHANGELOG.md` eintragen, pushen, dann
  **Actions → Release → Run workflow** – baut die SPK und legt das GitHub-Release an.

## Lizenz

[MIT](LICENSE) – frei nutzbar, auch kommerziell. Die Icons stammen aus [Lucide](https://lucide.dev) (ISC-Lizenz) und sind ins Paket eingebaut. Gefällt dir die App? [Spendier mir einen Kaffee ☕](https://buymeacoffee.com/lapalutschi)

## English

**Ordner-Regal** ("binder shelf") is a self-hosted virtual filing shelf for Synology NAS (DSM 7): shelves with boards,
coloured binders with tabs, and in the tabs you file documents from your shared folders. Files stay where they are – the
shelf only stores references and re-finds moved or renamed files by their SHA-256 fingerprint. Visibility follows DSM
permissions: users only see documents from shared folders they can read in DSM (taken over on every DSM login / SSO).
The user interface is German.

- One noarch package for Intel/AMD and ARM, no native libraries; uses the NAS's Python 3.8–3.13.
- 0.1: shelves, boards, binders (drag & drop), tabs, filing from shared folders with a file picker, PDF/image preview,
  tags, search, per-shelf rights plus DSM share permissions, nightly file check and relinking, DSM window with single
  sign-on, nightly backups, updates through Package Center, audit log.
- 0.2: scanner inbox – watched folders, drag a file onto a binder spine, it is moved into the binder's (or tab's)
  target folder with a suggested file name; never overwrites, requires DSM write permission on source and target.
- 0.3: full-text search in PDF (pypdf), Office (docx/xlsx/pptx, odt/ods/odp) and text files, including inbox files;
  highlighted snippets, results page with filters; SQLite FTS5 with a LIKE fallback; image-only PDFs are flagged.
- 0.4: deadlines and follow-ups on documents (cancellation, expiry, follow-up, payment, warranty, custom), repeating
  monthly to yearly, recipients per deadline; e-mails n days before, on the day, follow-ups while overdue and a weekly
  digest; deadline overview with badge, dots on binder spines.
- 0.5: scan shared folders (file counts, files not yet on the shelf); import a NAS folder as a binder (sub-folders become
  tabs, files become documents) and keep it in sync nightly or on demand.
- 0.6: calmer interface – one line-icon set (Lucide, bundled) instead of emoji, no all-caps labels, quieter colours and
  matte binder colours, binder title shown as its spine label, overflow menu and icon tabs on phones.

Install: download the `.spk` from [Releases](https://github.com/rinkelzz/ordner-regal/releases) →
Package Center → Manual Install, then grant the system user `ordnerregal` access to your shared folders.
Security notes: [SECURITY.md](SECURITY.md). License: MIT.

Like it? [Buy me a coffee ☕](https://buymeacoffee.com/lapalutschi)
