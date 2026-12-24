"""Semana 16 (18 a 22/1/2027, plano de janeiro): 43 Carrossel 5 slides 4:5 "Vamos ter um programa novo." (perguntas e respostas em balões) · 44 Dicionário "programa à medida".
Uso: python3 scripts/semana16.py
"""
import sys, pathlib, os
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from kit import *

REPO = pathlib.Path(__file__).resolve().parent.parent
F = pathlib.Path(os.environ.get("MLDEV_FOTOS", REPO / "fotos" / "candidatas"))  # fotos apagadas do repo depois de usadas
SKY, BLUE, NAVY, PAPER, INK = "#4EC2F9", "#103CE7", "#172041", "#ECECE8", "#0a0a0a"
MONO = "font-family:JB;font-weight:700"

from semana14 import dicionario
OUT = REPO / "imagens" / "semana-16"

def topo(e): return f'<div class="top"><span class="tag" style="font-size:24px;font-weight:700">{e}</span>{logo_html("#fff")}</div>'

P43_1 = f"""<div class="post" style="color:#fff">
{foto_bg(F/'post-43-1'/'06.jpg', 'navy', h=1350)}
{topo('Software de gestão · 1/5')}
<div style="position:absolute;z-index:3;left:72px;top:190px;background:#fff;color:{INK};border-radius:44px 44px 44px 0;padding:44px 52px 50px;font-weight:900;font-size:92px;line-height:1.02;letter-spacing:-4px">“Vamos ter um<br>programa novo.”</div>
<div style="position:absolute;z-index:3;left:72px;right:60px;bottom:270px;font-weight:900;font-size:92px;line-height:1.03;letter-spacing:-4px;color:{SKY}">E o escritório<br>ficou em silêncio.</div>
<div style="position:absolute;z-index:3;left:72px;right:72px;bottom:76px;display:flex;justify-content:space-between;align-items:flex-end;gap:40px">
 <div style="font-weight:800;font-size:37px;line-height:1.28">3 perguntas que a equipa faz,<br>mesmo quando não as diz.</div><span style="{MONO};font-size:26px;white-space:nowrap">DESLIZA →</span></div>
</div>"""

def pergunta(foto, etiqueta, q, a, estilo, rec=None, blur=0, cen=(.5, .5)):
    return f"""<div class="post" style="color:#fff">
{foto_bg(foto, estilo, h=1350, recorte=rec, blur=blur, centro=cen)}
{topo(etiqueta)}
<div style="position:absolute;z-index:3;left:72px;top:250px;max-width:860px;background:#fff;color:{INK};border-radius:44px 44px 44px 0;padding:46px 54px 54px;font-weight:900;font-size:88px;line-height:1.04;letter-spacing:-3.5px">{q}</div>
<div style="position:absolute;z-index:3;right:72px;bottom:130px;max-width:800px;background:{SKY};color:{INK};border-radius:44px 44px 0 44px;padding:44px 54px 50px;font-weight:800;font-size:60px;line-height:1.14;letter-spacing:-2px">{a}</div>
</div>"""

P43_5 = f"""<div class="post" style="color:#fff">
{foto_bg(F/'post-43-5'/'03.jpg', 'escuro', h=1350)}
{topo('5/5')}
<div style="position:absolute;z-index:3;left:72px;right:60px;top:200px;font-weight:900;font-size:108px;line-height:1.02;letter-spacing:-4.5px">Primeiro, ver como a equipa trabalha.<div style="color:{SKY};margin-top:30px">Só depois se faz o programa.</div></div>
<div style="position:absolute;z-index:3;left:72px;bottom:76px;{MONO};font-size:27px;background:#fff;color:{INK};padding:16px 26px">GUARDA PARA A PRÓXIMA REUNIÃO</div>
</div>"""

if __name__ == "__main__":
    render({
        "post-43-programa-novo-1": P43_1,
        "post-43-programa-novo-2": pergunta(F/'post-43-2'/'05.jpg', 'Pergunta 1 · 2/5', '“E os dados que já temos?”', 'Passamos os dados que já tens para o programa novo.', 'escuro'),
        "post-43-programa-novo-3": pergunta(F/'post-43-3'/'04.jpg', 'Pergunta 2 · 3/5', '“Muda tudo de um dia para o outro?”', 'Não. Entra por<br>fases, uma parte<br>de cada vez.', 'navy'),
        "post-43-programa-novo-4": pergunta(F/'post-43-4'/'02.jpg', 'Pergunta 3 · 4/5', '“E se houver um problema?”', 'Há suporte e manutenção depois da entrega.', 'escuro'),
        "post-43-programa-novo-5": P43_5}, OUT, h=1350)
    render({"post-44-programa-a-medida": dicionario(F/'post-47-4'/'08.jpg', 'pro·gra·ma à me·di·da', 74, 'nome masculino &nbsp;·&nbsp; uso corrente na MLDEV',
        'Programa de gestão feito de raiz para uma só empresa.', 'Sítio onde vendas, stocks, produção e CRM se encontram.',
        '“Onde é que isso está?” “No programa.”', 'proposta gratuita', 'Respondemos em 24 horas<br>WhatsApp +351 925 940 539', rot=1.3, cima=206)}, OUT)
