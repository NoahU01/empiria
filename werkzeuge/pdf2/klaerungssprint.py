"""PDF „Klärungssprint 2027“ für den BudgetRetter (01.12.2026).

Two-Pager hinter der ersten Angebotskarte der Seite budget-retter-3. Aufbau nach
dem Muster ALH Phase 1 (~/Projekte/alh/entwicklung/stufe1-onepager.html):
Zuhören und entwerfen → Schärfen und festlegen → Sauber ausarbeiten.
Keine Preise (Daniel, 01.12.2026).

Schriftsystem (wie alle PDFs 2.0, nur Bausteine aus lib.py):
  Lora 700 – H1 mit gelbem Marker (eine Größe), H2/H3 der Bausteine
  Poppins – Fließtext und Lead in den Größen der Bausteine, Kicker als Versalzeile
  Farben: Tinte, ein Grau, Gelb nur als Marker und als Fläche
"""
from lib import (titelseite, seite, kopf, kicker, zeitstrahl, kontaktdaten, dokument)
from _strategie_teile import TEAM3_CSS, LISTE_CSS, liste

TITEL = "Klärungssprint 2027 – BudgetRetter – empiria"
T = "Klärungssprint 2027"
N = 2

# Das Zeichen des BudgetRetters (derselbe Wecker wie auf der Seite)
WECKER = ('<svg viewBox="0 0 100 100" style="width:92mm" fill="none" stroke="#1a1817" stroke-width="9" '
          'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
          '<circle cx="50" cy="54" r="33"/><path d="M50 37v17l9 9"/><path d="M21 13 8 26"/><path d="M79 13 92 26"/></svg>')

CSS = TEAM3_CSS + LISTE_CSS + """
.band.team3 .kontaktdaten { margin-top: 7mm; }
"""


def bauen():
    s1 = seite(titelseite(
        "BudgetRetter · Klärungssprint", 'Mit klarem Zielbild<br><span class="hl">in 2027 starten.</span>',
        "Wie würdest Du Deinen Bereich morgen neu gründen? Im Klärungssprint beantworten wir diese Frage noch im Dezember. "
        "Im Januar startest Du auf einer sauberen Basis ins neue Jahr: mit Zielbild, Stoßrichtungen und Fahrplan.",
        WECKER,
        [("Für wen", "Abteilungs- &amp; Bereichsleitungen"), ("Im Dezember", "Alle drei Schritte"),
         ("Im Januar", "Start auf sauberer Basis"), ("Rechnung", "Noch in diesem Jahr")]))

    vorliegt = [
        ("", "Zielbild und Grundstory", "<p>Wofür Dein Bereich steht, welches Problem er löst und welchen Mehrwert er stiftet.</p>"),
        ("", "Geschäfts- und Organisations&shy;modell", "<p>Wie der Bereich künftig arbeitet und aufgestellt ist, auf Skizzenebene vollständig.</p>"),
        ("", "Stoßrichtungen", "<p>Die Wege zum Zielbild, so wie sie im Workshop erarbeitet wurden.</p>"),
        ("", "Fahrplan erstes Quartal 2027", "<p>Die nächsten Schritte, abgestimmt und mit klarer Verantwortung.</p>"),
    ]
    s2 = seite(
        kopf(T) + '<div class="rand weiss" style="padding-top:12mm">' + kicker("So läuft der Klärungssprint")
        + '<h2>Drei Schritte, <span class="hl">ein Ergebnis.</span></h2>'
        + '<p class="lead">Alle drei Schritte liegen im Dezember. Im Januar startest Du auf einer sauberen Basis ins neue Jahr.</p>'
        + zeitstrahl([("01", "Zuhören und entwerfen",
                       "Du und die Personen, die Deinen Bereich prägen, schildern in Einzelgesprächen ihre Sicht. "
                       "Daraus entsteht ein erster Entwurf mit Skizzen."),
                      ("02", "Schärfen und festlegen",
                       "Am Workshop-Tag schärfen wir den Entwurf und leiten erste Stoßrichtungen ab, mit der Frage: "
                       "Woran wären wir in zwei bis drei Jahren gescheitert? Am Abend steht fest, was ab Januar passiert."),
                      ("03", "Sauber ausarbeiten",
                       "Daniel arbeitet die Ergebnisse des Workshops sauber aus. Noch im Dezember liegen die Unterlagen vor.")])
        + kicker("Womit Du ins neue Jahr startest").replace('class="kicker"', 'class="kicker" style="margin-top:9mm"')
        + liste(vorliegt)
        # Kontakt kompakt: die drei Kontaktdaten in einer Zeile (Klasse team3 wie im
        # Strategie-PDF). Mit Foto passt der Ablauf nicht mehr auf zwei Seiten.
        + '</div><div class="band band--gelb wachsen mitte team3" style="margin-top:9mm">' + kicker("Dein direkter Draht zu uns")
        + '<h2>Aus Gespräch wird Klarheit.</h2>'
        + kontaktdaten()
        + '</div>', 2, N)
    return dokument(TITEL, [s1, s2], extra_css=CSS)
