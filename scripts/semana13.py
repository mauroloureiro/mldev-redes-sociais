"""Semana 13 (28/12/2026 a 01/01/2027): F11 Dados/gráfico (52 semanas de 2027, primeira versão da app em 6 a 8) · F6 Sondagem (dia de inventário) · F3 Tipografia pura (ano novo).
Uso: python3 scripts/semana13.py
"""
import sys, pathlib, os
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from kit import *

REPO = pathlib.Path(__file__).resolve().parent.parent
OUT = REPO / "imagens" / "semana-13"
F = pathlib.Path(os.environ.get("MLDEV_FOTOS", REPO / "fotos" / "candidatas"))  # fotos apagadas do repo depois de usadas
SKY, BLUE, NAVY, PAPER, INK = "#4EC2F9", "#103CE7", "#172041", "#ECECE8", "#0a0a0a"

# ---------- 34 · F11 Dados · 52 semanas, 13 por trimestre ----------
def quadrado(i):
    if i <= 6: return f'background:{INK}'
    if i <= 8: return f'background:repeating-linear-gradient(45deg,{INK} 0 7px,transparent 7px 14px);border:4px solid {INK}'
    return 'border:3px solid rgba(10,10,10,.34)'
LINHAS = "".join(
    f'<div style="display:flex;align-items:center;gap:11px;margin-bottom:11px"><span style="width:104px;font-family:\'JB\';font-weight:700;font-size:23px">{t}</span>'
    + "".join(f'<i style="width:53px;height:53px;{quadrado(l*13+c+1)}"></i>' for c in range(13)) + '</div>'
    for l, t in enumerate(["jan-mar", "abr-jun", "jul-set", "out-dez"]))
P34 = f"""<div class="post" style="background:{SKY};color:{INK}">
<div class="grain" style="background-image:url(&quot;{GRAIN_DARK}&quot;);opacity:.35"></div>
<div style="position:relative;z-index:3;font-weight:900;font-size:91px;line-height:1.02;letter-spacing:-4px">“Este ano é que<br>fazemos a app.”</div>
<div style="position:relative;z-index:3;margin-top:22px;font-weight:700;font-size:36px;letter-spacing:-.5px">Também disseste isto no ano passado?</div>
<div style="position:absolute;z-index:3;left:72px;top:446px">
 <div style="font-weight:800;font-size:30px;margin-bottom:22px">As 52 semanas de 2027:</div>{LINHAS}</div>
<div style="position:absolute;z-index:3;left:72px;bottom:64px;display:flex;align-items:flex-end;gap:30px">
 <div style="font-weight:900;font-size:150px;line-height:.8;letter-spacing:-8px;white-space:nowrap">6 a 8</div>
 <div style="font-weight:800;font-size:34px;line-height:1.22">semanas para a<br>primeira versão<br>da tua app.</div></div>
<div style="position:absolute;z-index:3;right:72px;bottom:64px">{logo_html(INK)}</div>
</div>"""

# ---------- 35 · F6 Sondagem · dia de inventário ----------
def opcao(l, n, t):
    return (f'<div style="display:flex;align-items:center;border-top:3px solid rgba(255,255,255,.4);height:196px">'
            f'<span style="flex:none;width:74px;height:74px;border-radius:50%;background:{SKY};color:{INK};font-weight:900;font-size:40px;display:flex;align-items:center;justify-content:center">{l}</span>'
            f'<span style="width:330px;text-align:center;font-weight:900;font-size:176px;line-height:1;letter-spacing:-9px">{n}</span>'
            f'<span style="font-weight:800;font-size:44px;letter-spacing:-1px">{t}</span></div>')
P35 = f"""<div class="post" style="color:#fff">
{foto_bg(F/'post-35'/'07.jpg', 'escuro', blur=2)}
<div style="position:absolute;inset:0;z-index:1;background:rgba(10,10,10,.42)"></div>
<div style="position:relative;z-index:3;display:flex;justify-content:space-between;align-items:flex-start">
 <div style="font-weight:900;font-size:74px;line-height:1.04;letter-spacing:-3px">Dia de inventário.<br><span style="color:{SKY}">Quantas há, afinal?</span></div>{logo_html('#fff')}</div>
<div style="position:absolute;z-index:3;left:72px;right:72px;top:290px">{opcao('A','48','diz o papel')}{opcao('B','41','diz a prateleira')}{opcao('C','52','diz o Excel')}
 <div style="border-top:3px solid rgba(255,255,255,.4)"></div></div>
<div style="position:absolute;z-index:3;left:72px;right:72px;bottom:62px;font-weight:800;font-size:34px;line-height:1.3">Em qual confias na tua empresa?<br><span style="color:{SKY}">Responde A, B ou C nos comentários.</span></div>
</div>"""

# ---------- 36 · F3 Tipografia · ano novo ----------
P36 = f"""<div class="post" style="color:#fff">
{foto_bg(F/'post-36'/'05.jpg', 'navy')}
<div style="position:absolute;z-index:3;left:0;right:0;top:78px;display:flex;justify-content:center">{logo_html('#fff')}</div>
<div style="position:absolute;z-index:3;left:0;right:0;top:246px;text-align:center;font-weight:900;font-size:96px;line-height:1.04;letter-spacing:-4px">“Sempre se<br>fez assim.”</div>
<div style="position:absolute;z-index:3;left:0;right:0;top:528px;text-align:center;font-weight:900;font-size:170px;line-height:1;letter-spacing:-8px;color:{SKY};white-space:nowrap">Até ontem.</div>
<div style="position:absolute;z-index:3;left:0;right:0;bottom:78px;text-align:center"><div style="font-weight:800;font-size:40px">Bom 2027.</div>
 <div style="margin-top:12px;font-weight:700;font-size:28px">Da Figueira da Foz para as empresas de todo o país.</div></div>
</div>"""

if __name__ == "__main__":
    render({"post-34-app-52-semanas": P34, "post-35-dia-de-inventario": P35, "post-36-ano-novo": P36}, OUT)
