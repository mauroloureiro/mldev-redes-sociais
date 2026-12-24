"""Semana 15 (11 a 15/1/2027, plano de janeiro): 40 Diálogo das comissões, 4 slides 4:5 · 41 Checklist 4:5 "A tua empresa tem uma folha paralela?".
Uso: python3 scripts/semana15.py
"""
import sys, pathlib, os
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from kit import *

REPO = pathlib.Path(__file__).resolve().parent.parent
F = pathlib.Path(os.environ.get("MLDEV_FOTOS", REPO / "fotos" / "candidatas"))  # fotos apagadas do repo depois de usadas
SKY, BLUE, NAVY, PAPER, INK = "#4EC2F9", "#103CE7", "#172041", "#ECECE8", "#0a0a0a"
MONO = "font-family:JB;font-weight:700"

OUT = REPO / "imagens" / "semana-15"

P40_1 = f"""<div class="post" style="color:#fff">
{foto_bg(F/'post-40-1'/'06.jpg', 'escuro', h=1350)}
<div class="top"><span class="tag" style="font-size:24px;font-weight:700">Vendas · guarda para depois</span>{logo_html('#fff')}</div>
<div style="position:absolute;z-index:3;left:72px;right:72px;top:210px;font-weight:900;font-size:98px;line-height:1.03;letter-spacing:-4px">“Quanto levam os comerciais de comissão este mês?”</div>
<div style="position:absolute;z-index:3;right:72px;bottom:296px;text-align:right;font-weight:900;font-size:122px;line-height:1;letter-spacing:-5px;color:{SKY}">“Dá-me<br>até sexta.”</div>
<div style="position:absolute;z-index:3;left:72px;right:72px;bottom:76px;padding-top:30px;border-top:3px solid rgba(255,255,255,.45);display:flex;justify-content:space-between;align-items:flex-end;gap:40px">
 <div style="font-weight:800;font-size:36px;line-height:1.25">3 sinais de que as comissões<br>vivem num Excel</div><span style="{MONO};font-size:26px;white-space:nowrap">desliza →</span></div>
</div>"""

def sinal(n, foto, branco, azul, fim='', rec=None, blur=1, cen=(.5, .5)):
    return f"""<div class="post" style="color:#fff">
{foto_bg(foto, 'azul', h=1350, recorte=rec, blur=blur, centro=cen)}
<div class="top"><span style="{MONO};font-size:26px">{n+1}/4</span>{logo_html('#fff')}</div>
<div style="position:absolute;z-index:3;left:44px;top:{150}px;font-weight:900;font-size:520px;line-height:1;letter-spacing:-30px">{n}.</div>
<div style="position:absolute;z-index:3;left:0;width:984px;bottom:{250 if fim else 120}px;background:#fff;color:{INK};padding:54px 60px 58px 72px;font-weight:900;font-size:80px;line-height:1.06;letter-spacing:-3px">{branco}<div style="color:{BLUE};margin-top:14px">{azul}</div></div>
{f'<div style="position:absolute;z-index:3;left:72px;right:72px;bottom:84px;font-weight:800;font-size:40px;line-height:1.25">{fim}</div>' if fim else ''}
</div>"""

ITENS = ['Há um ficheiro que<br>ninguém pode apagar.', 'Antes de decidir, alguém<br>vai “confirmar ao Excel”.', 'O mesmo cliente está escrito no programa e numa folha.',
         'Há uma macro que<br>ninguém sabe quem fez.', 'Quando o ficheiro está aberto, mais ninguém lhe pode mexer.']
LISTA = "".join(f'<div style="display:flex;align-items:center;gap:32px;height:142px;border-bottom:3px solid rgba(255,255,255,.18)"><div style="flex:none;width:66px;height:66px;border:6px solid {SKY}"></div><span style="font-size:36px;font-weight:700;line-height:1.24">{t}</span></div>' for t in ITENS)
P41 = f"""<div class="post" style="background:{NAVY};color:#fff">
<div class="grain" style="background-image:url(&quot;{GRAIN}&quot;)"></div>
<div class="top"><span class="tag" style="font-size:24px;font-weight:700;color:{SKY}">Software de gestão</span>{logo_html('#fff')}</div>
<div style="position:relative;z-index:3;margin-top:50px;font-weight:900;font-size:92px;line-height:1.02;letter-spacing:-4px;white-space:nowrap">A tua empresa tem<br><span style="color:{SKY}">uma folha paralela?</span></div>
<div style="position:relative;z-index:3;margin-top:26px;width:858px">{LISTA}</div>
<div style="position:absolute;z-index:3;right:58px;top:420px;height:710px;writing-mode:vertical-rl;text-align:center;{MONO};font-size:24px;letter-spacing:5px">GUARDA ESTA LISTA</div>
<div style="position:absolute;z-index:3;left:72px;right:72px;bottom:62px;display:flex;justify-content:space-between;align-items:flex-end">
 <div style="font-weight:900;font-size:40px;line-height:1.18;letter-spacing:-1px;color:{SKY}">Quantos marcaste?<br>Diz nos comentários.</div>
 <div style="text-align:right;font-weight:800;font-size:27px;line-height:1.4">Proposta gratuita<br>WhatsApp +351 925 940 539</div></div>
</div>"""

if __name__ == "__main__":
    render({
        "post-40-comissoes-1": P40_1,
        "post-40-comissoes-2": sinal(1, F/'post-40-2'/'01.jpg', 'Antes de pagar,', 'alguém cruza faturas à mão.', blur=5),
        "post-40-comissoes-3": sinal(2, F/'post-37'/'07.jpg', 'Cada comercial faz a sua conta.', 'E nem sempre bate com a do escritório.', rec=(.36, 0, 1, .8)),
        "post-40-comissoes-4": sinal(3, F/'post-40-4'/'04.jpg', 'As regras mudaram.', 'O ficheiro<br>ainda não sabe.', 'Um programa à medida sabe<br>as regras da tua empresa.', blur=2),
        "post-41-checklist-folha-paralela": P41}, OUT, h=1350)
