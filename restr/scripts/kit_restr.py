"""Kit visual do Restr para publicações 1080x1080 (separado da MLDEV).
Uso: from kit_restr import *
  C (cores) · logo(cor, altura) · simbolo(cor, altura) · cta_pill(fundo, texto) · site(cor)
  tablet(captura, largura, rot) · foto_bg(path, estilo) · render(dict, pasta_saida)
Do kit.py da MLDEV só se importa o que é técnico (foto_uri, GRAIN). Fontes, cores e logótipo são do Restr.
Fontes: Poppins (títulos e texto) e Fraunces itálico (palavra-chave), via `npm pack` para ~/.cache/restr-fonts.
Capturas reais da app (limpas: sem barras do Android, sem o "470h", QR desfocados) em restr/marca/app/*.png.
"""
import base64, pathlib, subprocess, sys, tarfile
from playwright.sync_api import sync_playwright

RESTR = pathlib.Path(__file__).resolve().parent.parent          # restr/
REPO = RESTR.parent
sys.path.insert(0, str(REPO / "scripts"))
from kit import foto_uri, GRAIN, GRAIN_DARK                      # só técnico

LOGOS = RESTR / "marca" / "logos"
APP = RESTR / "marca" / "app"
FONTS = pathlib.Path.home() / ".cache" / "restr-fonts"

C = {
    "escuro": "#0D0F14", "superficie": "#1D232F", "nav": "#161A23",
    "laranja": "#FF6B35", "laranja2": "#FF8C42", "laranja_escuro": "#B5400F",
    "bordo": "#550000", "creme": "#FFF4EC", "texto": "#F0F0F0", "cinza": "#8A8FA3", "tinta": "#1A0B03",
    "livre": "#10B981", "ocupada": "#3B82F6", "pagar": "#EAB308", "alerta": "#F43F5E",
}


def _ensure_fonts():
    FONTS.mkdir(parents=True, exist_ok=True)
    for pkg, ver in (("poppins", "5.3.0"), ("fraunces", "5.3.0")):
        d = FONTS / f"fontsource-{pkg}-{ver}"
        if not d.exists():
            subprocess.run(["npm", "pack", f"@fontsource/{pkg}@{ver}"], cwd=FONTS, check=True, capture_output=True)
            d.mkdir()
            with tarfile.open(FONTS / f"fontsource-{pkg}-{ver}.tgz") as t:
                t.extractall(d)
_ensure_fonts()


def _b64(p):
    return base64.b64encode(pathlib.Path(p).read_bytes()).decode()

P = FONTS / "fontsource-poppins-5.3.0/package/files/poppins-latin-{}-normal.woff2"
F = FONTS / "fontsource-fraunces-5.3.0/package/files/fraunces-latin-{}-italic.woff2"
FONT_CSS = "".join(f"@font-face{{font-family:'Poppins';font-weight:{w};src:url(data:font/woff2;base64,{_b64(str(P).format(w))}) format('woff2');}}"
                   for w in (400, 500, 600, 700, 800, 900)) + \
           "".join(f"@font-face{{font-family:'Fraunces';font-style:italic;font-weight:{w};src:url(data:font/woff2;base64,{_b64(str(F).format(w))}) format('woff2');}}"
                   for w in (600, 700))

BASE_CSS = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1080px}
.post{position:relative;width:1080px;height:1080px;overflow:hidden;font-family:'Poppins';padding:64px 72px}
h1{position:relative;z-index:3;font-weight:800;line-height:1.0;letter-spacing:-2.5px}
em,.it{font-family:'Fraunces';font-style:italic;font-weight:600;letter-spacing:-1px}
.z{position:relative;z-index:3}
.eyebrow{font-weight:600;font-size:20px;letter-spacing:3px;text-transform:uppercase}
.pill{display:inline-flex;align-items:center;gap:16px;border-radius:999px;padding:16px 30px;font-weight:600;font-size:26px}
.grain{position:absolute;inset:0;z-index:1;pointer-events:none}
"""


def _svg_img(nome, altura):
    return f'<img src="data:image/svg+xml;base64,{_b64(LOGOS / (nome + ".svg"))}" style="height:{altura}px;display:block">'

def simbolo(cor="creme", altura=60):
    """cor: bordo, creme, branco, preto, laranja"""
    return _svg_img(f"simbolo_{cor}", altura)

def logo(cor="creme", altura=60):
    """Lockup: símbolo + wordmark "Restr". Fundo escuro: creme/branco · creme: bordo · bordô: creme · laranja: preto."""
    return (f'<div style="display:flex;align-items:center;gap:{int(altura*.22)}px">{_svg_img(f"simbolo_{cor}", altura)}'
            f'{_svg_img(f"wordmark_{cor}", int(altura*.82))}</div>')

def seta(cor):
    return f'<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="{cor}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'

def cta_pill(fundo="transparent", texto=C["escuro"], borda=None, rotulo="Agendar reunião gratuita"):
    """Botão em pílula como nas referências (contorno ou cheio). No máximo 1 publicação por semana com CTA completo."""
    b = borda or texto
    return f'<div class="pill" style="background:{fundo};color:{texto};border:3px solid {b}">{rotulo}{seta(texto)}</div>'

def site(cor):
    return f'<div style="font-weight:600;font-size:24px;color:{cor}">restr.mldev.pt</div>'

def contactos(cor, cor2=None):
    cor2 = cor2 or cor
    return (f'<div style="font-weight:600;font-size:22px;color:{cor};line-height:1.35">restr.mldev.pt · geral@mldev.pt<br>'
            f'+351 231 109 068 <span style="font-weight:400;font-size:16px;color:{cor2}">chamada para a rede fixa nacional</span></div>')

def captura(nome, largura=1340, x=0, y=0, w=1340, h=705):
    """Recorte de uma captura real (restr/marca/app/<nome>.png). Devolve data URI PNG do recorte, à largura pedida."""
    import io
    from PIL import Image
    im = Image.open(APP / f"{nome}.png").convert("RGB").crop((x, y, x + w, y + h))
    im = im.resize((largura, round(h * largura / w)), Image.LANCZOS)
    buf = io.BytesIO(); im.save(buf, "PNG")
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()

def tablet(nome, largura=760, rot=0, sombra=True, recorte=None):
    """Moldura de tablet (horizontal, como a app real) com uma captura. recorte=(x,y,w,h) na captura 1340x705.
    Nunca inventar ecrãs: só capturas de restr/marca/app/."""
    x, y, w, h = recorte or (0, 0, 1340, 705)
    alt = round(largura * h / w)
    sh = "box-shadow:0 40px 80px rgba(0,0,0,.45),0 8px 20px rgba(0,0,0,.25);" if sombra else ""
    return (f'<div style="display:inline-block;padding:18px;border-radius:38px;background:#0b0c10;border:2px solid #2a2f3b;{sh}transform:rotate({rot}deg)">'
            f'<img src="{captura(nome, largura, x, y, w, h)}" style="display:block;width:{largura}px;height:{alt}px;border-radius:20px"></div>')

# Fotografia de fundo: o texto manda; a foto fica escurecida e serve de contexto.
OVERLAYS = {
    "escuro":  ("saturate(.8) brightness(.55)", "linear-gradient(180deg,rgba(13,15,20,.55) 0%,rgba(13,15,20,.35) 40%,rgba(13,15,20,.9) 100%)"),
    "base":    ("saturate(.85) brightness(.7)", "linear-gradient(180deg,rgba(13,15,20,.1) 0%,rgba(13,15,20,.55) 45%,rgba(13,15,20,.97) 100%)"),
    "lateral": ("saturate(.85) brightness(.85)", "linear-gradient(90deg,rgba(13,15,20,.95) 0%,rgba(13,15,20,.82) 42%,rgba(13,15,20,.25) 75%,rgba(13,15,20,.05) 100%)"),
    "laranja": ("grayscale(1) brightness(.9) contrast(1.15)", "linear-gradient(200deg,rgba(255,107,53,.78) 0%,rgba(255,107,53,.72) 55%,rgba(181,64,15,.92) 100%)"),
    "bordo":   ("grayscale(1) brightness(.7) contrast(1.1)", "linear-gradient(160deg,rgba(85,0,0,.82) 0%,rgba(85,0,0,.66) 55%,rgba(40,0,0,.94) 100%)"),
}

def foto_bg(path, estilo="escuro", pos="center", blur=0):
    """Camadas de fundo (pôr logo a seguir a <div class='post'>). O conteúdo por cima precisa de z-index:3 (classe .z)."""
    filtro, camada = OVERLAYS[estilo]
    if blur:
        filtro += f" blur({blur}px)"
    return (f'<div style="position:absolute;inset:-{blur*2}px;z-index:0;background:url({foto_uri(path)}) {pos}/cover;filter:{filtro}"></div>'
            f'<div style="position:absolute;inset:0;z-index:1;background:{camada}"></div>'
            f'<div class="grain" style="background-image:url(&quot;{GRAIN}&quot;);opacity:.45;z-index:2"></div>')

def foto_recorte(path, css):
    """Fotografia sem filtro, recortada pela borda (como o prato nas referências). css: posição/tamanho/raio."""
    return f'<div style="position:absolute;{css};background:url({foto_uri(path, 900)}) center/cover"></div>'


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
