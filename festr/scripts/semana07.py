"""Festr, semana-07 (qua 20/01/2027 e sáb 23/01/2027, 10:30 Lisboa).
post-13: FS10 Lista em cartões, fundo roxo, crachás dos 8 perfis: muda o turno, muda o PIN.
post-14: FS11 Estados coloridos, fotografia escura (telemóvel no concerto): o mesmo bilhete apresentado três vezes à porta.
"""
import pathlib, sys, random
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from kit_festr import *

OUT = FESTR / "imagens" / "semana-07"

perfis = [("Presidente", C["tinta"]), ("Bar", FESTA["amarelo"]), ("Bilheteira", FESTA["rosa"]), ("Tesouraria", FESTA["azul"]),
          ("Cozinha", FESTA["rosa"]), ("Pedidos", FESTA["azul"]), ("Restaurante", FESTA["amarelo"]), ("Geral", C["tinta"])]
rots = [-3, 2, -1.5, 3, 2.5, -2, 3, -2.5]
def fila(ps, rs, top):
    corda = f'<div style="position:absolute;z-index:5;left:0;right:0;top:{top - 56}px;height:5px;background:#D9D6FF"></div>'
    return corda + "".join(cracha(n, c, f"position:absolute;z-index:3;left:{72 + i * 243}px;top:{top}px", r) for i, ((n, c), r) in enumerate(zip(ps, rs)))

post13 = f"""
<div class="post" style="color:#fff">
  {fundo("roxo")}
  {topo("roxo")}
  <h1 style="font-size:124px;letter-spacing:-5.6px;margin-top:44px;line-height:.98;color:#fff">Muda o turno.<br><b style="color:{C["tinta"]}">Muda o PIN.</b></h1>
  {fila(perfis[:4], rots[:4], 474)}
  {fila(perfis[4:], rots[4:], 786)}
</div>
"""


def qr(px, n=21, seed=7):
    """Desenho decorativo parecido com um QR (não codifica nada, não se lê)."""
    rnd = random.Random(seed); c = px / n; o = ""
    canto = lambda i, j: (i < 7 and j < 7) or (i < 7 and j >= n - 7) or (i >= n - 7 and j < 7)
    for i in range(n):
        for j in range(n):
            if not canto(i, j) and rnd.random() < .5:
                o += f'<rect x="{j * c:.1f}" y="{i * c:.1f}" width="{c + .3:.1f}" height="{c + .3:.1f}"/>'
    for a, b in ((0, 0), (0, n - 7), (n - 7, 0)):
        o += f'<rect x="{(b + .5) * c:.1f}" y="{(a + .5) * c:.1f}" width="{6 * c:.1f}" height="{6 * c:.1f}" fill="none" stroke="#1A1A2E" stroke-width="{c:.1f}"/><rect x="{(b + 2) * c:.1f}" y="{(a + 2) * c:.1f}" width="{3 * c:.1f}" height="{3 * c:.1f}"/>'
    return f'<svg width="{px}" height="{px}" viewBox="0 0 {px} {px}" fill="#1A1A2E">{o}</svg>'


def bilhete(ordem, estado, cor, css, rot):
    return (f'<div class="z" style="position:absolute;{css};width:300px;height:330px;transform:rotate({rot}deg);filter:drop-shadow(0 28px 34px rgba(0,0,0,.55))">'
            f'<div style="height:100%;background:#FFFDF6;border-radius:16px;color:{C["tinta"]};display:flex;flex-direction:column;align-items:center;padding-top:26px;'
            f'-webkit-mask:radial-gradient(circle 15px at 0 226px,transparent 98%,#000) left/51% 100% no-repeat,radial-gradient(circle 15px at 100% 226px,transparent 98%,#000) right/51% 100% no-repeat">'
            f'<div style="font-weight:800;font-size:27px;letter-spacing:-.6px;margin-bottom:16px">{ordem}</div>{qr(132)}'
            f'<div style="position:absolute;left:24px;right:24px;top:225px;border-top:3px dotted #C9C6D8"></div>'
            f'<div style="position:absolute;left:0;right:0;top:246px;text-align:center">{carimbo(estado, cor, rot=-3, fs=24)}</div></div></div>')


# zona do ecrã do telemóvel na fotografia (toda branca): leva o mesmo bilhete fotografado
post14 = f"""
<div class="post" style="color:#fff">
  <div style="position:absolute;inset:0;z-index:0;background:url({foto_uri(FESTR / "fotos" / "semana-07-post-14.jpg")}) 50% 0/1080px"></div>
  <div style="position:absolute;inset:0;z-index:1;background:linear-gradient(180deg,rgba(21,21,42,.80) 0%,rgba(21,21,42,.52) 32%,rgba(21,21,42,.10) 46%,rgba(21,21,42,.30) 62%,rgba(21,21,42,.94) 100%)"></div>
  <div style="position:absolute;z-index:2;left:378px;top:438px;width:196px;height:140px;transform:rotate(-1deg);display:flex;align-items:center;justify-content:center">{qr(112)}</div>
  {topo("escuro", botao=False)}
  {ecra("validacao-bilhetes", 330, rot=0, recorte=(14, 10, 302, 64), css="right:72px;top:58px", raio=18)}
  <h1 style="font-size:106px;letter-spacing:-4.6px;margin-top:40px;line-height:.98;color:#fff">Um bilhete.<br>Três primos à porta.</h1>
  {bilhete("1.º primo", "BILHETE VÁLIDO", "#0B9A6B", "left:60px;top:682px", -4)}
  {bilhete("2.º primo", "JÁ UTILIZADO", "#C77700", "left:390px;top:700px", 2)}
  {bilhete("3.º primo", "JÁ UTILIZADO", "#C77700", "left:720px;top:680px", 5)}
</div>
"""

if __name__ == "__main__":
    render({"post-13-turno-pin": post13, "post-14-tres-primos": post14}, OUT)
