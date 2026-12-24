"""Kit visual do Festr para publicações 1080x1080 (separado da MLDEV e do Restr).
Uso: from kit_festr import *
  C (cores) · logo(tema, altura) · topo(tema) · rodape(tema) · etiqueta(texto, tema) · cta_pill(tema)
  objetos da festa (desde 24/12/2026): papel() · fita() · senha() · cracha() · moedas() · carimbo() · bandeirinhas() · luzes() · recorte_foto()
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


# ───────── objetos da festa (desde 24/12/2026) ─────────
# Ilustram a situação (o papel, a senha, a gaveta). NUNCA imitam um ecrã da aplicação: ecrãs só com ecra().
# Letra manuscrita só dentro de objetos de papel, nunca em títulos nem textos da marca.
FESTA = {"rosa": "#FF5C8A", "amarelo": "#FFC53D", "azul": "#35A7F0", "roxo": "#6C63FF", "papel": "#FFFDF6", "kraft": "#D9B98C"}   # cores do símbolo, só em objetos


def _letra(pacote, familia, peso=400):
    d = FONTS / pacote
    if not (d / "package").exists():
        subprocess.run(["npm", "pack", f"@fontsource/{pacote}@5.3.1"], cwd=FONTS, check=True, capture_output=True)
        d.mkdir(exist_ok=True)
        with tarfile.open(FONTS / f"fontsource-{pacote}-5.3.1.tgz") as t:
            t.extractall(d)
    f = d / f"package/files/{pacote}-latin-{peso}-normal.woff2"
    return f"@font-face{{font-family:'{familia}';src:url(data:font/woff2;base64,{_b64(f)}) format('woff2');}}"


FONT_CSS += _letra("nothing-you-could-do", "Esferografica") + _letra("permanent-marker", "Marcador")


def papel(conteudo, css="", rot=-3, cor=None, linhas=False, margem="34px 38px"):
    """Folha de papel com sombra. Texto manuscrito: font-family Esferografica (caneta) ou Marcador (cartolina)."""
    pauta = ("background-image:repeating-linear-gradient(180deg,rgba(53,120,200,0) 0 50px,rgba(53,120,200,.22) 50px 52px);" if linhas else "")
    return (f'<div style="position:absolute;z-index:4;{css};transform:rotate({rot}deg);background-color:{cor or FESTA["papel"]};{pauta}'
            f'padding:{margem};color:#23233B;box-shadow:0 2px 3px rgba(20,20,45,.18),0 34px 60px rgba(20,20,45,.34)">{conteudo}</div>')


def fita(css="", rot=-4, largura=150):
    return (f'<div style="position:absolute;z-index:6;{css};width:{largura}px;height:42px;transform:rotate({rot}deg);'
            f'background:rgba(255,236,170,.82);box-shadow:0 2px 5px rgba(20,20,45,.16)"></div>')


def senha(letra, texto, cor, tinta="#1A1A2E", css="", rot=0, altura=132, fs=31):
    """Senha de rifa com picotado: canhoto (letra ou número) + texto."""
    m = "radial-gradient(circle 13px at 138px 0,transparent 98%,#000) top/100% 51% no-repeat,radial-gradient(circle 13px at 138px 100%,transparent 98%,#000) bottom/100% 51% no-repeat"
    return (f'<div style="{css};transform:rotate({rot}deg);filter:drop-shadow(0 16px 22px rgba(26,26,46,.20))">'
            f'<div style="height:{altura}px;display:flex;background:{cor};color:{tinta};border-radius:14px;-webkit-mask:{m};mask:{m}">'
            f'<div style="width:138px;flex:none;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:62px;letter-spacing:-2px;'
            f'border-right:4px dotted {"rgba(255,255,255,.6)" if tinta.upper() == "#FFFFFF" else "rgba(26,26,46,.38)"}">{letra}</div>'
            f'<div style="flex:1;display:flex;align-items:center;padding:0 32px;font-weight:700;font-size:{fs}px;line-height:1.2;letter-spacing:-.6px">{texto}</div></div></div>')


def cracha(nome, cor=None, css="", rot=0, w=206, h=220, fita=52):
    """Crachá de voluntário (cartão com furo e fita), com o nome do perfil."""
    cor = cor or C["roxo"]
    return (f'<div style="position:relative;width:{w}px;height:{h}px;{css};transform:rotate({rot}deg);transform-origin:50% -{fita}px">'
            f'<div style="position:absolute;left:50%;top:-{fita}px;width:26px;height:{fita + 22}px;margin-left:-13px;background:{cor}"></div>'
            f'<div style="position:absolute;inset:0;background:#fff;border-radius:20px;box-shadow:0 26px 46px rgba(20,18,70,.34);overflow:hidden">'
            f'<div style="position:absolute;left:50%;top:14px;width:58px;height:14px;margin-left:-29px;border-radius:7px;background:#D8D6EE"></div>'
            f'<div style="position:absolute;left:24px;right:20px;top:58px;font-weight:600;font-size:18px;color:#6B7280">{"Staff" if nome != "Presidente" else "Perfil"}</div>'
            f'<div style="position:absolute;left:24px;right:12px;top:80px;font-weight:800;font-size:{27 if len(nome) > 9 else 31}px;letter-spacing:-1px;color:#1A1A2E">{nome}</div>'
            f'<div style="position:absolute;left:0;right:0;bottom:0;height:74px;background:{cor};display:flex;align-items:center;padding-left:24px;gap:14px">'
            + '<span style="width:15px;height:15px;border-radius:50%;background:#fff"></span>' * 4 + '</div></div></div>')


def moedas(n, css="", w=190, falta=0):
    """Pilha de n moedas; falta>0 desenha por cima, a tracejado, as que faltam."""
    p, h, o = 27, int(w * .34), ""
    tot = n + falta
    for i in range(tot):
        y = (tot - 1 - i) * p
        dx = [0, 5, -4, 3, -2, 6, -5][i % 7]
        if i < n:
            o += (f'<div style="position:absolute;left:{dx}px;top:{y + h // 2}px;width:{w}px;height:{p}px;background:repeating-linear-gradient(90deg,#D99A1E 0 5px,#F2BC45 5px 10px)"></div>'
                  f'<div style="position:absolute;left:{dx}px;top:{y + p}px;width:{w}px;height:{h}px;border-radius:50%;background:repeating-linear-gradient(90deg,#D99A1E 0 5px,#F2BC45 5px 10px)"></div>'
                  f'<div style="position:absolute;left:{dx}px;top:{y}px;width:{w}px;height:{h}px;border-radius:50%;background:#FFD368;box-shadow:inset 0 0 0 8px #F6BE45,inset 0 0 0 10px #E5A62C"></div>')
        else:
            o += f'<div style="position:absolute;left:0;top:{y}px;width:{w}px;height:{h}px;border-radius:50%;border:4px dashed #FF8A8A"></div>'
    return f'<div style="position:relative;width:{w}px;height:{tot * p + h}px;{css}">{o}</div>'


def carimbo(texto, cor, rot=-7, fs=34):
    return (f'<span style="display:inline-block;transform:rotate({rot}deg);border:5px solid {cor};border-radius:12px;color:{cor};font-weight:800;'
            f'font-size:{fs}px;letter-spacing:1px;padding:8px 18px;line-height:1.05;text-align:center;white-space:nowrap">{texto}</span>')


def bandeirinhas(y=0, cores=None, queda=90, n=11, t=74, x0=-30, x1=1110, z=2, fio="#FFFFFF"):
    """Grinalda de bandeirinhas entre dois pontos (assinatura festiva da marca). y = altura das pontas."""
    cores = cores or [FESTA["rosa"], FESTA["amarelo"], "#FFFFFF", FESTA["azul"]]
    f = lambda u: (x0 + (x1 - x0) * u, y + queda * 4 * u * (1 - u))
    pts = [f(i / 60) for i in range(61)]
    o = f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="none" stroke="{fio}" stroke-width="3" opacity=".85"/>'
    for i in range(n):
        a, b = f((i + .5) / n - .5 * t / (x1 - x0)), f((i + .5) / n + .5 * t / (x1 - x0))
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        nx, ny = -(b[1] - a[1]) / t, (b[0] - a[0]) / t
        o += f'<polygon points="{a[0]:.1f},{a[1]:.1f} {b[0]:.1f},{b[1]:.1f} {mx + nx * t * 1.12:.1f},{my + ny * t * 1.12:.1f}" fill="{cores[i % len(cores)]}"/>'
    return f'<svg style="position:absolute;left:0;top:0;z-index:{z};filter:drop-shadow(0 8px 8px rgba(20,18,70,.16))" width="1080" height="1080">{o}</svg>'


def luzes(slide, y=190, queda=70, vao=540, acesas=1.0, z=2):
    """Fio de luzes contínuo de slide para slide (carrosséis): o fio que sai pela direita entra no slide seguinte."""
    X = (slide - 1) * 1080
    fy = lambda x: y + queda * 4 * ((x % vao) / vao) * (1 - (x % vao) / vao)
    pts = " ".join(f"{x - X},{fy(x):.1f}" for x in range(X, X + 1081, 12))
    o = f'<polyline points="{pts}" fill="none" stroke="rgba(255,255,255,.38)" stroke-width="3"/>'
    for x in range(X - X % 90 - 45, X + 1170, 90):
        cx, cy = x - X, fy(x) + 17
        o += (f'<circle cx="{cx}" cy="{cy:.1f}" r="46" fill="url(#gl)" opacity="{acesas}"/><circle cx="{cx}" cy="{cy:.1f}" r="11" '
              f'fill="{"#FFE7A6" if acesas > .15 else "#C9C6EA"}"/>')
    return (f'<svg style="position:absolute;left:0;top:0;z-index:{z}" width="1080" height="1080"><defs><radialGradient id="gl">'
            f'<stop offset="0" stop-color="#FFC861" stop-opacity=".75"/><stop offset="1" stop-color="#FFC861" stop-opacity="0"/></radialGradient></defs>{o}</svg>')


def recorte_foto(nome, largura, css="", rot=0, sombra="0 40px 40px rgba(15,12,60,.40)"):
    """Fotografia recortada (festr/fotos/recortes/<nome>.webp), sem fundo. Criar recortes: festr/scripts/recortar.mjs."""
    uri = "data:image/webp;base64," + _b64(FESTR / "fotos" / "recortes" / f"{nome}.webp")
    return (f'<img src="{uri}" style="position:absolute;z-index:2;width:{largura}px;{css};transform:rotate({rot}deg);filter:drop-shadow({sombra})">')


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
