# Bygger undersidene (personvern, vilkar, slett-konto, support) fra .md-filene.
# Forsiden (index.html) er håndskrevet og bygges ikke her.
# Kjør: python3 build.py . .   (krever Python-pakken markdown, med utvidelsene tables og toc)
import markdown, pathlib, sys
src = pathlib.Path(sys.argv[1]); out = pathlib.Path(sys.argv[2]); out.mkdir(exist_ok=True)

# Farger fra appens mørke tema (minpt/farger-lys-mork.md)
CSS = """
:root{--bg:#14110F;--kort:#221C17;--kortDempet:#2C241E;--kant:#3A3028;--tekst:#FFF4E6;--dempet:#C2B2A0;--aksent:#FF8A1F;--gull:#FFC83D;--paaAksent:#1A1208}
:root{color-scheme:dark}
@font-face{font-family:"Barlow Condensed";font-weight:600;font-display:swap;src:url(fonts/barlow-condensed-600.woff2) format("woff2")}
@font-face{font-family:"Barlow Condensed";font-weight:700;font-display:swap;src:url(fonts/barlow-condensed-700.woff2) format("woff2")}
@font-face{font-family:Barlow;font-weight:400;font-display:swap;src:url(fonts/barlow-400.woff2) format("woff2")}
@font-face{font-family:Barlow;font-weight:600;font-display:swap;src:url(fonts/barlow-600.woff2) format("woff2")}
@font-face{font-family:Barlow;font-weight:700;font-display:swap;src:url(fonts/barlow-700.woff2) format("woff2")}
:root{--font-heading:"Barlow Condensed",Barlow,system-ui,sans-serif;--font-body:Barlow,system-ui,-apple-system,"Segoe UI",sans-serif}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--tekst);font:17px/1.6 var(--font-body)}
.wrap{max-width:720px;margin:0 auto;padding:20px 20px 48px}
header{display:flex;align-items:center;gap:12px;padding:8px 0 24px}
header a.brand{display:flex;align-items:center;gap:10px;color:var(--tekst);text-decoration:none;font-family:var(--font-heading);font-weight:700;font-size:24px;letter-spacing:.04em;text-transform:uppercase}
header img{width:40px;height:40px;border-radius:10px}
nav{margin-left:auto;display:flex;gap:16px;font-size:15px}
a{color:var(--dempet);text-decoration:underline;text-underline-offset:2px}
a:hover{color:var(--tekst)}
main a{color:var(--aksent)}
h1,h2,h3{font-family:var(--font-heading);font-weight:700;letter-spacing:.01em}
h1{font-size:clamp(30px,9vw,40px);line-height:1.1;overflow-wrap:break-word;margin:8px 0 12px;text-transform:uppercase}
h2{font-size:26px;margin:36px 0 8px}
strong,b{font-weight:700}
.lead{font-size:20px;color:var(--dempet)}
.card{background:var(--kort);border:1px solid var(--kant);border-radius:14px;padding:18px 20px;margin:16px 0}
table{width:100%;border-collapse:collapse;font-size:15px;margin:12px 0;display:block;overflow-x:auto}
th,td{text-align:left;vertical-align:top;padding:8px 10px;border-bottom:1px solid var(--kant)}
th{color:var(--dempet);font-weight:700}
.meta{color:var(--dempet);font-size:15px}
footer{margin-top:48px;padding-top:16px;border-top:1px solid var(--kant);color:var(--dempet);font-size:14px}
"""

def page(title, body, desc):
    return f"""<!doctype html>
<html lang="nb">
<head>
<meta charset="utf-8">
<meta name="color-scheme" content="dark">
<meta name="theme-color" content="#14110F">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:site_name" content="Kjørr">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://kjorr.no/delingsbilde.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preload" href="fonts/barlow-condensed-700.woff2" as="font" type="font/woff2" crossorigin>
<style>{CSS}</style>
</head>
<body>
<div class="wrap">
<header><a class="brand" href="./"><img src="icon.png" alt="">Kjørr</a>
<nav><a href="personvern.html">Personvern</a><a href="support.html">Support</a></nav></header>
<main>
{body}
</main>
<footer>Kjørr er laget av John Martin Næss.<br>
<a href="mailto:hei@kjorr.no">hei@kjorr.no</a> · <a href="personvern.html">Personvern</a> · <a href="vilkar.html">Vilkår</a> · <a href="slett-konto.html">Slett konto</a> · <a href="support.html">Support</a></footer>
</div>
</body>
</html>
"""

for name, title, desc in [
    ("personvern", "Personvern – Kjørr", "Hvordan Kjørr behandler opplysningene dine. Treningen din blir på telefonen."),
    ("vilkar", "Brukervilkår – Kjørr", "Vilkårene for å bruke Kjørr."),
    ("slett-konto", "Slett konto – Kjørr", "Slik sletter du kontoen og opplysningene dine i Kjørr."),
]:
    b = markdown.markdown((src/f"{name}.md").read_text(), extensions=["tables", "toc"])
    b = b.replace("<p>Sist oppdatert:", '<p class="meta">Sist oppdatert:', 1)
    (out/f"{name}.html").write_text(page(title, b, desc))

support = """<h1>Support</h1>
<p class="lead">Trenger du hjelp, har du funnet en feil, eller har du et forslag? Skriv til <a href="mailto:hei@kjorr.no">hei@kjorr.no</a>. Vi svarer så fort vi kan, vanligvis innen et par dager.</p>
<h2>Vanlige spørsmål</h2>
<div class="card"><b>Må jeg ha konto?</b><br>Nei. Kjørr virker fullt ut uten konto. Med konto kan du legge til venner og være med på tavla. Øktene dine blir på telefonen uansett.</div>
<div class="card"><b>Fikk du ikke innloggingskoden?</b><br>Sjekk søppelposten. Koden kommer fra noreply@kjorr.no og gjelder i 15 minutter. Du kan be om en ny kode i appen.</div>
<div class="card"><b>Hvordan flytter jeg treningen til en ny telefon?</b><br>Treningen ligger bare på telefonen, ikke hos oss. Lagre en sikkerhetskopi i appen på den gamle telefonen, og hent den inn i appen på den nye.</div>
<div class="card"><b>Hvordan sletter jeg kontoen min?</b><br>Gå til Profil og velg «Slett kontoen». Du kan også be om sletting uten appen på <a href="slett-konto.html">siden for sletting av konto</a>.</div>
<div class="card"><b>Personvern</b><br>Hva appen lagrer, og hvor, står i <a href="personvern.html">personvernerklæringen</a>.</div>
"""
(out/"support.html").write_text(page("Support – Kjørr", support, "Hjelp og kontakt for Kjørr."))
(out/"CNAME").write_text("kjorr.no\n")
(out/".nojekyll").write_text("")
