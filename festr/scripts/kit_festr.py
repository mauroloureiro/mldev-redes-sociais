"""Kit visual do Festr para publicações 1080x1080 (separado da MLDEV e do Restr).
Uso: from kit_festr import *
  C (cores) · logo(tema, altura) · topo(tema) · rodape(tema) · etiqueta(texto, tema) · cta_pill(tema)
  ecra(captura, largura, rot, recorte) · icone(nome) · foto_bg(path, estilo) · render(dict, pasta_saida)
Do kit.py da MLDEV só se importa o que é técnico (foto_uri, GRAIN). Letra, cores e logótipo são do Festr.
Letra: Plus Jakarta Sans (via `npm pack` para ~/.cache/festr-fonts).
Capturas reais da app (já sem as barras do Android) em festr/marca/app/*.png. Mostram-se como ecrã limpo
(cantos arredondados e sombra), sem moldura de tablet.
"""
import base64, io, pathlib, subprocess, sys, tarfile
from playwright.sync_api import sync_playwright

FESTR = pathlib.Path(__file__).resolve().parent.parent          # festr/
REPO = FESTR.parent
sys.path.insert(0, str(REPO / "scripts"))
from kit import foto_uri, GRAIN, GRAIN_DARK                      # só técnico

LOGOS = FESTR / "marca" / "logos"
APP = FESTR / "marca" / "app"
FONTS = pathlib.Path.home() / ".cache" / "festr-fonts"

C = {
    "roxo": "#6C63FF", "roxo_escuro": "#4B43D9", "lilas": "#ECEBFF", "lilas2": "#DCD9FF",
    "tinta": "#1A1A2E", "claro": "#F5F5FA", "escuro": "#15152A", "superficie": "#22223D",
    "cinza": "#6B7280", "linha": "#E4E4EE", "branco": "#FFFFFF",
    # estados da app: só com este significado
    "verde": "#10B981", "ambar": "#F59E0B", "vermelho": "#EF4444",
}


def _ensure_fonts():
    FONTS.mkdir(parents=True, exist_ok=True)
    d = FONTS / "pjs"
    if not (d / "package").exists():
        subprocess.run(["npm", "pack", "@fontsource/plus-jakarta-sans@5.3.1"], cwd=FONTS, check=True, capture_output=True)
        d.mkdir(exist_ok=True)
        with tarfile.open(FONTS / "fontsource-plus-jakarta-sans-5.3.1.tgz") as t:
            t.extractall(d)
_ensure_fonts()


def _b64(p):
    return base64.b64encode(pathlib.Path(p).read_bytes()).decode()

P = FONTS / "pjs/package/files/plus-jakarta-sans-latin-{}-normal.woff2"
FONT_CSS = "".join(f"@font-face{{font-family:'Jakarta';font-weight:{w};src:url(data:font/woff2;base64,{_b64(str(P).format(w))}) format('woff2');}}"
                   for w in (400, 500, 600, 700, 800))

BASE_CSS = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1080px}
.post{position:relative;width:1080px;height:1080px;overflow:hidden;font-family:'Jakarta';padding:60px 72px;color:#1A1A2E}
h1{position:relative;z-index:3;font-weight:800;line-height:1.04;letter-spacing:-2.6px}
h1 b{color:#6C63FF;font-weight:800}
.z{position:relative;z-index:3}
.sub{font-weight:500;font-size:30px;line-height:1.38;letter-spacing:-.3px}
.grain{position:absolute;inset:0;z-index:1;pointer-events:none}
"""

# Temas de fundo: claro (padrão), escuro e roxo. Alternar de uma publicação para a outra.
TEMAS = {
    "claro":  {"bg": C["claro"], "txt": C["tinta"], "sec": C["cinza"], "destaque": C["roxo"]},
    "escuro": {"bg": C["escuro"], "txt": "#FFFFFF", "sec": "#A9A9C8", "destaque": "#9C96FF"},
    "roxo":   {"bg": C["roxo"], "txt": "#FFFFFF", "sec": "#E4E2FF", "destaque": C["tinta"]},
}


def fundo(tema="claro"):
    """Fundo liso com uma mancha suave (sem grelha nem linhas decorativas)."""
    t = TEMAS[tema]
    mancha = {"claro": "rgba(108,99,255,.16)", "escuro": "rgba(108,99,255,.32)", "roxo": "rgba(255,255,255,.14)"}[tema]
    return (f'<div style="position:absolute;inset:0;z-index:0;background:{t["bg"]}"></div>'
            f'<div style="position:absolute;z-index:0;width:900px;height:900px;right:-300px;top:-260px;border-radius:50%;'
            f'background:radial-gradient(circle,{mancha} 0%,rgba(0,0,0,0) 68%)"></div>')


def logo(tema="claro", altura=56):
    """Logótipo: símbolo (festr/marca/logos/simbolo.png ou simbolo_branco.png em fundos escuros/roxo) + "Festr".
    O símbolo sai 1,22 vezes mais alto do que `altura` (tem confettis à volta) sem empurrar o resto da linha.
    Enquanto o símbolo não estiver na pasta, aparece só a palavra "Festr"."""
    t = TEMAS[tema]
    nome = "simbolo.png" if tema == "claro" else "simbolo_branco.png"
    f = LOGOS / nome
    if not f.exists():
        f = LOGOS / "simbolo.png"
    sim = (f'<img src="data:image/png;base64,{_b64(f)}" style="height:{int(altura*1.22)}px;display:block;margin:-{int(altura*.11)}px 0">' if f.exists() else "")
    return (f'<div style="display:flex;align-items:center;gap:{int(altura*.24)}px">{sim}'
            f'<span style="font-weight:800;font-size:{int(altura*.78)}px;letter-spacing:-1.2px;color:{t["txt"]}">Festr</span></div>')


def seta(cor, t=26):
    return (f'<svg width="{t}" height="{t}" viewBox="0 0 24 24" fill="none" stroke="{cor}" stroke-width="2.4" '
            f'stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>')


def cta_pill(tema="claro", rotulo="Demonstração gratuita", grande=False):
    if tema == "roxo":
        bg, fg = "#FFFFFF", C["roxo"]
    else:
        bg, fg = C["roxo"], "#FFFFFF"
    fs, pad = (28, "20px 34px") if grande else (21, "13px 22px")
    return (f'<div style="display:inline-flex;align-items:center;gap:12px;border-radius:999px;padding:{pad};background:{bg};'
            f'color:{fg};font-weight:700;font-size:{fs}px;white-space:nowrap">{rotulo}{seta(fg, fs+4)}</div>')


def topo(tema="claro", botao=True):
    """Logótipo à esquerda e, opcionalmente, o botão "Demonstração gratuita" à direita."""
    return (f'<div class="z" style="display:flex;justify-content:space-between;align-items:center">{logo(tema)}'
            f'{cta_pill(tema) if botao else ""}</div>')


def rodape(tema="claro", completo=False):
    """completo=True: "Peça a sua demonstração gratuita em festr.mldev.pt" (no máximo 1 publicação por semana).
    completo=False: só o site e "Feito em Portugal"."""
    t = TEMAS[tema]
    esq = (f'Peça a sua demonstração gratuita em <span style="color:{t["destaque"]};font-weight:800">festr.mldev.pt</span>'
           if completo else f'<span style="font-weight:800">festr.mldev.pt</span>')
    return (f'<div class="z" style="position:absolute;left:72px;right:72px;bottom:52px;display:flex;justify-content:space-between;'
            f'align-items:center;font-size:22px;font-weight:600;color:{t["txt"]}"><div>{esq}</div>'
            f'<div style="color:{t["sec"]};font-weight:600">Feito em Portugal</div></div>')


def etiqueta(texto, tema="claro"):
    """Pequena etiqueta em maiúsculas por cima do título (sem travessão: um quadrado roxo antes do texto)."""
    t = TEMAS[tema]
    q = t["destaque"] if tema != "roxo" else "#FFFFFF"
    return (f'<div class="z" style="display:flex;align-items:center;gap:14px;font-weight:700;font-size:20px;letter-spacing:3.5px;'
            f'text-transform:uppercase;color:{t["sec"] if tema != "claro" else C["roxo"]}">'
            f'<span style="width:12px;height:12px;border-radius:3px;background:{q};display:inline-block"></span>{texto}</div>')


def captura(nome, largura=1000, recorte=None):
    """Recorte de uma captura real (festr/marca/app/<nome>.png). recorte=(x,y,w,h). Devolve (data URI, altura)."""
    from PIL import Image
    im = Image.open(APP / f"{nome}.png").convert("RGB")
    if recorte:
        x, y, w, h = recorte
        im = im.crop((x, y, x + w, y + h))
    w, h = im.size
    alt = round(h * largura / w)
    im = im.resize((largura, alt), Image.LANCZOS)
    buf = io.BytesIO(); im.save(buf, "PNG")
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode(), alt


def ecra(nome, largura=900, rot=0, recorte=None, css="", raio=26):
    """Ecrã real da app, limpo: cantos arredondados, contorno fino e sombra. Sem moldura de tablet nem barras do Android.
    Nunca inventar ecrãs: só capturas de festr/marca/app/."""
    uri, alt = captura(nome, largura, recorte)
    return (f'<div style="position:absolute;z-index:2;{css};transform:rotate({rot}deg);border-radius:{raio}px;overflow:hidden;'
            f'border:1px solid rgba(26,26,46,.10);box-shadow:0 50px 100px rgba(26,26,46,.28),0 10px 24px rgba(26,26,46,.14)">'
            f'<img src="{uri}" style="display:block;width:{largura}px;height:{alt}px"></div>')


ICONES = {   # ícones de linha (24x24), desenhados para o Festr
    "ficheiro": '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5"/><path d="M9 13h6M9 17h6"/>',
    "caderno": '<path d="M5 4h11a3 3 0 0 1 3 3v13H8a3 3 0 0 1-3-3z"/><path d="M5 17a3 3 0 0 1 3-3h11"/>',
    "folha": '<rect x="4" y="4" width="16" height="16" rx="2"/><path d="M4 10h16M4 15h16M10 4v16"/>',
    "pessoa": '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
    "pin": '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
}

def icone(nome, tema="claro", t=64):
    cor = C["roxo"] if tema == "claro" else "#FFFFFF"
    bg = C["lilas"] if tema == "claro" else "rgba(255,255,255,.12)"
    return (f'<div style="width:{t}px;height:{t}px;border-radius:{int(t*.28)}px;background:{bg};display:flex;align-items:center;'
            f'justify-content:center;flex:none"><svg width="{int(t*.52)}" height="{int(t*.52)}" viewBox="0 0 24 24" fill="none" '
            f'stroke="{cor}" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">{ICONES[nome]}</svg></div>')


# Fotografia de fundo: o texto manda; a foto fica escurecida e serve de contexto.
OVERLAYS = {
    "escuro":  ("saturate(.85) brightness(.6)", "linear-gradient(180deg,rgba(21,21,42,.72) 0%,rgba(21,21,42,.38) 42%,rgba(21,21,42,.94) 100%)"),
    "base":    ("saturate(.9) brightness(.72)", "linear-gradient(180deg,rgba(21,21,42,.15) 0%,rgba(21,21,42,.6) 45%,rgba(21,21,42,.97) 100%)"),
    "noite":   ("saturate(1.05) brightness(1)", "linear-gradient(180deg,rgba(21,21,42,.30) 0%,rgba(21,21,42,.40) 40%,rgba(21,21,42,.88) 62%,rgba(21,21,42,.97) 100%)"),
    "lateral": ("saturate(.9) brightness(.8)", "linear-gradient(90deg,rgba(21,21,42,.96) 0%,rgba(21,21,42,.84) 44%,rgba(21,21,42,.25) 78%,rgba(21,21,42,.05) 100%)"),
    "roxo":    ("grayscale(1) brightness(.85) contrast(1.1)", "linear-gradient(200deg,rgba(108,99,255,.80) 0%,rgba(108,99,255,.74) 55%,rgba(75,67,217,.94) 100%)"),
}

def foto_bg(path, estilo="escuro", pos="center", blur=0):
    """Camadas de fundo (pôr logo a seguir a <div class='post'>). O conteúdo por cima precisa de z-index:3 (classe .z)."""
    filtro, camada = OVERLAYS[estilo]
    if blur:
        filtro += f" blur({blur}px)"
    return (f'<div style="position:absolute;inset:-{blur*2}px;z-index:0;background:url({foto_uri(path)}) {pos}/cover;filter:{filtro}"></div>'
            f'<div style="position:absolute;inset:0;z-index:1;background:{camada}"></div>'
            f'<div class="grain" style="background-image:url(&quot;{GRAIN}&quot;);opacity:.4;z-index:1"></div>')


def render(posts, out_dir):
    """posts: {"nome-ficheiro": "<div class='post'>...</div>"}; grava PNG 1080x1080 em out_dir."""
    out = pathlib.Path(out_dir); out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1080})
        for name, body in posts.items():
            pg.set_content(f"<html><head><style>{FONT_CSS}{BASE_CSS}</style></head><body>{body}</body></html>")
            pg.wait_for_timeout(400)
            pg.screenshot(path=str(out / f"{name}.png"), clip={"x": 0, "y": 0, "width": 1080, "height": 1080})
            print("ok", name)
        b.close()
