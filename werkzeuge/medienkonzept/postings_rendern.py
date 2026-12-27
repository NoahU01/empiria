#!/usr/bin/env python3
"""Rendert die Posting-Bilder aus postings-vorlage.html (1080 × 1350, JPG) und das Dokument als PDF.
    python3 werkzeuge/medienkonzept/postings_rendern.py
Ziel: site/assets/projekte/medienkonzept/postings/
"""
import os, sys, shutil, subprocess, threading, http.server, functools, socketserver
HIER = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.abspath(os.path.join(HIER, "..", "..", "site"))
ZIEL = os.path.join(SITE, "assets", "projekte", "medienkonzept", "postings")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
BILDER = ["p1", "p2", "p3", "p4", "p5", "d1", "d2", "d3", "d4", "d5", "d6", "s1", "n1", "k1", "m1", "z1", "t1", "c1", "k2", "m2", "m3", "w2", "z2", "sz3", "sz4", "sz5", "sa3", "sa4", "sa5", "fr3", "fr4", "fr5", "mo3", "mo4", "mo5", "wz3", "wz4", "wz5", "ei3", "ei4", "ei5", "dk2", "dk3", "dk4", "dk5", "sz6", "kt1", "kt2", "kt3", "ss3", "ss4", "ss5", "ss6", "rp01", "rp02", "rp03", "rp04", "rp05", "rp07", "rp08", "rp09", "rp10", "rp11", "rp12", "rp13", "rp14", "rp15", "rp16", "rp17", "rp18", "rp19", "rp20", "rp21", "rp22", "rp23", "rp24", "rp25", "rp26", "ex1", "ex2", "ex3", "st1", "st2", "st3a", "st3b", "st3c", "st3d", "st3e", "st4", "s1b", "s1c", "s2b", "s2c", "s3b", "s3c", "s4b", "s4c", "rp27", "ka1", "ka2", "ka3", "ka4", "ka5", "rp28", "rp29", "rp30", "rp31", "rp32", "rp33", "rp34", "rp35", "rp36", "rp37", "rp38", "rp39", "rp40", "rp41", "rp42", "rp43", "rp44", "rp45", "rp46", "rp47", "rp48", "rp49", "rp50", "rp51", "rp52", "rp53", "rp54", "rp55", "rp56", "rp57", "rp58", "rp59", "rp60", "rp61", "rp62", "rp63", "rp64", "rp65", "rp66", "rp67", "rp68", "rp69", "rp70", "rp71", "rp72", "rp73", "rp74", "rp75", "rp76", "rp77", "rp78", "rp79", "rp80", "rp81", "rp82", "rp83", "rp84", "rp85", "rp86", "rp87", "rp88", "rp89", "rp90", "rp91", "rp92", "rp93", "rp94", "rp95", "rp96", "rp97", "rp98", "rp99", "rp100", "rp101", "rp102"]

def main():
    # Aufruf mit IDs (z. B. rp44 rp45) rendert nur diese Bilder und lässt das PDF aus (Daniel, 18.11.2026)
    nur = [a for a in sys.argv[1:] if a in BILDER]
    os.makedirs(ZIEL, exist_ok=True)
    tmp = os.path.join(SITE, "_postings_tmp.html")
    shutil.copy(os.path.join(HIER, "postings-vorlage.html"), tmp)
    class Leise(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    h = functools.partial(Leise, directory=SITE)
    srv = socketserver.TCPServer(("127.0.0.1", 0), h); port = srv.server_address[1]
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        for b in (nur or BILDER):
            png = os.path.join(ZIEL, b + ".png")
            subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                            "--window-size=1080,1350", "--virtual-time-budget=6000",
                            f"--screenshot={png}", f"http://127.0.0.1:{port}/_postings_tmp.html#{b}"],
                           capture_output=True, timeout=120)
            subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "88", png,
                            "--out", os.path.join(ZIEL, b + ".jpg")], capture_output=True)
            os.remove(png)
            print(b, "ok")
        if nur:
            return
        # Dokument als PDF (LinkedIn-Dokumentbeitrag): Seiten d1–d6
        open(tmp, "w", encoding="utf-8").write(open(os.path.join(HIER, "postings-vorlage.html"), encoding="utf-8").read()
            .replace("<body>", '<body class="druck">')
            .replace("</style>", ".druck section[id^=p],.druck section[id^=s],.druck section[id^=n],.druck section[id^=k],.druck section[id^=m],.druck section[id^=z],.druck section[id^=t],.druck section[id^=c],.druck section[id^=w],.druck section[id^=sz],.druck section[id^=sa],.druck section[id^=fr],.druck section[id^=mo],.druck section[id^=wz],.druck section[id^=ei],.druck section[id^=dk],.druck section[id^=kt],.druck section[id^=sk],.druck section[id^=ss],.druck section[id^=rp]{display:none!important}</style>"))
        pdf = os.path.join(ZIEL, "Ein-Thema-vier-Gegenueber.pdf")
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                        "--virtual-time-budget=6000", f"--print-to-pdf={pdf}",
                        f"http://127.0.0.1:{port}/_postings_tmp.html"], capture_output=True, timeout=120)
        print("pdf", os.path.getsize(pdf) // 1024, "KB")
    finally:
        srv.shutdown(); os.remove(tmp)

if __name__ == "__main__":
    main()
