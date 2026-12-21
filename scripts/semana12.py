"""Semana 12 (21 a 25/12/2026): F2 Carrossel (pingue-pongue entre fornecedores, consultoria IT) · F14 Situação do dia a dia (resposta automática de férias) · F12 Frase da marca (Natal).
Uso: python3 scripts/semana12.py
"""
import sys, pathlib, os, io
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from kit import *
from PIL import Image

REPO = pathlib.Path(__file__).resolve().parent.parent
OUT = REPO / "imagens" / "semana-12"
F = pathlib.Path(os.environ.get("MLDEV_FOTOS", REPO / "fotos" / "candidatas"))  # fotos apagadas do repo depois de usadas
SKY, BLUE, NAVY, PAPER = "#4EC2F9", "#103CE7", "#172041", "#ECECE8"

def recorte(path, caixa):
    """Recorta uma zona (frações x0,y0,x1,y1) para tirar marcas e ecrãs do enquadramento."""
    im = Image.open(path); w, h = im.size
    b = io.BytesIO(); im.crop((int(caixa[0]*w), int(caixa[1]*h), int(caixa[2]*w), int(caixa[3]*h))).save(b, "PNG"); b.seek(0)
    return b

# ---------- 31 · F2 Carrossel · gestão de projetos IT / fornecedores ----------
def bola(x, y, r=44):
    return (f'<circle cx="{x}" cy="{y+r*0.35}" r="{r}" fill="#000" opacity=".22"/>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#g)"/>')

DEFS = '<defs><radialGradient id="g" cx=".36" cy=".3" r=".8"><stop offset="0" stop-color="#fff"/><stop offset=".6" stop-color="#f4f2ec"/><stop offset="1" stop-color="#bdbbb4"/></radialGradient></defs>'

def mesa(fundo, linha, traj, cor_traj, bx, by):
    """Mesa vista de cima: linhas de campo, rede ao meio e a trajetória da bola a atravessar o slide."""
    return f'''<div style="position:absolute;inset:0;background:{fundo}"></div>
<svg style="position:absolute;inset:0;z-index:1" width="1080" height="1080">{DEFS}
<path d="M0 34H1080M0 1046H1080M0 540H1080" stroke="{linha}" stroke-width="7" fill="none" opacity=".9"/>
<path d="{traj}" stroke="{cor_traj}" stroke-width="7" stroke-dasharray="2 24" stroke-linecap="round" fill="none"/>
{bola(bx, by)}</svg>'''

def jogada(n, fundo, linha, fg, acento, quem, fala, passa, traj, bx, by, em_cima):
    pos = "top:112px" if em_cima else "top:610px"
    pos2 = "bottom:112px" if em_cima else "top:112px"
    logo = '#fff' if fg == '#fff' else '#0a0a0a'
    return f"""<div class="post" style="color:{fg}">
{mesa(fundo, linha, traj, acento, bx, by)}
<div style="position:absolute;z-index:3;left:72px;right:72px;{pos}">
 <span style="font-family:'JB';font-weight:700;font-size:25px;background:{fg};color:{fundo};padding:8px 18px">{quem}</span>
 <div style="margin-top:22px;font-weight:900;font-size:74px;line-height:1.2;letter-spacing:-2.5px">{fala}</div>
</div>
<div style="position:absolute;z-index:3;left:72px;{pos2};font-family:'JB';font-weight:700;font-size:26px">{n} / 6</div>
<div style="position:absolute;z-index:3;right:72px;{pos2}">{logo_html(logo)}</div>
</div>"""

P31_1 = f"""<div class="post" style="color:#fff">
<div style="position:absolute;inset:0;filter:none">{foto_bg(recorte(F/'post-31'/'08.jpg', (0, .03, .93, .96)), 'base')}</div>
<div class="top" style="z-index:3"><span class="tag" style="font-size:22px;background:#0a0a0a;padding:8px 16px">Consultoria IT</span>{logo_html('#fff')}</div>
<div style="position:absolute;z-index:3;left:72px;right:60px;bottom:168px;font-weight:900;letter-spacing:-3.5px;line-height:1">
 <div style="font-size:62px;letter-spacing:-2px;margin-bottom:18px">O e-mail da empresa parou.</div>
 <div style="font-size:108px;color:{SKY}">Começou o pingue-pongue.</div></div>
<div style="position:absolute;z-index:3;left:72px;right:72px;bottom:72px;display:flex;justify-content:space-between;font-family:'JB';font-weight:700;font-size:24px"><span>1 / 6</span><span>DESLIZA PARA VER A JOGADA →</span></div>
</div>"""

P31_2 = jogada(2, BLUE, '#fff', '#fff', '#fff', 'QUEM FEZ O SITE',
    'Do nosso lado está tudo bem. Fale com o <span style="background:#0a0a0a;padding:0 14px">alojamento.</span>', '',
    'M0 610 Q330 600 560 800 Q800 480 1080 500', 560, 800, True)
P31_3 = jogada(3, NAVY, SKY, '#fff', SKY, 'O ALOJAMENTO',
    f'O servidor está a funcionar. Deve ser dos <span style="background:{SKY};color:#0a0a0a;padding:0 14px">computadores.</span>', '',
    'M0 500 Q240 250 540 300 Q820 340 1080 500', 540, 300, False)
P31_4 = jogada(4, SKY, '#fff', '#0a0a0a', '#0a0a0a', 'QUEM TRATA DOS COMPUTADORES',
    'Não mexemos em nada. Fale com quem<br><span style="background:#0a0a0a;color:#fff;padding:0 14px;white-space:nowrap">fez o site.</span>', '',
    'M0 500 Q300 540 520 780 Q800 600 1080 690', 520, 780, True)

def linha(t, r):
    return (f'<div style="display:flex;justify-content:space-between;align-items:center;padding:22px 34px;border-bottom:2px solid rgba(255,255,255,.16)">'
            f'<span style="font-weight:700;font-size:33px">{t}</span><span style="font-family:\'JB\';font-weight:700;font-size:50px;line-height:1">{r}</span></div>')
P31_5 = f"""<div class="post" style="background:{PAPER};color:#0a0a0a">
<div class="grain" style="background-image:url(&quot;{CRUMPLE}&quot;);opacity:.4"></div>
<div class="top"><span style="font-family:'JB';font-weight:700;font-size:26px">5 / 6</span>{logo_html('#0a0a0a')}</div>
<div style="position:relative;z-index:3;margin-top:52px;background:#0a0a0a;color:#fff;border-radius:18px;overflow:hidden">
 <div style="display:flex;justify-content:space-between;padding:20px 34px;background:{BLUE};font-family:'JB';font-weight:700;font-size:23px;letter-spacing:1px"><span>MARCADOR</span><span>PROBLEMAS RESOLVIDOS</span></div>
 {linha('Quem fez o site','0')}{linha('O alojamento','0')}{linha('Quem trata dos computadores','0')}
</div>
<div style="position:absolute;z-index:3;left:72px;right:72px;bottom:76px">
 <div style="font-weight:900;font-size:84px;line-height:1.02;letter-spacing:-3px">E a bola volta<br>sempre <span style="color:{BLUE}">para ti.</span></div>
 <div style="margin-top:28px;font-weight:700;font-size:33px;line-height:1.35">Cada um responde pela sua parte.<br>Ninguém responde pelo problema.</div></div>
</div>"""

P31_6 = f"""<div class="post" style="color:#fff">
{foto_bg(recorte(F/'post-31-b'/'06.jpg', (0, .28, .72, 1)), 'navy')}
<div class="top"><span style="font-family:'JB';font-weight:700;font-size:26px">6 / 6</span>{logo_html('#fff')}</div>
<div style="position:absolute;z-index:3;left:72px;right:72px;top:215px">
 <div style="font-weight:900;font-size:106px;line-height:1;letter-spacing:-4px">Um só<br>responsável<br><span style="color:{SKY}">pelo jogo todo.</span></div>
 <div style="margin-top:42px;font-weight:700;font-size:35px;line-height:1.4;width:880px">Na consultoria IT, coordenamos os teus projetos e fornecedores, do diagnóstico ao acompanhamento contínuo.</div></div>
<div class="foot"><div class="cta"><div class="btn" style="background:{SKY}">{arrow('#0a0a0a')}</div>
 <div><b>Pede a tua proposta gratuita</b><span>mldev.pt/contactos</span></div></div>
 <div class="tel" style="font-size:23px"><small style="font-size:18px;opacity:1;margin:0 0 4px">WhatsApp</small>+351 925 940 539</div></div>
</div>"""

# ---------- 32 · F14 Situação do dia a dia · resposta automática de férias ----------
def campo(a, b):
    return (f'<div style="display:flex;justify-content:space-between;align-items:baseline;padding:15px 0;border-top:2px solid #e3e6ee">'
            f'<span style="font-weight:700;font-size:30px">{a}</span><span style="font-weight:900;font-size:34px;color:{BLUE}">{b}</span></div>')
P32 = f"""<div class="post" style="color:#fff">
{foto_bg(F/'post-32'/'05.jpg', 'escuro')}
<div style="position:absolute;z-index:3;left:72px;right:72px;top:70px;font-weight:900;font-size:86px;line-height:1.04;letter-spacing:-3.5px;white-space:nowrap">Estás de férias.<br><span style="color:{SKY}">O telefone não sabe.</span></div>
<div style="position:absolute;z-index:3;right:0;top:318px;width:640px;background:#fff;color:#0a0a0a;border-radius:18px 0 0 18px;box-shadow:0 30px 70px rgba(0,0,0,.5);overflow:hidden">
 <div style="background:{NAVY};color:#fff;padding:18px 34px;font-family:'JB';font-weight:700;font-size:22px">Resposta automática</div>
 <div style="padding:26px 72px 20px 34px">
  <div style="font-size:29px;font-weight:700;line-height:1.35;margin-bottom:20px">Estou de férias. Para assuntos urgentes, contactar:</div>
  {campo('Preços', 'eu')}{campo('Encomendas', 'eu')}{campo('Stock', 'eu')}{campo('Aquela password', 'eu')}
 </div>
</div>
<div style="position:absolute;z-index:3;left:72px;right:72px;bottom:64px;display:flex;justify-content:space-between;align-items:flex-end">
 <div style="font-weight:800;font-size:34px;line-height:1.3;width:800px">Com a informação num só sistema, a equipa encontra a resposta sem te ligar.<div style="color:{SKY};margin-top:12px;font-size:28px">O que te vão perguntar nestas férias? Comenta.</div></div>{logo_html('#fff')}</div>
</div>"""

# ---------- 33 · F12 Frase da marca · Natal ----------
def risco(t):
    return (f'<div style="position:relative;display:table;color:rgba(255,255,255,.62)">{t}'
            f'<i style="position:absolute;left:-14px;right:-14px;top:52%;height:13px;background:#0a0a0a;transform:rotate(-1.6deg)"></i></div>')
P33 = f"""<div class="post" style="background:{BLUE};color:#fff">
<div class="grain" style="background-image:url(&quot;{GRAIN}&quot;)"></div>
<div style="position:absolute;z-index:3;left:72px;top:72px;font-weight:900;font-size:112px;line-height:1.1;letter-spacing:-5px">
 {risco('Reuniões.')}{risco('Faturas.')}{risco('Excel.')}</div>
<div style="position:absolute;z-index:3;left:58px;top:455px;font-weight:900;font-size:296px;line-height:1;letter-spacing:-17px;white-space:nowrap">Natal.</div>
<div style="position:absolute;z-index:3;left:72px;right:72px;bottom:72px;display:flex;justify-content:space-between;align-items:flex-end">
 <div><div style="font-weight:800;font-size:38px;line-height:1.3">Hoje, o trabalho pode esperar.<br>Boas Festas da equipa MLDEV.</div>
 <div style="margin-top:24px;font-family:'JB';font-weight:700;font-size:22px">Além do código. Construído com propósito.</div></div>{logo_html('#fff')}</div>
</div>"""

if __name__ == "__main__":
    render({**{f"post-31-pingue-pongue-{i}": p for i, p in enumerate([P31_1, P31_2, P31_3, P31_4, P31_5, P31_6], 1)},
            "post-32-ferias-resposta-automatica": P32, "post-33-natal": P33}, OUT)
