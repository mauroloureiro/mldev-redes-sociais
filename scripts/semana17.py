"""Semana 17 (25 a 29/1/2027, plano de janeiro): 46 Diálogo de bastidores · 47 Carrossel 7 slides 4:5 "Um programa de gestão só para a tua empresa" (4 passos com barra de progresso).
Uso: python3 scripts/semana17.py
"""
import sys, pathlib, os
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from kit import *

REPO = pathlib.Path(__file__).resolve().parent.parent
F = pathlib.Path(os.environ.get("MLDEV_FOTOS", REPO / "fotos" / "candidatas"))  # fotos apagadas do repo depois de usadas
SKY, BLUE, NAVY, PAPER, INK = "#4EC2F9", "#103CE7", "#172041", "#ECECE8", "#0a0a0a"
MONO = "font-family:JB;font-weight:700"

OUT = REPO / "imagens" / "semana-17"

P46 = f"""<div class="post" style="color:#fff">
{foto_bg(F/'post-46'/'05.jpg', 'escuro', blur=1)}
<div style="position:absolute;inset:0;z-index:1;background:rgba(10,10,10,.28)"></div>
<div class="top"><span class="tag" style="font-size:22px;font-weight:700">Bastidores · MLDEV</span>{logo_html('#fff')}</div>
<div style="position:absolute;z-index:3;left:72px;right:60px;top:196px;font-weight:900;font-size:94px;line-height:1.03;letter-spacing:-4px">“E este botão,<br>para que serve?”</div>
<div style="position:absolute;z-index:3;left:72px;top:438px;width:440px;height:112px;border:5px dashed #fff;border-radius:56px;display:flex;align-items:center;justify-content:center;{MONO};font-size:46px">[ ? ]</div>
<div style="position:absolute;z-index:3;left:72px;right:60px;top:610px;font-weight:900;font-size:94px;line-height:1.03;letter-spacing:-4px;color:{SKY}">“Se ninguém sabe,<br>não entra.”</div>
<div style="position:absolute;z-index:3;left:72px;right:72px;bottom:64px;font-weight:800;font-size:33px;line-height:1.3">Programas de gestão feitos de raiz,<br>um para cada empresa.</div>
</div>"""

def inteiro(foto, etiqueta, branco, azul, fundo, tam=112, cen=(.5, .5)):
    return f"""<div class="post" style="color:#fff">
{foto_bg(foto, 'azul', h=1350, centro=cen)}
<div class="top"><span class="tag" style="font-size:24px;font-weight:700">{etiqueta}</span>{logo_html('#fff')}</div>
<div style="position:absolute;z-index:3;left:72px;right:60px;top:50%;transform:translateY(-50%);font-weight:900;font-size:{tam}px;line-height:1.02;letter-spacing:-5px">{branco}<div style="color:{INK};background:#fff;display:table;padding:12px 26px 20px;margin:26px 0 0 -8px">{azul}</div></div>
<div style="position:absolute;z-index:3;left:72px;right:72px;bottom:76px;{MONO};font-size:27px">{fundo}</div>
</div>"""

def passo(n, etiqueta, foto, branco, azul, nota='', rec=None, cen=(.5, .5), tam=76):
    barra = "".join(f'<i style="flex:1;height:16px;background:{SKY if i <= n else "rgba(255,255,255,.28)"}"></i>' for i in range(1, 5))
    uri = foto_uri(foto, 1080, h=640, recorte=rec, centro=cen)
    return f"""<div class="post" style="background:{BLUE};color:#fff">
<div style="position:absolute;left:0;top:0;width:1080px;height:640px;background:url({uri}) center/cover;filter:grayscale(.45) brightness(.62) contrast(1.05)"></div>
<div style="position:absolute;left:0;top:0;width:1080px;height:640px;background:linear-gradient(180deg,rgba(10,10,10,.5),rgba(10,10,10,0) 40%)"></div>
<div class="grain" style="background-image:url(&quot;{GRAIN}&quot;);opacity:.5"></div>
<div class="top"><span class="tag" style="font-size:24px;font-weight:700">{etiqueta}</span>{logo_html('#fff')}</div>
<div style="position:absolute;z-index:3;left:0;right:0;top:632px;display:flex;gap:8px">{barra}</div>
{f'<div style="position:absolute;z-index:2;right:44px;bottom:-56px;font-weight:900;font-size:390px;line-height:1;letter-spacing:-20px;color:rgba(255,255,255,.13)">{n}</div>' if not nota else ""}
<div style="position:absolute;z-index:3;left:72px;right:60px;top:716px;font-weight:900;font-size:{tam}px;line-height:1.06;letter-spacing:-3px">{branco}<div style="color:{SKY};margin-top:16px">{azul}</div></div>
{f'<div style="position:absolute;z-index:3;left:72px;right:72px;bottom:76px;font-weight:700;font-size:32px;line-height:1.35">{nota}</div>' if nota else ''}
</div>"""

if __name__ == "__main__":
    render({"post-46-bastidores-botao": P46}, OUT)
    render({
        "post-47-como-trabalhamos-1": inteiro(F/'post-43-1'/'02.jpg', 'Como trabalhamos · 1/7', 'Um programa<br>de gestão', 'só para a<br>tua empresa.', 'DESLIZA →', tam=118, cen=(.5, 1)),
        "post-47-como-trabalhamos-2": passo(1, 'Passo 1 · 2/7', F/'post-38-5'/'04.jpg', 'Vemos como a equipa trabalha hoje', 'e o que faz à mão ou no Excel.', tam=88),
        "post-47-como-trabalhamos-3": passo(2, 'Passo 2 · 3/7', F/'post-47-3'/'05.jpg', 'Recebes uma proposta gratuita,', 'com as fases.', tam=96),
        "post-47-como-trabalhamos-4": passo(3, 'Passo 3 · 4/7', F/'post-47-4'/'02.jpg', 'Fazemos o programa de raiz, por fases,', 'para a equipa começar a usar cedo.', tam=82),
        "post-47-como-trabalhamos-5": passo(4, 'Passo 4 · 5/7', F/'post-47-1'/'02.jpg', 'Depois da entrega,', 'há suporte e manutenção.', rec=(0, .34, 1, .8), tam=100),
        "post-47-como-trabalhamos-6": passo(4, '6/7', F/'post-47-6'/'04.jpg', 'Os dados são teus.', 'O código também, após pagamento integral.', 'Exceto componentes open-source ou de terceiros.<br>Sem licença por utilizador.', tam=88),
        "post-47-como-trabalhamos-7": inteiro(F/'post-38-6'/'02.jpg', '7/7', 'Mais de<br>50 projetos.', 'Respondemos<br>em 24 horas.', 'Link na bio · WhatsApp +351 925 940 539', tam=118),
    }, OUT, h=1350)
