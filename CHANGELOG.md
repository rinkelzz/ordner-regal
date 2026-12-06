# Änderungen

Alle nennenswerten Änderungen an diesem Projekt. Versionen nach [Semantic Versioning](https://semver.org/lang/de/).

## [0.8.1] – 2026-12-06

### Behoben
- Fehlermeldungen beim Versand (z. B. Testmail, Fristen-Erinnerungen) kamen nur als „Fehler 502“ an: der Webserver von DSM ersetzt
  5xx-Antworten durch eine eigene Seite. Solche Fehler kommen jetzt als 400 mit dem echten Grund
  (z. B. „Anmeldung am Mailserver fehlgeschlagen“).

## [0.8.0] – 2026-12-05

### Neu
- **Problem melden**: öffnet ein GitHub-Issue, in dem App-, DSM- und Python-Version sowie das Design schon
  eingetragen sind. Neue Issue-Vorlagen „Fehler melden“ und „Idee oder Wunsch“ mit Hinweis, keine persönlichen
  Daten einzutragen; Kunden werden aufs Support-Portal verwiesen.

### Behoben
- `opentelemetry-api` 1.46 (kommt mit neuem FastAPI) brach jede Anfrage – wird über `constraints.txt` ausgeschlossen.

## [0.7.0] – 2026-12-03

### Neu
- **Erreichbarkeit** unter *Verwaltung → System*: „Direkt im Netzwerk erreichbar (`http://NAS:8800`)“ lässt sich
  abschalten. Dann geht es nur noch über das DSM-Fenster und den Reverse Proxy von DSM mit `https://` – Passwörter
  (auch die von DSM-Konten) laufen nie unverschlüsselt durchs Heimnetz. Die App startet nach dem Umschalten selbst neu.
  Neue Installationen sind nur noch über die NAS selbst erreichbar; bestehende bleiben wie bisher erreichbar,
  Admins sehen dann einen gelben Hinweis.

### Sicherheit
- **Schutz vor Clickjacking:** Seiten und API-Antworten dürfen nur noch von der App selbst in einen Rahmen geladen
  werden (`frame-ancestors 'self'`, `X-Frame-Options`). Das DSM-Fenster läuft über `app.cgi` und ist nicht betroffen.
- **DSM-Fenster (`app.cgi`):** ändernde Anfragen von fremden Webseiten (`Sec-Fetch-Site`/`Origin`) werden abgelehnt –
  zusätzlich zum CSRF-Schutz (SynoToken) von DSM.

## [0.6.1] – 2026-12-03

### Neu
- **Zentrale Paketquelle `https://paket.lapalutschi.de`** – jedes Release landet zusätzlich dort (per FTPS aus GitHub
  Actions). Eine Quelle für alle Lapalutschi-Apps: Im Paket-Zentrum sind sie unter *Community* zu sehen und
  lassen sich dort auch neu installieren. Der Hinweis unter *Updates* empfiehlt jetzt diese Quelle; die
  eingebaute Paketquelle `http://127.0.0.1:8800/spk` bleibt als Variante ohne Internet erhalten.

## [0.6.0] – 2026-12-03

### Geändert – Oberfläche aufgeräumt
- **Linien-Icons statt Emoji**: Navigation, Knöpfe, Verwaltung und Hinweise nutzen einen einheitlichen Icon-Satz
  (Lucide, im Paket eingebaut – keine Internetverbindung nötig).
- **Ruhigere Schrift**: keine Überschriften in Großbuchstaben mehr, weniger Fettdruck, Zahlen in gleich breiten Ziffern.
- **Ruhigere Farben**: Zähler im Reiter neutral (rot nur bei überfälligen Fristen), „Erledigt“ in den Fristen nicht mehr in
  jeder Zeile blau gefüllt, Fristen-Kasten beim Dokument ohne Gelb.
- **Ordnerfarben matter** – wie echte Pappordner. Vorhandene Ordner werden automatisch in den passenden Ton umgesetzt.
- **Geöffneter Ordner** trägt sein Rückenschild als Titel; die Fristen-Liste links erscheint nur noch auf der Regalseite.
- **Legende unter dem Regal** statt Fließtext; leere Ordner zeigen „leer“ statt „0 Dok.“; Suchfeld heißt nur noch „Suchen“.
- **Handy**: Reiter mit Icon über dem Wort (nichts wird mehr abgeschnitten), Nebenaktionen des Regals im ⋯-Menü.
- Sichtbarer Fokusrahmen für die Bedienung mit der Tastatur.

## [0.5.2] – 2026-11-11

### Behoben
- **Fehler 500 beim Einlesen/Übernehmen** von Ordnern mit Dateinamen, die kein gültiges UTF-8 sind (kommt bei
  Cloud-Sync und Windows-Namen vor, z. B. in OneDrive-Ordnern): Solche Dateien werden jetzt übersprungen und gemeldet
  („n übersprungen – bitte in der File Station umbenennen“), alles andere wird normal übernommen. Auch Datei-Auswahl,
  Eingang, Freigaben durchsuchen und Dateiprüfung überspringen sie.
- **Unerwartete Fehler** zeigen statt „Fehler 500“ eine Meldung mit Fehlernummer; die Einzelheiten stehen im Protokoll
  des Pakets.

## [0.5.1] – 2026-11-11

### Neu
- **Zielordner einlesen:** Hat ein (von Hand angelegter) Ordner einen Zielordner, liest „📂 Inhalt einlesen“ (im Ordner
  oder als Haken beim Setzen des Zielordners) dessen Inhalt ein: **Unterordner werden Register** (auch leere), Dateien
  werden Dokumente im Register ihres Unterordners, Dateien direkt im Zielordner kommen nach „Allgemein“. Danach bleibt
  der Ordner verknüpft – neue Dateien und Unterordner kommen nachts und per „↻ Jetzt abgleichen“ dazu.
- **Vorhandene Register werden genutzt** statt doppelt angelegt: gleiche Namen oder ein eigener Zielordner, der auf den
  Unterordner zeigt. Neue Register bekommen den Unterordner als Zielordner – Einsortieren aus dem Eingang landet dann
  genau dort.

### Geändert
- Beim Abgleich behalten vorhandene Register ihre Reihenfolge; neue Register kommen hinten dazu, „Allgemein“ vorn.

## [0.5.0] – 2026-11-11

### Neu
- **Freigaben durchsuchen** (Verwaltung → Freigaben, vorher „Dateien jetzt prüfen“): zählt im Hintergrund die Dateien
  jeder eingeschalteten Freigabe und zeigt „Dateien“, „noch nicht im Regal“ und „im Regal“ – mit Fortschritt.
  Prüft dabei wie bisher die abgelegten Dateien. Läuft zusätzlich jede Nacht.
- **📂 NAS-Ordner übernehmen** (im Regal „Aus NAS-Ordner“ oder in der Freigaben-Liste „Übernehmen …“): Ein Ordner
  wird ein Regal-Ordner, seine Unterordner werden Register, alle Dateien Dokumente (Dateien direkt im Ordner →
  „Allgemein“, tiefere Unterordner → Register ihres obersten Unterordners). Die Dateien bleiben, wo sie sind.
- **Verknüpft halten:** Neue Dateien und Unterordner kommen nachts und per „↻ Jetzt abgleichen“ dazu – mit den Rechten
  der Person, die übernommen hat. Abgleich ein-/ausschaltbar, Verknüpfung lösbar (Dokumente bleiben).
- Fingerabdrücke großer Mengen übernommener Dateien werden im Hintergrund berechnet (Übernehmen bleibt schnell).

## [0.4.0] – 2026-11-11

### Neu: Fristen & Wiedervorlage
- **Fristen am Dokument:** Kündigungsfrist, Läuft ab, Wiedervorlage, Zahlung fällig, Garantie endet oder eigene –
  mit Datum, Notiz und optionaler **Wiederholung** (monatlich, vierteljährlich, halbjährlich, jährlich). Bei
  wiederkehrenden Fristen springt „Erledigt“ auf den nächsten Termin (Monatsende wird richtig behandelt).
- **Empfänger pro Frist:** Standard ist, wer die Frist anlegt; dazu weitere Benutzer, die das Dokument sehen dürfen,
  und freie Mailadressen. Benutzer ohne Mailadresse werden markiert.
- **Erinnerungs-Mails:** n Tage vorher (pro Frist, Standard 14), am Tag selbst, Nachfassen solange überfällig (Standard
  alle 7 Tage) und eine **wöchentliche Sammelmail** (Standard Montag). Nichts kommt doppelt; verpasste Tage (NAS aus)
  werden nachgeholt. Mails enthalten einen Link direkt in den Ordner (mit eingetragener öffentlicher Adresse).
- **Reiter „⏰ Fristen“** mit Zähler, gruppiert nach überfällig / diese Woche / 30 Tage / später, „nur meine“,
  Erledigt-Liste und „Wieder öffnen“.
- **Im Regal:** oranger Punkt am Ordnerrücken (rot: überfällig), nächste Fristen in der Seitenleiste, ⏰ an den
  Dokumenten, Fristen-Kasten beim geöffneten Dokument.
- **Verwaltung → Mail → Fristen-Mails:** Uhrzeit, Nachfassen, Sammelmail-Tag, „Jetzt senden“, letzter Lauf.

## [0.3.1] – 2026-11-11

### Behoben
- **Ziehen & Ablegen** funktionierte nicht in allen Browsern (Firefox lässt Knöpfe nicht ziehen) und gar nicht am
  Handy/Tablet. Ordner im Regal, Dokumente auf Register und Dateien aus dem Eingang auf Ordnerrücken lassen sich jetzt
  überall ziehen – mit Maus, Stift oder Finger (am Touchscreen kurz gedrückt halten, dann ziehen).
- **Freigabe `homes`** lässt sich jetzt verwenden, z. B. für einen Scanner-Eingang in `homes/<benutzer>/Scans`.
  Wie in DSM sieht dort jeder nur seinen **eigenen Ordner**; wer in DSM die ganze Freigabe `homes` lesen darf
  (Administratoren), sieht alle. Datei-Auswahl und Zielordner starten in `homes` gleich im eigenen Ordner.

## [0.3.0] – 2026-11-11

### Neu: Volltextsuche
- **Text lesen** aus PDF (pypdf), Word/Excel/PowerPoint (docx, xlsx, pptx), LibreOffice (odt, ods, odp) und
  Textdateien – im Hintergrund, kurz nach dem Ablegen; geänderte Dateien werden bei der nächsten Runde neu gelesen.
  Auch die Dateien in den **Eingängen** werden gelesen und gefunden; beim Einsortieren wird der schon gelesene Text
  übernommen.
- **Suche** über Titel, Dateiname, Notiz, Schlagworte **und Text**, mit **Textausschnitt** und markiertem Suchwort.
  **Enter** öffnet eine Ergebnisseite mit Filtern nach Regal und Schlagwort und den Treffern im Eingang.
- Index mit **SQLite FTS5** (Wortanfänge, ohne Akzent-Unterschiede); ohne FTS5 sucht das Regal einfacher im Text.
- **„Kein Text“** bei PDFs ohne Textebene (Bild-Scans), mit Hinweis, wie man am Scanner durchsuchbare PDFs einstellt.
- **Verwaltung → Freigaben → Volltextsuche:** Stand des Index, „Alles neu lesen“.

### Verbessert
- Freigaben, die es nicht mehr gibt oder die ausgeschlossen sind (z. B. `homes` aus 0.1.0), verschwinden aus der Liste.
- Geänderte Dateien bekommen beim Lesen auch neue Größe und neuen Fingerabdruck.

## [0.2.1] – 2026-11-11

### Behoben
- **Port-Konflikt nach Update:** Wer 0.1.0 noch mit dem alten Standard-Port 8790 installiert hatte (den nutzt
  Foto-Globus), behielt ihn beim Update. Das Update stellt 8790 jetzt automatisch auf einen freien Port ab 8800 um.
- **Belegter Port beim Start:** Statt nicht zu starten, weicht das Paket auf den nächsten freien Port ab 8800 aus
  (ohne die Ports von Zeiterfassung, Zeitmanagement, IT-Dokumentation und Foto-Globus) und speichert ihn. Das
  DSM-Fenster funktioniert weiter; Admins sehen einen Hinweis, die Paketquelle im Paket-Zentrum anzupassen.

## [0.2.0] – 2026-11-11

### Neu: Scanner-Eingang
- **Eingänge:** Unter Verwaltung → Freigaben trägst du Ordner ein, in die der Scanner speichert (z. B. `Scans/Eingang`).
  Neue Dateien erscheinen im neuen Reiter **📥 Eingang** mit Zähler und als Ablagekorb unten im Regal. Jeder sieht nur
  Eingänge, deren Freigabe er in DSM lesen darf.
- **Einsortieren** per Ziehen auf einen Ordnerrücken im Mini-Regal oder über Regal/Ordner/Register. Titel, Datum (aus
  dem Dateinamen oder dem Dateidatum), Schlagworte und ein **neuer Dateiname** („Datum Titel.pdf“) sind vorbelegt
  und änderbar.
- **Zielordner** pro Regal-Ordner, optional abweichend pro Register. Beim Einsortieren wird die Datei dorthin
  verschoben. Ohne Zielordner fragt das Regal nach – mit „als Zielordner merken“ und neuem Unterordner – oder
  verknüpft die Datei nur.
- **Sicheres Verschieben:** nie überschreiben („Name (2).pdf“), atomar auf demselben Volume, kopieren + löschen
  zwischen Volumes. Nur mit DSM-Schreibrecht auf Quelle und Ziel; jedes Verschieben steht im Änderungsprotokoll.
- **Eigene Konten:** Freigaben pro Benutzer jetzt mit „lesen“ oder „lesen & schreiben“.

## [0.1.1] – 2026-11-11

### Verbessert
- **Belegter Port wird erkannt:** Die Installation prüft, ob der im Assistenten gewählte Port auf der NAS schon
  belegt ist, bricht dann mit einem klaren Hinweis ab und schlägt einen freien Port vor. Startet das Paket später auf
  einem belegten Port, steht der Grund im Protokoll des Pakets.
- Standard-Port ist **8800** (8790 nutzt schon Foto-Globus).

## [0.1.0] – 2026-11-11

Erste Version.

### Neu
- **Regale mit Fächern:** beliebig viele Regale (z. B. „Privat“, „Praxis“), jedes mit eigenen Fächern.
- **Ordner** mit Rückenschild, Farbe und Breite; per Ziehen umstellen, auch in ein anderes Fach.
- **Register** im Ordner mit eigener Farbe und Reihenfolge.
- **Dokumente ablegen** aus den freigegebenen Ordnern der NAS: Datei-Auswahl mit Filter und Vorschau, mehrere Dateien
  auf einmal, Datum und Schlagworte. Die Dateien bleiben, wo sie sind – das Regal speichert nur Verweise.
- **Ein Dokument an mehreren Orten**, verschieben oder zusätzlich ablegen (Dialog oder Ziehen auf ein Register).
- **Vorschau** von PDF und Bildern im Ordner, Öffnen in neuem Tab, Herunterladen.
- **Titel, Datum, Notiz und Schlagworte** pro Dokument, **Suche** in der Kopfzeile, Schlagwort-Wolke.
- **Rechte:** pro Regal (ansehen/bearbeiten, „für alle sichtbar“) und pro Freigabe wie in DSM – die App übernimmt bei
  jeder DSM-Anmeldung, welche Freigaben das Konto lesen darf. Eigene Konten bekommen Freigaben vom Admin.
- **Verwaltung → Freigaben:** freigegebene Ordner fürs Regal einschalten, Zugriff des Paketbenutzers prüfen.
- **Wiederfinden:** nächtliche Prüfung, ob die Dateien noch da sind; verschobene oder umbenannte Dateien werden über
  den SHA-256-Fingerabdruck in den eingeschalteten Freigaben wiedergefunden (auch per Knopf).
- **Plattform** (aus IT-Dokumentation übernommen): eigenes DSM-Fenster mit Single Sign-on, Login mit DSM-Konto inkl.
  Zwei-Faktor-Code, vier Designs, Name und Logo, nächtliche Datensicherung, Updates übers Paket-Zentrum,
  Änderungsprotokoll mit CSV-Export, Port änderbar, Testmail über eigenen SMTP-Server.

[0.8.1]: https://github.com/rinkelzz/ordner-regal/releases/tag/v0.8.1
[0.8.0]: https://github.com/rinkelzz/ordner-regal/releases/tag/v0.8.0
[0.7.0]: https://github.com/rinkelzz/ordner-regal/releases/tag/v0.7.0
[0.6.1]: https://github.com/rinkelzz/ordner-regal/releases/tag/v0.6.1
[0.6.0]: https://github.com/rinkelzz/ordner-regal/releases/tag/v0.6.0
[0.5.2]: https://github.com/rinkelzz/ordner-regal/releases/tag/v0.5.2
[0.5.1]: https://github.com/rinkelzz/ordner-regal/releases/tag/v0.5.1
[0.5.0]: https://github.com/rinkelzz/ordner-regal/releases/tag/v0.5.0
[0.4.0]: https://github.com/rinkelzz/ordner-regal/releases/tag/v0.4.0
[0.3.1]: https://github.com/rinkelzz/ordner-regal/releases/tag/v0.3.1
[0.3.0]: https://github.com/rinkelzz/ordner-regal/releases/tag/v0.3.0
[0.2.1]: https://github.com/rinkelzz/ordner-regal/releases/tag/v0.2.1
[0.2.0]: https://github.com/rinkelzz/ordner-regal/releases/tag/v0.2.0
[0.1.1]: https://github.com/rinkelzz/ordner-regal/releases/tag/v0.1.1
[0.1.0]: https://github.com/rinkelzz/ordner-regal/releases/tag/v0.1.0
