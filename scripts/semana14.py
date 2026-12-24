"""Semana 14 (4 a 8/1/2027, plano de janeiro): 37 Dicionário "folha paralela" · 38 Carrossel 6 slides 4:5 "A vida de uma folha paralela" (a grelha cresce de slide para slide).
Uso: python3 scripts/semana14.py
"""
import sys, pathlib, os
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from kit import *

REPO = pathlib.Path(__file__).resolve().parent.parent
F = pathlib.Path(os.environ.get("MLDEV_FOTOS", REPO / "fotos" / "candidatas"))  # fotos apagadas do repo depois de usadas
SKY, BLUE, NAVY, PAPER, INK = "#4EC2F9", "#103CE7", "#172041", "#ECECE8", "#0a0a0a"
MONO = "font-family:JB;font-weight:700"

OUT = REPO / "imagens" / "semana-14"

# ---------- 37 · Dicionário das PME ----------
def dicionario(foto, palavra, tam, classe, d1, d2, citacao, ver, fim, rot=-1.4, blur=3, cima=176):
    def d(n, t): return (f'<div style="display:flex;gap:18px;margin-top:{34 if n==1 else 18}px;font-size:32px;font-weight:700;line-height:1.34"><b style="font-weight:900;color:{BLUE}">{n}.</b><span>{t}</span></div>')
    return f"""<div class="post" style="color:#fff">
{foto_bg(foto, 'azul', blur=blur)}
<div class="top"><span class="tag" style="color:#fff;font-size:22px;font-weight:700">Dicionário das PME</span>{logo_html('#fff')}</div>
<div style="position:absolute;z-index:3;left:72px;top:{cima}px;width:936px;padding:56px 58px 52px;background:{PAPER};color:{INK};transform:rotate({rot}deg);box-shadow:0 34px 70px rgba(0,0,0,.35)">
 <div class="grain" style="background-image:url(&quot;{CRUMPLE}&quot;);opacity:.35;z-index:0"></div>
 <div style="position:relative;z-index:2">
  <div style="font-weight:900;font-size:{tam}px;line-height:1;letter-spacing:-4px;white-space:nowrap">{palavra}</div>
  <div style="{MONO};font-size:23px;color:{BLUE};margin-top:20px">{classe}</div>
  {d(1, d1)}{d(2, d2)}
  <div style="margin-top:32px;padding-left:22px;border-left:5px solid {BLUE};font-size:31px;font-weight:700;line-height:1.35;color:#333">{citacao}</div>
  <div style="margin-top:32px;{MONO};font-size:24px">VER TAMBÉM: <span style="background:{BLUE};color:#fff;padding:4px 14px">{ver}</span></div>
 </div></div>
<div style="position:absolute;z-index:3;left:72px;right:72px;bottom:64px;font-size:35px;font-weight:800;line-height:1.28">{fim}</div>
</div>"""

# ---------- 38 · Carrossel: a folha cresce ----------
CAB = ["encomenda", "obs.", "urgente?", "quem trata", "total", "falta"]
def grelha(cols, linhas, nova=None, amarelos=(), formulas=False, ficheiros=()):
    cw, ch = 156, 62
    o = "".join(f'<div style="{MONO};font-size:21px;padding:14px 20px;background:{"#fff" if i==len(ficheiros)-1 else "rgba(255,255,255,.55)"};color:{INK};border-radius:10px 10px 0 0;margin-right:6px;white-space:nowrap">{f}</div>' for i, f in enumerate(ficheiros))
    h = f'<div style="display:flex">{o}</div>' if o else ''
    h += f'<div style="display:grid;grid-template-columns:repeat({cols},{cw}px);border-left:2px solid rgba(255,255,255,.6);border-top:2px solid rgba(255,255,255,.6);width:{cols*cw+2}px;background:rgba(10,10,10,.42)">'
    cel = f'height:{ch}px;border-right:2px solid rgba(255,255,255,.6);border-bottom:2px solid rgba(255,255,255,.6);display:flex;align-items:center;padding:0 13px;{MONO};font-size:20px;white-space:nowrap;overflow:hidden;'
    larg = [96, 70, 110, 84, 58, 104, 76, 92, 64, 100]
    for l in range(linhas):
        for c in range(cols):
            if l == 0:
                bg = SKY if c == nova else 'rgba(255,255,255,.92)'
                h += f'<div style="{cel}background:{bg};color:{INK}">{CAB[c]}</div>'; continue
            am = (l, c) in amarelos
            if c == 0: t = f'{141+l:04d}'
            elif formulas and c == 4: t = '=SE(F2&lt;…' if l % 3 else '#REF!'
            else: t = f'<i style="display:block;height:12px;border-radius:6px;width:{larg[(l*3+c)%10]}px;background:{"rgba(10,10,10,.55)" if am else "rgba(255,255,255,.5)"}"></i>'
            h += f'<div style="{cel}color:{INK if am else "#fff"};background:{"#FFD84D" if am else ("rgba(78,194,249,.28)" if c==nova else "transparent")}">{t}</div>'
    return h + '</div>'

def slide(foto, estilo, etiqueta, branco, azul, folha='', fundo='', tam=88, blur=1, rec=None, cen=(.5, .5)):
    return f"""<div class="post" style="color:#fff">
{foto_bg(foto, estilo, h=1350, blur=blur, recorte=rec, centro=cen)}
<div class="top"><span class="tag" style="font-size:24px;font-weight:700">{etiqueta}</span>{logo_html('#fff')}</div>
<div style="position:absolute;z-index:3;left:72px;top:170px">{folha}</div>
<div style="position:absolute;z-index:3;left:72px;right:60px;bottom:{150 if fundo else 84}px;font-weight:900;font-size:{tam}px;line-height:1.04;letter-spacing:-3.5px">{branco}<div style="color:{SKY};margin-top:18px">{azul}</div></div>
{f'<div style="position:absolute;z-index:3;left:72px;right:72px;bottom:72px;{MONO};font-size:26px">{fundo}</div>' if fundo else ''}
</div>"""

G3 = {(2,2),(3,0),(3,2),(5,1),(6,2),(6,3)}
G4 = G3 | {(7,3),(8,0),(4,3)}
G5 = G4 | {(9,1),(9,5),(5,5),(2,5)}
C = {
 1: slide(F/'folha-portatil.jpg', 'base', 'Software de gestão · 1/6', 'Ninguém cria uma folha paralela.', 'Ela vai crescendo.', grelha(1, 4), 'DESLIZA →', tam=100),
 2: slide(F/'post-38-2'/'06.jpg', 'base', 'Semana 1 · 2/6', '“É só uma<br>coluna a mais.”', 'O programa não tinha aquele campo.', grelha(2, 6, nova=1)),
 3: slide(F/'post-38-3'/'02.jpg', 'base', 'Mês 3 · 3/6', '“Pinta a amarelo<br>os urgentes.”', 'Agora há um<br>código de cores.', grelha(4, 7, nova=3, amarelos=G3)),
 4: slide(F/'postit-vazio.jpg', 'base', 'Ano 2 · 4/6', '“Não mexas aí,', 'que isso tem fórmulas.”', grelha(5, 9, nova=4, amarelos=G4, formulas=True), tam=94),
 5: slide(F/'post-38-5'/'08.jpg', 'base', 'Ano 3 · 5/6', 'As decisões já saem do ficheiro.', 'E há três cópias dele.', grelha(6, 10, amarelos=G5, formulas=True, ficheiros=('folha.xlsx', 'folha_final.xlsx', 'folha_final_2.xlsx')), rec=(0, .2, .82, 1)),
 6: slide(F/'post-47-7'/'06.jpg', 'escuro', '6/6', 'A folha fez<br>o que pôde.', 'Agora a empresa precisa de um programa feito para ela.', '', 'GUARDA ESTE CARROSSEL', tam=94, blur=0),
}

if __name__ == "__main__":
    render({"post-37-folha-paralela": dicionario(F/'post-37'/'01.jpg', 'fo·lha pa·ra·le·la', 100, 'nome feminino &nbsp;·&nbsp; uso corrente nas PME',
        'Ficheiro de Excel que a equipa mantém à parte, porque aquilo não cabe em mais lado nenhum.', 'Sítio onde está a informação que devia estar à vista de todos.',
        '“Isso não está no programa. Está no ficheiro.”', 'programa à medida', 'E se houvesse um programa<br>feito para a tua empresa?')}, OUT)
    render({f"post-38-vida-folha-paralela-{i}": h for i, h in C.items()}, OUT, h=1350)
