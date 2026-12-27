"""Bilder KW 50/51 (07.–20.12.2026), Texte in Supabase beitraege 176–189 (Daniel 30.11.2026: „geile Posts“, jedes mit Bild).
Bildlogik: echte, bisher unbenutzte Fotos aus „02 Bilder“ (Bildvergleich gegen alle Assets), kein Format doppelt je Woche außer Foto pur,
nie Schwarz auf Weiß, Text im Bild nie gleich dem ersten Satz des Beitrags."""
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

    def sprachnachricht(pid, bild, pos, dauer):
        # Foto mit Sprachnachricht-Blase: dunkle Blase, gelber Abspielknopf, Wellenform (Daniel 30.11.2026: nie Schwarz auf Weiß)
        hoehen = [18, 34, 52, 28, 64, 44, 80, 56, 36, 70, 92, 60, 40, 76, 50, 30, 62, 84, 46, 26, 58, 38, 22, 48, 30, 18]
        balken = "".join('<i style="display:block;width:9px;height:%dpx;border-radius:5px;background:#fff;opacity:%s"></i>' % (h, "1" if k < 11 else ".45") for k, h in enumerate(hoehen))
        return """<section class="p vollbild" id="%s">%s<div class="verlauf" style="height:38%%"></div>
  <div style="position:absolute;left:64px;right:64px;bottom:132px;display:flex;align-items:center;gap:30px;padding:22px 40px 22px 22px;border-radius:60px;background:rgba(26,24,23,.9)">
    <span style="flex:none;width:96px;height:96px;border-radius:50%%;background:#ffed00;display:flex;align-items:center;justify-content:center">
      <svg width="38" height="43" viewBox="0 0 44 50" style="margin-left:6px"><path d="M4 3 L41 25 L4 47 Z" fill="#1a1817"/></svg></span>
    <span style="flex:1;display:flex;align-items:center;justify-content:space-between;height:96px">%s</span>
    <span style="flex:none;font:600 38px Poppins,sans-serif;color:#fff">%s</span>
  </div>%s</section>""" % (pid, vb(bild, pos), balken, dauer, weiss_name)

    def quer(pid, bild, pos, satz):
        # Querformat-Foto oben ganz zeigen (z. B. mehrere Personen), dunkles Band mit Satz darunter (Daniel 07.12.2026)
        img = vb(bild, pos).replace('style="', 'style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;', 1)
        return """<section class="p" id="%s" style="background:#1a1817">
  <div style="position:absolute;left:0;top:0;width:1080px;height:810px;overflow:hidden">%s</div>
  <p style="position:absolute;left:80px;right:80px;top:880px;%s;color:#fff">%s</p>%s</section>""" % (pid, img, LORA % 72, satz, weiss_name)

    def quer_gelb(pid, bild, pos, satz):
        # Querformat-Foto groß oben (70 %), gelbe Fläche mit großem Satz darunter – statt dunklem Band (Daniel 27.12.2026: „sieht aus wie ein Nachruf“)
        img = vb(bild, pos).replace('style="', 'style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;', 1)
        return """<section class="p" id="%s" style="background:#fff400">
  <div style="position:absolute;left:0;top:0;width:1080px;height:945px;overflow:hidden">%s</div>
  <div style="position:absolute;left:80px;right:80px;top:945px;bottom:0;display:flex;align-items:center">
    <p style="margin:0;font:600 76px/1.12 Lora,Georgia,serif;letter-spacing:-.015em;color:#1a1817">%s</p></div></section>""" % (pid, img, satz)

    import os as _os, re as _re
    _sprite = open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "seiten-vorlage.html"), encoding="utf-8").read()
    _m = _re.search(r'<symbol id="ic-forward" viewBox="([^"]+)">(.*?)</symbol>', _sprite, _re.S)
    PFEIL = '<svg viewBox="%s" aria-hidden="true" style="width:100%%;height:100%%;display:block">%s</svg>' % (_m.group(1), _m.group(2).strip())

    def quer_gelb_pfeil(pid, bild, pos, satz):
        # Wie Satzkarte Gelb: Foto oben, gelbe Fläche unten mit Satz und angeschnittenem schwarzem Doppelpfeil (Daniel 27.12.2026)
        img = vb(bild, pos).replace('style="', 'style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;', 1)
        return """<section class="p" id="%s" style="background:#fff400;overflow:hidden">
  <div style="position:absolute;left:0;top:0;width:1080px;height:900px;overflow:hidden">%s</div>
  <div style="position:absolute;width:560px;height:560px;right:-190px;bottom:-200px;color:#1a1817">%s</div>
  <div style="position:absolute;left:80px;width:640px;top:900px;bottom:0;display:flex;align-items:center">
    <p style="margin:0;font:600 60px/1.14 Lora,Georgia,serif;letter-spacing:-.015em;color:#1a1817;white-space:nowrap">%s</p></div></section>""" % (pid, img, PFEIL, satz)

    def kasten(pid, bild, pos, kicker, oben, unten):
        # Volksfest-Kasten / Posting im Posting: graue Fläche, weiße Karte, oben und unten weiß mit Text, Foto in der Mitte (Daniel 27.12.2026)
        img = vb(bild, pos).replace('style="', 'style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;', 1)
        return """<section class="p" id="%s" style="background:#ece9e5">
  <div style="position:absolute;inset:64px;border-radius:34px;background:#fff;border:2px solid #ddd8d2;overflow:hidden;display:flex;flex-direction:column">
    <div style="flex:1;display:flex;flex-direction:column;justify-content:center;padding:0 52px">
      <small style="font:700 22px/1 Poppins,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#6b6762">%s</small>
      <p style="margin:18px 0 0;font:600 46px/1.16 Lora,Georgia,serif;letter-spacing:-.01em;color:#1a1817">%s</p></div>
    <div style="position:relative;flex:0 0 714px">%s</div>
    <div style="flex:1;display:flex;align-items:center;padding:0 52px">
      <p style="margin:0;font:600 46px/1.16 Lora,Georgia,serif;letter-spacing:-.01em;color:#1a1817">%s</p></div>
  </div></section>""" % (pid, kicker, oben, img, unten)

    def foto(pid, bild, pos):
        # Foto ohne Namenszeile und ohne Verlauf (Daniel 08.12.2026: Name auf dem Foto macht keinen Sinn)
        return '<section class="p vollbild" id="%s">%s</section>' % (pid, vb(bild, pos))

    def satzkarte(pid, satz, groesse=104):
        # Satzkarte der Woche: Schwarz auf Weiß, ohne Markierung
        return """<section class="p" id="%s" style="padding:84px;background:#fff">
  <p style="position:absolute;left:84px;right:84px;top:420px;%s;color:#1a1817">%s</p>
  %s</section>""" % (pid, LORA % groesse, satz, NAME)

    return [
        kritzel("rp57", "foto-polo-brille.jpg", "50% 40%", "8,49 %?!", 50, 40, 620, False, 150),          # 07.12. (176) 29 Händler
        frage_gross("rp58", "foto-chesterfield-anzug.jpg", "50% 40%", "Der Vorstand<br>wartet auf dich."),       # 08.12. (177) nur ich verstanden
        satz_oben("rp59", "foto-skizzenwand.jpg", "50% 40%", "Der Porsche macht dich<br>nicht zum besseren Fahrer."),  # 09.12. (178) KI-Agenten
        wort("rp60", "foto-gang-orange.jpg", "50% 40%", "Alarmmodus."),                                        # 10.12. (179) beförderte Führungskraft
        # rp61 Bühne gestrichen (Daniel 01.12.2026: Thema und Bild hatten wir schon)                                                 # 11.12. (180) Vertriebstagung
        satz_unten("rp62", "foto-polo-besprechung.jpg", "50% 40%", "Hauptsache, das Ding läuft."),  # Chesterfield-Serie schon am 08.12.          # 12.12. (181) Rampenlicht
        pur("rp63", "foto-atrium-anzug.jpg", "50% 40%"),  # sw-flipcharts lief schon als v1                                             # 13.12. (182) keinen Strategieberater
        pur("rp64", "foto-seminar-brezel.jpg", "55% 50%"),  # Folie „3 goldene Regeln“ erzählt das Seminar# 14.12. (183) Schublade
        pur("rp65", "foto-terrasse-polo.jpg", "72% 50%"),  # Schild „When nothing goes right, go left!“ trägt das Bild  # 15.12. (184) Entscheider impfen – foto-draussen-schal (Weihnachtsbaum) für 23./24.12. aufgehoben
        satz_unten("rp66", "foto-leinwand-pullover.jpg", "50% 50%", "Die erste Seite entscheidet."),             # 16.12. (185) falsche Flugebene
        pur("rp67", "foto-zehn-meter.jpg", "50% 50%"),                                                       # 17.12. (186) LinkedIn-Skeptiker
        wort("rp68", "foto-london-shard.jpg", "50% 40%", "Vertrauen."),  # London, The Shard (Daniel 01.12.2026: Flughafen verbindet keiner mit London)                                   # 18.12. (187) London
        frage_gross("rp69", "foto-strickpulli.jpg", "50% 40%", "Warten ist<br>keine Strategie."),               # 19.12. (188) Abi
        pur("rp70", "foto-anzug-balkon.jpg", "45% 50%"),  # 06.12. (189) mittendrin, vom 20.12. vorgezogen (Daniel 01.12.2026)
        satz_oben("rp71", "foto-hafen-muetze.jpg", "50% 50%", "Klarheit zeigt,<br>dass du es im Griff hast."),  # 20.12. neuer Post Pitch (Daniel 01.12.2026: Bauch-Text verworfen)
        foto("rp72", "foto-gute-stube-waffel.jpg", "50% 50%"),                                    # 11.12. Gute Stube Crailsheim (Daniel 07.12.2026: früh bringen)
        quer("rp73", "foto-agentur-walk.jpg", "50% 50%", "Die Zukunft der Agentur,<br>im Gehen besprochen."),                                         # 21.12. Strategieworkshop Agentur – Personen im Bild, Freigabe nötig
        kritzel("rp74", "foto-primzahlenwand.jpg", "50% 50%", "P(6) = 1/6", 600, 70, 440, False, 110),  # 22.12. Würfel und Elementarschäden
        wort("rp75", "foto-kiosk-spezi.jpg", "50% 50%", "Vorgeprägt."),                           # 23.12. Kiosk und Paulaner Spezi
        pur("rp76", "foto-nutella-schild.jpg", "50% 50%"),                                       # 26.12. Nutella – Erwartungsmanagement
        foto("rp77", "foto-sv-akademie-workshop.jpg", "30% 50%"),                                # 09.12. Workshop-Post, Tag 2 Strategieworkshop (Daniel 08.12.2026)
        foto("rp78", "foto-gute-stube-sitzend.jpg", "55% 50%"),                                   # 11.12. zweites Bild: Daniel in der Hütte (Daniel 09.12.2026)
        foto("rp79", "foto-circle-of-concern.jpg", "50% 50%"),                                     # 12.12. Circle of Concern statt Rampenlicht (Daniel 10.12.2026)
        satz_oben("rp80", "foto-anzug-gang-hell.jpg", "50% 40%", "Tempo oder Tiefe?"),                     # 13.12. richtige Methode (Daniel 11.12.2026, Lieblingsfoto IMG_7860)
        foto("rp81", "foto-latte-macchiato.jpg", "50% 40%"),                                       # 16.12. Komfortzone, Bild 1 (Daniel 11.12.2026: Café-Bild nicht stark genug)
        foto("rp84", "foto-workshop-strategie-ipad.jpg", "50% 40%"),                               # 16.12. Bild 2: Flipchart „Workshop Strategie“
        foto("rp82", "foto-stuttgart-wegweiser.jpg", "50% 50%"),                                   # 13.12. Stuttgart im Nebel, Wegweiser (ersetzt Tempo oder Tiefe, Daniel 11.12.2026)
        foto("rp83", "foto-stuttgart-nebel.jpg", "50% 50%"),                                       # 13.12. zweites Bild: Nebel statt Ausblick
        foto("rp85", "foto-bus-ipad.jpg", "50% 50%"),                                              # 19.12. Erst die Rollen, dann die Namen (Daniel 19.12.2026)
        foto("rp86", "foto-workshop-morgensonne.jpg", "35% 50%"),                                  # 21.12. Workshop: erst die Fragen an die Daten (IMG_8791)
        foto("rp87", "foto-themenwand.jpg", "40% 50%"),                                           # 22.12. Führungskreis ohne mich, Zieltapete
        foto("rp88", "foto-buero-polo.jpg", "50% 40%"),                                            # 23.12. Turbo statt Strategieberater
        foto("rp89", "foto-draussen-schal.jpg", "50% 50%"),                                        # 24.12. Heiligabend, Anerkennung von der Familie
        foto("rp90", "foto-sw-nachdenklich.jpg", "50% 50%"),                                       # 25.12. Versicherung ist ein Kosmos
        foto("rp91", "foto-schreiben.jpg", "60% 50%"),                                             # 26.12. Einladung bewusst nicht entschieden
        foto("rp92", "foto-zeigt.jpg", "55% 50%"),                                                 # 27.12. Du bist das Problem
        foto("rp93", "foto-flipcharts.jpg", "40% 50%"),                                            # 29.12. Alphatiere früh einbinden
        foto("rp94", "foto-gelbes-bild.jpg", "50% 35%"),                                           # 30.12. Aufwand als drittes Kriterium (IMG_8350)
        foto("rp95", "foto-lampe-abend.jpg", "50% 35%"),                                           # 31.12. Frist und Meilenstein (IMG_7952)
        foto("rp96", "foto-dach-sonnenaufgang.jpg", "40% 50%"),                                    # 01.01. Auch dein Leben hat ein Geschäftsmodell (IMG_8794)
        foto("rp97", "foto-besprechung-cafe.jpg", "45% 50%"),                                      # 02.01. Der Auftritt entscheidet (IMG_7837)
        foto("rp98", "foto-steinbogen.jpg", "50% 35%"),                                            # 03.01. Mit Machern arbeiten (IMG_8407)
        pur("rp99", "foto-kaugummiparkplatz.jpg", "50% 50%"),                                      # 04.01. Kaugummiparkplatz Parkhaus Stuttgart (Daniel 21.12.2026)
        foto("rp100", "foto-hell-shirt.jpg", "50% 30%"),                                           # 31.12. Bauchentscheidungen, danach dazu stehen (IMG_7951)
        quer_gelb_pfeil("rp101", "foto-agentur-walk.jpg", "50% 50%", "Die großen Fragen<br>kommen beim Gehen."),   # 28.12. Variante 1: gelbe Fläche mit angeschnittenem Doppelpfeil
        kasten("rp102", "foto-agentur-walk.jpg", "50% 50%", "Strategieworkshop · Agentur", "Wie bleibt die Agentur in Zeiten von KI zukunftsfähig?", "Die Antwort findet man selten am Konferenztisch."),   # 28.12. Variante 2: Volksfest-Kasten
    ]
