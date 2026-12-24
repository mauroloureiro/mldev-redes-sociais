"""Restr, lote de janeiro de 2027: semanas 04 a 08 (29/12/2026 a 28/01/2027), post-07 a post-16.
post-07 R1 Montra (creme): o menu muda e os papéis ficam velhos; Produtos.
post-08 R6 Sondagem (escuro, fogo de artifício): o que fica em 2026, opções A/B/C.
post-09 R3 Antes/Depois (laranja, sem foto): planta em papel contra o Modo Edição.
post-10 R10 Foto de ambiente (foto a cores e bordô): esplanada cheia; Zonas.
post-11 R4 Carrossel "um turno" (creme, 5 slides, relógio): almoço com uma hora contada.
post-12 R5 Conversa sala/cozinha (escuro, hambúrguer): nota do pedido.
post-13 R2 Faixa dividida (laranja, faixa de foto à direita): mesas livres à vista.
post-14 R8 Mito vs realidade (creme, foto, bordô): o cliente não instala nada.
post-15 R9 Tipografia pura (escuro, sem foto): MBWay.
post-16 R11 Pormenor do ecrã (laranja): perfis da equipa.
Fotos: candidatas restr-post-*, apagadas do repo depois de usadas (ver fotos_usadas.json). Caminho: RESTR_FOTOS.
Uso: python3 lote_2027_01.py [filtro no nome do ficheiro]
"""
import math, os, pathlib, sys, subprocess, tarfile, tempfile
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import kit_restr
from kit_restr import *
from kit_restr import _b64
from PIL import Image

F = pathlib.Path(os.environ.get("RESTR_FOTOS", REPO / "fotos" / "candidatas"))
TMP = pathlib.Path(tempfile.mkdtemp())
L, L2, LE, B, CR, K, E, T = (C[k] for k in ("laranja", "laranja2", "laranja_escuro", "bordo", "creme", "tinta", "escuro", "texto"))

# Letra manuscrita só para o papel "antes"
cav = FONTS / "fontsource-caveat-5.3.1"
if not cav.exists():
    subprocess.run(["npm", "pack", "@fontsource/caveat@5.3.1"], cwd=FONTS, check=True, capture_output=True)
    cav.mkdir()
    with tarfile.open(FONTS / "fontsource-caveat-5.3.1.tgz") as t:
        t.extractall(cav)
kit_restr.FONT_CSS += f"@font-face{{font-family:'Caveat';font-weight:700;src:url(data:font/woff2;base64,{_b64(cav / 'package/files/caveat-latin-700-normal.woff2')}) format('woff2');}}"


def foto(slug, n):
    return F / slug / f"{n:02d}.jpg"

def corta(path, nome, caixa):
    out = TMP / f"{nome}.jpg"
    im = Image.open(path).convert("RGB"); w, h = im.size
    im.crop(tuple(int(v * d) for v, d in zip(caixa, (w, h, w, h)))).save(out, quality=93)
    return out

def abs_(css, html, z=3):
    return f'<div style="position:absolute;{css};z-index:{z}">{html}</div>'

def circulo(path, css, lado, sombra="rgba(60,20,0,.35)", pos="center/cover"):
    return (f'<div style="position:absolute;{css};width:{lado}px;height:{lado}px;border-radius:50%;z-index:2;'
            f'box-shadow:0 34px 70px {sombra};background:url({foto_uri(path, 1200)}) {pos}"></div>')

def tel(cor, al="left"):
    return (f'<div style="text-align:{al};color:{cor};line-height:1.3"><div style="font-weight:700;font-size:26px">restr.mldev.pt</div>'
            f'<div style="font-weight:600;font-size:22px">+351 231 109 068</div>'
            f'<div style="font-weight:500;font-size:16px">chamada para a rede fixa nacional</div></div>')


# post-07
prato = corta(foto("restr-post-07-b", 2), "prato", (.062, .07, .932, .94))
p07 = f"""<div class="post" style="background:{CR}">
  {circulo(prato, "right:-220px;top:384px", 760)}
  <div class="z">{logo("bordo", 58)}</div>
  <h1 style="margin-top:44px;font-size:112px;letter-spacing:-4px;color:{B}">O menu mudou.<br>O papel, <em style="color:{LE}">não.</em></h1>
  <div class="z" style="margin-top:26px;font-size:32px;font-weight:500;line-height:1.35;color:{K};width:520px">Muda pratos, preços e fotografias na aplicação.</div>
  {abs_("left:80px;top:532px", tablet("produtos", 280, -4, recorte=(1062, 86, 272, 330)))}
  {abs_("left:72px;right:72px;bottom:60px", f'<div style="display:flex;justify-content:space-between;align-items:center">{cta_pill(B, CR, B)}<div></div></div>', 4)}
</div>"""

# post-08
fogo = foto("restr-post-08", 2)
def opcao(l, t):
    return (f'<div style="display:flex;align-items:center;gap:28px;background:{CR};border-radius:26px;padding:15px 24px 15px 16px;color:{K}">'
            f'<div style="flex:none;width:68px;height:68px;border-radius:18px;background:{L};display:flex;align-items:center;justify-content:center;font-weight:800;font-size:40px">{l}</div>'
            f'<div style="font-weight:600;font-size:36px">{t}</div></div>')
p08 = f"""<div class="post" style="background:#120603">
  <div style="position:absolute;left:150px;top:-330px;width:1240px;height:1240px;background:url({foto_uri(fogo, 1240)}) center/cover"></div>
  <div style="position:absolute;inset:0;z-index:1;background:linear-gradient(90deg,#120603 13.9%,rgba(18,6,3,0) 45%),linear-gradient(180deg,rgba(18,6,3,0) 26%,rgba(18,6,3,.8) 46%,#120603 64%)"></div>
  <div class="z">{logo("creme", 58)}</div>
  {abs_("left:72px;right:72px;top:348px", f'<h1 style="font-size:128px;letter-spacing:-5px;color:{T}">O que deixas<br>em <em style="color:{L2}">2026?</em></h1>')}
  {abs_("left:72px;right:72px;bottom:128px", '<div style="display:grid;gap:14px">' + opcao("A", "Letra que ninguém lê") + opcao("B", "Voltas e mais voltas à cozinha") + opcao("C", "Contas feitas à mão") + '</div>')}
  {abs_("left:72px;right:72px;bottom:56px", f'<div style="display:flex;justify-content:space-between;align-items:center;color:{CR}"><div style="font-weight:500;font-size:28px">Responde nos comentários.</div>{site(CR)}</div>')}
</div>"""

# post-09
def rab(x, y, w, h, t, r=0, fs=44):
    return (f'<g transform="rotate({r} {x+w/2} {y+h/2})"><path d="M{x+3} {y+2} L{x+w-4} {y-3} L{x+w+2} {y+h-2} L{x-2} {y+h+3} L{x+1} {y-5}" fill="none" stroke="#2b3a67" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<text x="{x+w/2}" y="{y+h/2+fs*.32}" text-anchor="middle" font-family="Caveat" font-weight="700" font-size="{fs}" fill="#2b3a67">{t}</text></g>')
planta = f"""<svg width="560" height="400" viewBox="0 0 560 400" style="display:block">
  {rab(40, 40, 110, 86, "1", -3)}{rab(200, 34, 110, 86, "5?", 4)}{rab(44, 180, 112, 86, "4", 3)}
  {rab(372, 40, 150, 70, "balcão", 2, 40)}
  {rab(204, 184, 118, 86, "5?", -5)}
  <path d="M196 176 L332 282 M326 172 L200 284" stroke="#B5400F" stroke-width="5" stroke-linecap="round"/>
  <text x="352" y="222" font-family="Caveat" font-weight="700" font-size="42" fill="#B5400F" transform="rotate(-4 352 222)">mudou para</text>
  <text x="352" y="262" font-family="Caveat" font-weight="700" font-size="42" fill="#B5400F" transform="rotate(-4 352 262)">a janela!</text>
</svg>"""
def etiqueta(t, f, c):
    return f'<div style="display:inline-block;background:{f};color:{c};border-radius:999px;padding:8px 24px;font-weight:700;font-size:26px">{t}</div>'
p09 = f"""<div class="post" style="background:{L}">
  <div class="z" style="display:flex;justify-content:space-between;align-items:center">{logo("preto", 54)}{site(K)}</div>
  <h1 style="margin-top:38px;font-size:94px;letter-spacing:-3.5px;color:{K}">Primeiro dia.<br>Onde é a <em style="color:{CR}">Mesa 5?</em></h1>
  {abs_("left:44px;top:392px;transform:rotate(-4deg)", f'<div style="width:600px;height:360px;padding:26px 20px;background:{CR};box-shadow:0 22px 40px rgba(90,30,0,.35)">{planta}</div>', 2)}
  {abs_("left:72px;top:366px", etiqueta("Antes", B, CR))}
  {abs_("right:-50px;top:706px", tablet("modo-edicao", 800, 2, recorte=(80, 262, 700, 330)), 4)}
  {abs_("right:72px;top:676px", etiqueta("Agora", CR, K), 5)}
  {abs_("left:690px;top:404px;width:330px", f'<div style="font-weight:600;font-size:32px;line-height:1.35;color:{K}">No Modo Edição desenhas a sala tal como ela é.</div>')}
</div>"""

# post-10
esp = foto("restr-post-10", 1)
p10 = f"""<div class="post" style="background:{B}">
  <div style="position:absolute;left:0;right:0;top:0;height:610px;background:url({foto_uri(esp, 1300)}) center 38%/cover"></div>
  <div style="position:absolute;left:0;top:0;width:470px;height:176px;background:{B};border-bottom-right-radius:60px;z-index:2"></div>
  {abs_("left:72px;top:58px", logo("creme", 62))}
  {abs_("right:64px;top:312px", tablet("sala", 520, 3, recorte=(0, 186, 530, 316)), 4)}
  {abs_("left:72px;right:72px;top:650px", f'<h1 style="font-size:92px;letter-spacing:-3.5px;color:{CR}">Saiu o sol.<br>Encheu a <em style="color:{L2}">esplanada.</em></h1><div style="margin-top:26px;font-size:34px;font-weight:500;line-height:1.35;color:{CR}">Sala e esplanada, cada zona no seu mapa.</div>', 5)}
  {abs_("right:72px;bottom:50px", site(CR))}
</div>"""

# post-11: relógio com a hora de almoço a gastar-se (12h30 a 13h30)
def relogio(minutos, lado=300, fundo="#fff"):
    """Setor laranja: minutos já gastos desde as 12h30."""
    def pt(m, r):
        a = math.radians(m * 6 - 90); return 150 + r * math.cos(a), 150 + r * math.sin(a)
    x0, y0 = pt(30, 118); x1, y1 = pt(30 + minutos, 118)
    setor = f'<path d="M150 150 L{x0:.1f} {y0:.1f} A118 118 0 {1 if minutos > 30 else 0} 1 {x1:.1f} {y1:.1f} Z" fill="{L}"/>' if minutos < 60 else f'<circle cx="150" cy="150" r="118" fill="{L}"/>'
    if minutos == 0: setor = ""
    marcas = "".join('<line x1="{:.1f}" y1="{:.1f}" x2="{:.1f}" y2="{:.1f}" stroke="{}" stroke-width="{}" stroke-linecap="round"/>'.format(*pt(i * 5, 128), *pt(i * 5, 116 if i % 3 else 108), B, 5 if i % 3 else 8) for i in range(12))
    mx, my = pt(30 + minutos, 100)
    h = (12.5 + minutos / 60) * 5; hx, hy = pt(h, 62)
    return (f'<svg width="{lado}" height="{lado}" viewBox="0 0 300 300" style="display:block"><circle cx="150" cy="150" r="142" fill="{fundo}" stroke="{B}" stroke-width="10"/>{setor}{marcas}'
            f'<path d="M150 150 L{hx:.1f} {hy:.1f}" stroke="{B}" stroke-width="13" stroke-linecap="round"/><path d="M150 150 L{mx:.1f} {my:.1f}" stroke="{B}" stroke-width="8" stroke-linecap="round"/><circle cx="150" cy="150" r="13" fill="{B}"/></svg>')

almoco = foto("restr-post-11", 5)
def alm(hora, minutos, titulo, texto, ecra):
    return f"""<div class="post" style="background:{CR}">
  <div class="z">{logo("bordo", 54)}</div>
  {abs_("right:64px;top:56px", relogio(minutos, 270))}
  {abs_("left:72px;top:178px", f'<div style="font-weight:700;font-size:40px;color:{LE}">{hora}</div>')}
  {abs_("left:72px;top:246px", f'<h1 style="font-size:92px;letter-spacing:-3.5px;color:{B}">{titulo}</h1>')}
  {abs_("left:72px;top:462px;width:900px", f'<div style="font-size:33px;font-weight:500;line-height:1.35;color:{K}">{texto}</div>')}
  {ecra}
</div>"""
def d(t): return f'<b style="font-weight:700;color:{LE}">{t}</b>'
a1 = f"""<div class="post" style="background:{CR}">
  <div style="position:absolute;left:0;right:0;top:0;height:600px;background:url({foto_uri(almoco, 1300)}) center 40%/cover"></div>
  <div style="position:absolute;left:0;top:0;width:450px;height:170px;background:{CR};border-bottom-right-radius:60px;z-index:2"></div>
  {abs_("left:72px;top:56px", logo("bordo", 60))}
  {abs_("right:64px;top:316px", relogio(0, 320))}
  {abs_("left:72px;top:648px", f'<div style="font-weight:600;font-size:34px;color:{LE}">Almoço de dia de semana.</div><h1 style="margin-top:14px;font-size:112px;letter-spacing:-4.5px;color:{B}">Têm uma hora<br>para <em style="color:{LE}">almoçar.</em></h1>')}
  {abs_("right:72px;bottom:44px", f'<div class="pill" style="background:{B};color:{CR}">Desliza {seta(CR)}</div>')}
</div>"""
a2 = alm("12h30", 0, 'Chegam<br>sem <em style="color:'+LE+'">reserva.</em>', f'Tocas numa mesa livre, dizes {d("quantas pessoas")} são e estão sentados.',
         abs_("left:270px;top:590px", tablet("quantas-pessoas", 500, 0, recorte=(452, 106, 444, 380)), 2))
a3 = alm("12h40", 10, 'O pedido<br>segue <em style="color:'+LE+'">já.</em>', f'O empregado abre {d("Novo Pedido")}, escolhe a categoria e pesquisa o prato.',
         abs_("left:200px;top:590px", tablet("novo-pedido", 940, 0, recorte=(0, 78, 800, 470)), 2))
a4 = alm("13h20", 50, 'Faltam dez<br><em style="color:'+LE+'">minutos.</em>', f'Pedem a conta e o {d("total")} já lá está, com todos os pedidos da mesa.',
         abs_("left:200px;top:590px", tablet("conta", 960, 0, recorte=(0, 0, 780, 420)), 2))
a5 = f"""<div class="post" style="background:{CR}">
  {circulo(corta(foto("restr-post-07", 2), "peixe", (.05, .18, 1, 1)), "right:-190px;top:-170px", 720)}
  <div class="z">{logo("bordo", 72)}</div>
  {abs_("left:72px;top:590px", f'<h1 style="font-size:108px;letter-spacing:-4px;color:{B}">Saíram a horas.<br>E <em style="color:{LE}">voltam.</em></h1>')}
  {abs_("left:72px;right:72px;bottom:62px", f'<div style="display:flex;justify-content:space-between;align-items:flex-end">{cta_pill(B, CR, B)}{tel(K, "right")}</div>')}
</div>"""

# post-12
burg = foto("restr-post-12", 5)
def bolha(quem, t, f, c, lado):
    raio = "34px 34px 34px 8px" if lado == "left" else "34px 34px 8px 34px"
    return (f'<div style="display:flex;flex-direction:column;align-items:{"flex-start" if lado == "left" else "flex-end"}">'
            f'<div style="font-weight:600;font-size:22px;color:#c9ccd6;margin:0 14px 8px">{quem}</div>'
            f'<div style="background:{f};color:{c};border-radius:{raio};padding:20px 32px;font-weight:600;font-size:36px;line-height:1.25">{t}</div></div>')
p12 = f"""<div class="post" style="background:#0d1617">
  <div style="position:absolute;left:-40px;top:250px;width:860px;height:860px;background:url({foto_uri(burg, 1200)}) center/cover;
       -webkit-mask-image:linear-gradient(180deg,transparent 0%,#000 22%),linear-gradient(90deg,#000 56%,transparent 97%);-webkit-mask-composite:source-in;mask-composite:intersect"></div>
  <div class="z" style="display:flex;justify-content:space-between;align-items:center">{logo("creme", 56)}{site(CR)}</div>
  <div class="z" style="margin-top:32px">{bolha("Sala", "Eu disse sem cebola.", CR, K, "left")}</div>
  <div class="z" style="margin-top:4px">{bolha("Cozinha", "A mim, ninguém disse nada.", L, K, "right")}</div>
  {abs_("left:610px;top:560px;width:410px", f'<h1 style="font-size:84px;letter-spacing:-3.5px;color:{T}">A nota<br>vai com o<br><em style="color:{L2}">pedido.</em></h1><div style="margin-top:28px;font-size:31px;font-weight:500;line-height:1.35;color:{T}">E aparece no ecrã da Cozinha.</div>')}
</div>"""

# post-13
mesa = corta(foto("restr-post-13-b", 5), "mesa", (.08, .12, .92, .96))
p13 = f"""<div class="post" style="background:{L}">
  <div style="position:absolute;right:0;top:0;width:340px;height:1080px;background:url({foto_uri(mesa, 1300)}) 32% center/cover"></div>
  <div style="position:absolute;right:0;top:0;width:340px;height:1080px;background:linear-gradient(180deg,rgba(13,15,20,.5),rgba(13,15,20,.1) 40%,rgba(13,15,20,.1))"></div>
  <div style="position:absolute;right:36px;top:44px;height:560px;writing-mode:vertical-rl;font-weight:900;font-size:200px;line-height:1;letter-spacing:-8px;color:rgba(255,244,236,.34);z-index:2">MESA</div>
  <div class="z">{logo("preto", 58)}</div>
  <h1 style="margin-top:52px;font-size:120px;letter-spacing:-5px;color:{K}">Há mesa<br>para <em style="color:{CR}">dois?</em></h1>
  <div class="z" style="margin-top:28px;font-size:33px;font-weight:500;line-height:1.35;color:{K};width:590px">Vês as mesas livres no mapa, sem dar a volta à sala.</div>
  {abs_("left:72px;top:572px", tablet("sala", 720, -3, recorte=(0, 0, 640, 250)))}
  {abs_("left:72px;bottom:60px", cta_pill(K, CR, K))}
</div>"""

# post-14
tele = foto("restr-post-14", 1)
p14 = f"""<div class="post" style="background:{CR}">
  {abs_("left:72px;top:58px", logo("bordo", 54))}
  {abs_("right:72px;top:72px", site(B))}
  {abs_("left:72px;right:72px;top:158px", f'<div style="font-weight:700;font-size:30px;color:{LE}">Mito</div><div style="margin-top:6px;font-weight:700;font-size:60px;line-height:1.12;letter-spacing:-2px;color:#5e3c35;text-decoration:line-through;text-decoration-color:{L};text-decoration-thickness:4px">“Os clientes têm de instalar mais uma aplicação.”</div>')}
  <div style="position:absolute;left:0;right:0;top:372px;height:370px;background:url({foto_uri(tele, 1300)}) center 20%/cover"></div>
  <div style="position:absolute;left:0;right:0;top:742px;bottom:0;background:{B}"></div>
  {abs_("left:72px;right:72px;top:776px", f'<div style="font-weight:700;font-size:30px;color:{L2}">Realidade</div><h1 style="margin-top:8px;font-size:84px;letter-spacing:-3px;color:{CR}">Não instalam <em style="color:{L2}">nada.</em></h1><div style="margin-top:18px;font-size:32px;font-weight:500;line-height:1.35;color:{CR}">O QR da mesa abre uma página no telemóvel. É só escolher e pedir.</div>')}
</div>"""

# post-15
p15 = f"""<div class="post" style="background:{E}">
  <div class="z" style="display:flex;justify-content:space-between;align-items:center">{logo("creme", 58)}{site(CR)}</div>
  {abs_("left:72px;right:72px;top:208px", f'<div style="font-weight:700;font-size:74px;line-height:1.1;letter-spacing:-2.5px;color:{T}">“Dá para pagar<br>com MBWay?”</div>')}
  {abs_("left:48px;top:324px", f'<div style="font-family:Fraunces;font-style:italic;font-weight:700;font-size:560px;line-height:1;letter-spacing:-22px;color:{L}">Dá.</div>', 2)}
  {abs_("left:72px;right:72px;bottom:64px", f'<div style="font-size:36px;font-weight:500;line-height:1.35;color:{T}">Dinheiro, MBWay ou Multibanco.<br>Fechas a mesa como o cliente preferir.</div>')}
</div>"""

# post-16
maos = foto("restr-post-12-b", 1)
p16 = f"""<div class="post" style="background:{L}">
  {circulo(maos, "left:-230px;top:470px", 780, "rgba(90,30,0,.4)", "50% 60%/118%")}
  <div class="z">{logo("preto", 58)}</div>
  <h1 style="margin-top:44px;font-size:112px;letter-spacing:-4.5px;color:{K}">Nem todos têm<br>de ver <em style="color:{CR}">tudo.</em></h1>
  {abs_("left:610px;top:414px;width:410px", f'<div style="font-size:32px;font-weight:500;line-height:1.35;color:{K}">Cada perfil com o seu acesso.</div>')}
  {abs_("left:390px;top:572px", tablet("utilizadores", 800, -3, recorte=(0, 82, 640, 284)))}
  {abs_("right:72px;bottom:44px", site(K))}
</div>"""

LOTE = {
    "semana-04": {"post-07-menu-mudou": p07, "post-08-sondagem-2026": p08},
    "semana-05": {"post-09-onde-e-a-mesa": p09, "post-10-esplanada-cheia": p10},
    "semana-06": {**{f"post-11-hora-de-almoco-{i}": s for i, s in enumerate((a1, a2, a3, a4, a5), 1)}, "post-12-sem-cebola": p12},
    "semana-07": {"post-13-mesa-para-dois": p13, "post-14-mito-instalar": p14},
    "semana-08": {"post-15-mbway": p15, "post-16-perfis-equipa": p16},
}
if __name__ == "__main__":
    filtro = sys.argv[1] if len(sys.argv) > 1 else ""
    for sem, posts in LOTE.items():
        posts = {k: v for k, v in posts.items() if filtro in k}
        if posts:
            render(posts, RESTR / "imagens" / sem)
