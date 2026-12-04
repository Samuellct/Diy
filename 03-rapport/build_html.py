"""Génère 03-rapport/rapport-final.html à partir du rapport Markdown et du CSV du modèle v2.
Usage : python3 03-rapport/build_html.py   (nécessite le paquet « markdown »)"""
import csv, json, re, html
from pathlib import Path
import markdown

ROOT = Path(__file__).resolve().parent.parent
md_text = (ROOT / "03-rapport/rapport-final.md").read_text(encoding="utf-8")
rows = list(csv.DictReader(open(ROOT / "02-synthese/S1v2-modele-couts.csv", encoding="utf-8"), delimiter=";"))

# Données du graphique : base du rapport (bibliothèques, conception propre, niveau salon)
CONFIGS = ["5.1", "7.1", "7.2", "5.1.2", "5.1.4", "7.1.4", "7.2.4"]
data = {}
for r in rows:
    if r["format_frontales"] != "bib" or r["conception"] != "propre" or not r["niveau"].startswith("salon"):
        continue
    if r["variante"] not in ("B_neuf", "B_occ", "A"):
        continue
    kit = float(r["sous_total_kit"]) + float(r["electronique_DIY"])
    avr = float(r["AVR_decodeur"])
    assert abs(kit + avr - float(r["TOTAL"])) < 0.05, r
    data.setdefault(r["gamme"], {}).setdefault(r["variante"], {})[r["config"]] = [round(kit), round(avr), r["AVR_decodeur_modele"]]

# Markdown -> HTML
body = markdown.markdown(md_text, extensions=["tables", "toc", "sane_lists"])
body = re.sub(r"<h1[^>]*>.*?</h1>", "", body, count=1, flags=re.S)  # titre repris dans l'en-tête
body = re.sub(r'(?<!["=>])(https?://[^\s<\]\)]+[^\s<\]\).,;])', r'<a href="\1">\1</a>', body)
body = body.replace("<table>", '<div class="scroll"><table>').replace("</table>", "</table></div>")
nav = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body)
nav_html = "".join(f'<a href="#{i}">{re.sub(r"<.*?>", "", t)}</a>' for i, t in nav)

page = (ROOT / "03-rapport/template.html").read_text(encoding="utf-8")
page = page.replace("/*DATA*/", json.dumps(data, ensure_ascii=False)).replace("<!--NAV-->", nav_html).replace("<!--BODY-->", body)
(ROOT / "03-rapport/rapport-final.html").write_text(page, encoding="utf-8")
print("ok", len(page), "octets,", len(nav), "sections")
