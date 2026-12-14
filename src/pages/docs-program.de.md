# Anleitung Program

<p class="lede">Spectacast Program ist der Ablauf aller Säle: die Listen der Vorträge und Live-OPs, auf Bildschirme und Uhrzeiten gelegt, vorbereitet und über Director auf Sendung geschickt.</p>

## Was Sie brauchen

- Eine Veranstaltung in [Pass](/de/hilfe/pass/) mit ihren Tagen und Sessions. Die Tageszeiten der Zeitleiste reichen von der ersten bis zur letzten Session.
- Um Punkte vorzubereiten und auf Sendung zu schicken: [Director](/de/hilfe/director/) in der Regie, von Pass aus über das Internet erreichbar. Diese Verbindung richten wir mit Ihnen ein.

## Öffnen

Öffnen Sie **Programm** über das App-Menü oben links in Pass, oder gehen Sie zu [spectacast.com/program](/program). Melden Sie sich mit Ihrem Spectacast-Konto an oder mit einem Schlüssel, der nur Program öffnet: Legen Sie ihn in Pass unter **Teilnehmende**, **API-Schlüssel** mit dem Bereich **Programm-App** für die Person an, die das Programm führt. Dieser Schlüssel öffnet sonst nichts von Pass.

## Die Listen importieren

Drücken Sie **Excel importieren…** und wählen Sie eine oder mehrere Listen (`.xlsx` oder CSV), eine Zeile pro Punkt. Die erste Zeile benennt die Spalten: wer (`speaker` oder `surgeon`), was (`title` oder `procedure`), `hospital`, `city`, `day` und, falls vorhanden, `screen`, eine Startzeit, die Minuten und ein `clip`.

Bevor etwas gespeichert wird, zeigt Program jede Zeile mit dem, was es bereinigt hat (Datumsangaben als Text, Namen in Großbuchstaben, dieselbe Stadt in zwei Schreibweisen), und Sie können es dort korrigieren. Ein erneuter Import einer Liste aktualisiert ihre Punkte, ohne Ihre Korrekturen rückgängig zu machen.

## Den Tag planen

- Ziehen Sie einen Punkt aus **Einzuplanen** auf einen Bildschirm und eine Uhrzeit; ziehen Sie seinen unteren Rand, um die Minuten zu ändern.
- Klicken Sie auf einen Punkt, um seine Texte, seinen Typ (Zoom, VOD, Infotafel…), den Zoom-Raum, aus dem er kommt, oder seinen Clip zu ändern. Änderungen werden beim Tippen gespeichert.
- **Zeitplan** zeigt eine Spalte pro Bildschirm, **Zeilen** eine Zeile pro Bildschirm, **Spalten** eine Liste pro Bildschirm. **Einpassen** zeigt den ganzen Tag.
- Ein rot gestrichelter Rand markiert einen Punkt, der sich mit einem anderen überschneidet, außerhalb der Tageszeiten liegt oder ein VOD ohne Clip ist.
- Strg+Z macht die letzte Änderung rückgängig; die Pfeiltasten verschieben den gewählten Punkt um 5 Minuten.

## Auf Sendung

Im Fenster eines Punkts schickt **Vorbereiten** ihn in die Preview des Bildschirms in Director, mit Bauchbinde und Szene. **Starten** drückt Transition, oder der Saal drückt es selbst, und Program liest die tatsächliche Startzeit aus Director. **Beenden** schließt ihn ab. Der Kopf eines Bildschirms zeigt einen roten Punkt, solange etwas auf Sendung ist.

Für die Regie zeigt **Vollbild** im ⋯-Menü eine Kachel pro Bildschirm mit dem, was auf Sendung ist, den verbleibenden Minuten und dem, was folgt. Dort lässt sich nichts ändern.

## Nach der Veranstaltung

**Verlauf** listet jeden Schritt mit Person und Uhrzeit. **Tatsächliches Programm (CSV)** gibt die geplanten und die tatsächlichen Zeiten jedes Punkts nebeneinander aus.
