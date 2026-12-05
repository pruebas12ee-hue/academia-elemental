"""Convierte src_exams/*.py -> data/examenes/<id>.json, recorta figuras y genera data/index.json.
Uso: python3 build.py            (todos)
     python3 build.py e1         (solo archivos que empiezan con e1)
"""
import sys, json, glob, os, importlib.util
from PIL import Image

ROOT = os.path.dirname(os.path.abspath(__file__))
HI = "/home/claude/hi"  # páginas renderizadas a 150 dpi (solo se usan al recortar)


def load(path):
    spec = importlib.util.spec_from_file_location(os.path.basename(path)[:-3], path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


def build(path):
    m = load(path); ex = dict(m.EXAM); eid = ex["id"]
    for name, (page, side, (x0, y0, x1, y1)) in getattr(m, "CROPS", {}).items():
        src = f"{HI}/p-{page:02d}.png"
        if os.path.exists(src):
            off = 0 if side == "L" else 583
            Image.open(src).crop((x0 + off, y0, x1 + off, y1)).convert("L").save(f"{ROOT}/img/{eid}_{name}.jpg", quality=80, optimize=True)
    for p in ex["preguntas"]:
        if p.get("imagen"):
            p["imagen"] = f"img/{eid}_{p['imagen']}.jpg"
            assert os.path.exists(f"{ROOT}/{p['imagen']}"), p["imagen"]
        assert p["clave"] in (None, *p["opciones"].keys()), (eid, p["n"])
        p["id"] = f"{eid}#{p['n']}"
        if "por verificar" in p["solucion"].lower():
            p["verificar"] = True
    ns = [p["n"] for p in ex["preguntas"]]
    assert ns == list(range(1, len(ns) + 1)), (eid, ns)
    ex["total"] = len(ns); ex["puntuables"] = sum(p["puntua"] for p in ex["preguntas"])
    json.dump(ex, open(f"{ROOT}/data/examenes/{eid}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{eid}: {ex['total']} preguntas ({ex['puntuables']} con puntaje)")


pref = sys.argv[1] if len(sys.argv) > 1 else ""
for f in sorted(glob.glob(f"{ROOT}/src_exams/{pref}*.py")):
    if os.path.basename(f) != "common.py":
        build(f)

# índice de exámenes
idx = []
for f in sorted(glob.glob(f"{ROOT}/data/examenes/*.json")):
    e = json.load(open(f, encoding="utf-8"))
    idx.append({k: e[k] for k in ("id", "titulo", "tipo", "fecha", "canal", "total", "puntuables")} | {"archivo": f"data/examenes/{os.path.basename(f)}", "orden": e.get("orden", 99)})
idx.sort(key=lambda x: x["orden"])
json.dump({"examenes": idx}, open(f"{ROOT}/data/index.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ---------------- Flashcards ----------------
import unicodedata, re
def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")

def primera_linea(sol):
    # resolución rápida: primera oración / línea significativa
    t = sol.strip().split("\n")[0]
    return t if len(t) < 260 else t[:257] + "…"

conc = load(f"{ROOT}/src_flashcards/conceptos.py").CONCEPTOS
decks = {}
for c, cards in conc.items():
    for i, (f, r) in enumerate(cards, 1):
        decks.setdefault(c, []).append({"id": f"{slug(c)}-c{i}", "tipo": "concepto", "frente": f, "reverso": r})
exams = [json.load(open(f"{ROOT}/{e['archivo']}", encoding="utf-8")) for e in idx]
for e in exams:
    for p in e["preguntas"]:
        if not p["puntua"]:
            continue
        resp = f"**{p['clave']})** {p['opciones'][p['clave']]}"
        card = {"id": f"{p['id']}", "tipo": "pregunta", "frente": p["enunciado"], "reverso": resp,
                "rapida": primera_linea(p["solucion"]), "fuente": e["titulo"] + f" · P{p['n']}"}
        if p.get("imagen"):
            card["imagen"] = p["imagen"]
        decks.setdefault(p["curso"], []).append(card)
os.makedirs(f"{ROOT}/data/flashcards", exist_ok=True)
for f in glob.glob(f"{ROOT}/data/flashcards/*.json"):
    os.remove(f)
fidx = []
for c in sorted(decks):
    s = slug(c)
    json.dump({"curso": c, "tarjetas": decks[c]}, open(f"{ROOT}/data/flashcards/{s}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    fidx.append({"curso": c, "slug": s, "total": len(decks[c]), "archivo": f"data/flashcards/{s}.json"})
json.dump({"mazos": fidx}, open(f"{ROOT}/data/flashcards/index.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# bundle para abrir index.html sin servidor (file://)
bundle = {"examenes": exams, "mazos": [{"curso": c, "slug": slug(c), "tarjetas": decks[c]} for c in sorted(decks)]}
with open(f"{ROOT}/data/bundle.js", "w", encoding="utf-8") as fh:
    fh.write("// Generado por build.py — no editar a mano\nwindow.BANCO = ")
    json.dump(bundle, fh, ensure_ascii=False)
    fh.write(";\n")
print(f"flashcards: {sum(len(v) for v in decks.values())} tarjetas en {len(decks)} cursos")
