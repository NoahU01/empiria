"""Bilder KW 48/49 (23.11.–06.12.2026), Texte in Supabase beitraege 145–157 (aus dem Kurzinterview KW 46, Ticket 273).
Bildlogik wie KW 46/47: echte Fotos aus „02 Bilder“, höchstens eine Satzkarte pro Woche (24.11. und 06.12.),
Text im Bild nie gleich dem ersten Satz des Beitrags."""
LORA = "font:700 %dpx/1.1 Lora,Georgia,serif;letter-spacing:-.015em"


def sektionen(NAME, vb, SYS):
    weiss_name = ''   # Daniel 13.12.2026: nie mehr nur den Namen aufs Bild („typisches KI-Ding“)

    def pur(pid, bild, pos, sw=False):
        return '<section class="p vollbild" id="%s">%s</section>' % (pid, vb(bild, pos, sw))   # ohne Namenszeile, ohne Verlauf (13.12.2026)

    def wort(pid, bild, pos, wort_):
        # Foto mit Verlauf und einem Wort unten
        return """<section class="p vollbild" id="%s">%s<div class="verlauf" style="height:40%%"></div><div class="unten"><p class="satz" style="font-size:112px">%s</p></div></section>""" % (pid, vb(bild, pos), wort_)

    def uhr(pid, bild, pos, chip):
        return '<section class="p vollbild" id="%s">%s<span class="chip">%s</span><div class="verlauf" style="height:14%%"></div>%s</section>' % (pid, vb(bild, pos), chip, weiss_name)

    def kritzel(pid, bild, pos, text, links=520, oben=150, breite=500, durchgestrichen=False, groesse=92):
        f = groesse / 120  # Strich wächst mit der Schrift (Daniel 30.11.2026: „Kickoff“ präsenter)
        strich = ('<svg viewBox="0 0 1080 1350" style="position:absolute;inset:0" fill="none" stroke="#e8261c" stroke-width="%d" stroke-linecap="round">'
                  '<path d="M%d %d C %d %d, %d %d, %d %d"/></svg>' % (round(9 * f), links - 20, oben + 70 * f, links + breite * .3, oben + 40 * f, links + breite * .65, oben + 80 * f, links + breite - 30, oben + 50 * f)) if durchgestrichen else ""
        return """<section class="p vollbild" id="%s">%s
  <p style="position:absolute;left:%dpx;top:%dpx;width:%dpx;transform:rotate(-4deg);font:700 %dpx/1.02 Caveat,cursive;color:#1a1817">%s</p>%s
</section>""" % (pid, vb(bild, pos), links, oben, breite, groesse, text, strich)

    def satz_oben(pid, bild, pos, satz):
        return """<section class="p vollbild" id="%s">%s<div style="position:absolute;inset:0 0 auto 0;height:46%%;background:linear-gradient(180deg,rgba(26,24,23,.82),rgba(26,24,23,0))"></div>
  <p style="position:absolute;left:80px;right:80px;top:60px;font:700 58px/1.12 Poppins,sans-serif;letter-spacing:-.01em;color:#fff">%s</p></section>""" % (pid, vb(bild, pos), satz)

    def satz_unten(pid, bild, pos, satz):
        # Foto mit einem Satz unten, ohne Markierung (Daniel 20.11.2026: weiße Satzkarte „sieht nach nichts aus“)
        return """<section class="p vollbild" id="%s">%s<div class="verlauf" style="height:42%%"></div><div class="unten"><p class="satz" style="font-size:66px">%s</p></div></section>""" % (pid, vb(bild, pos), satz)

    def frage_gross(pid, bild, pos, satz):
        # große Frage in Poppins unten auf dunklem Verlauf, ohne Markierung (Daniel 22.11.2026: stärker als Handschrift)
        return """<section class="p vollbild" id="%s">%s<div class="verlauf" style="height:50%%"></div>
  <p style="position:absolute;left:72px;right:72px;bottom:96px;font:800 84px/1.06 Poppins,sans-serif;letter-spacing:-.02em;color:#fff">%s</p></section>""" % (pid, vb(bild, pos), satz)

    def sprachnachricht(pid, bild, pos, dauer, oben=False):
        # Foto mit Sprachnachricht-Blase: dunkle Blase, gelber Abspielknopf, Wellenform (Daniel 30.11.2026: nie Schwarz auf Weiß)
        hoehen = [18, 34, 52, 28, 64, 44, 80, 56, 36, 70, 92, 60, 40, 76, 50, 30, 62, 84, 46, 26, 58, 38, 22, 48, 30, 18]
        balken = "".join('<i style="display:block;width:9px;height:%dpx;border-radius:5px;background:#fff;opacity:%s"></i>' % (h, "1" if k < 11 else ".45") for k, h in enumerate(hoehen))
        return """<section class="p vollbild" id="%s">%s<div class="verlauf" style="height:38%%"></div>
  <div style="position:absolute;left:64px;right:64px;%s;display:flex;align-items:center;gap:30px;padding:22px 40px 22px 22px;border-radius:60px;background:rgba(26,24,23,.9)">
    <span style="flex:none;width:96px;height:96px;border-radius:50%%;background:#ffed00;display:flex;align-items:center;justify-content:center">
      <svg width="38" height="43" viewBox="0 0 44 50" style="margin-left:6px"><path d="M4 3 L41 25 L4 47 Z" fill="#1a1817"/></svg></span>
    <span style="flex:1;display:flex;align-items:center;justify-content:space-between;height:96px">%s</span>
    <span style="flex:none;font:600 38px Poppins,sans-serif;color:#fff">%s</span>
  </div>%s</section>""" % (pid, vb(bild, pos), "top:90px" if oben else "bottom:132px", balken, dauer, weiss_name)

    def satzkarte(pid, satz, groesse=104):
        # Satzkarte der Woche: Schwarz auf Weiß, ohne Markierung
        return """<section class="p" id="%s" style="padding:84px;background:#fff">
  <p style="position:absolute;left:84px;right:84px;top:420px;%s;color:#1a1817">%s</p>
  %s</section>""" % (pid, LORA % groesse, satz, NAME)

    return [
        satz_unten("rp44", "foto-seminarraum-hemd.jpg", "20% 50%", "Manchmal sind 70 Prozent genau richtig."),  # 24.11. neues Thema (Daniel 20.11.2026: Strategieberater-Thema raus)
        uhr("rp45", "foto-fenster-anzug.jpg", "40% 40%", "Tag 1 nach dem Strategiebeschluss"),  # Daniel 22.11.2026: „Danach.“ sinnbefreit                        # 25.11. (146) Strategie in der Schublade
        frage_gross("rp46", "foto-vorschlaghammer.jpg", "50% 30%", "Wie fahren wir unsere Strategie bewusst gegen die Wand?"),  # 26.11. (147) Daniel 26.11.2026: Text dreht sich um Strategie, nicht Projekt; Daniel 22.11.2026: Foto mit kaputtem Vorschlaghammer
        pur("rp47", "foto-buero-flagge.jpg", "75% 40%"),  # foto-schreiben lief schon am 27.10.                         # 27.11. (148) drei Abende
        pur("rp48", "foto-fruehstueck.jpg", "50% 40%"),  # sw-hoodie = buero-stehend (04.12.)                                        # 27.12. (149) bis Daniels Foto der gelben E-Gitarre kommt
        satz_oben("rp49", "foto-gold.jpg", "50% 30%", "Regeln biegen,<br>ohne sie zu brechen."),  # 28.11. (150) Monopoly – Porträt statt Spielbrett
        wort("rp50", "foto-arena.jpg", "40% 50%", "Wir sind nicht<br>bei Olympia."),                        # 30.11. (151) Dabei sein ist alles gilt im Job nicht
        kritzel("rp51", "foto-konferenz-lang.jpg", "35% 50%", "Kickoff", 415, 260, 540, True, 220),  # 01.12. (152) gestrichener Kickoff
        frage_gross("rp52", "foto-unterwegs-laptop.jpg", "45% 50%", "Was greifbar ist,<br>wird angreifbar.<span style=\"display:block;margin-top:64px;font-size:46px;font-weight:600;letter-spacing:0\">… und genau das will ich!</span>"),  # 02.12. (153) greifbar = angreifbar
        pur("rp53", "foto-praesentation.jpg", "35% 50%"),                                    # 29.11. (154) „sehr anstrengend“ – Satz bleibt im Text
        uhr("rp54", "foto-gang.jpg", "47% 50%", "Dienstag, 14:10 · nach der Mittagspause"),  # 03.12. (155) Walk and Talk, echte Aufnahmezeit IMG_5200
        pur("rp55", "foto-buero-stehend.jpg", "55% 50%"),                                    # 04.12. (156) Selbstständigkeit
        sprachnachricht("rp56", "foto-gong-daumen.jpg", "40% 50%", "0:14", True),  # foto-zeigt lief schon am 07.11. als foto-zeigen                         # 05.12. (157) Sprachnachricht statt Satzkarte
    ]
