"""Semana 11 (14 a 18/12/2026): F8 Glossário (fecho do mês, relatórios automáticos) · F5 Antes/Depois (encomendas dispersas, app de encomendas) · F7 Checklist + interação (manutenção do site).
Uso: python3 scripts/semana11.py
"""
import sys, pathlib, os
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from kit import *

REPO = pathlib.Path(__file__).resolve().parent.parent
OUT = REPO / "imagens" / "semana-11"
F = pathlib.Path(os.environ.get("MLDEV_FOTOS", REPO / "fotos" / "candidatas"))  # fotos apagadas do repo depois de usadas
SKY, BLUE, NAVY, PAPER = "#4EC2F9", "#103CE7", "#172041", "#ECECE8"

# ---------- 28 · F8 Glossário · fecho do mês (relatórios PDF/Excel) · foto "azul" ----------
P28 = f"""<div class="post" style="color:#fff">
{foto_bg(F/'post-28'/'06.jpg', 'azul', blur=2)}
<div class="top"><span class="tag" style="color:#fff">Dicionário das PME</span>{logo_html('#fff')}</div>
<div style="position:absolute;z-index:3;left:84px;top:180px;width:880px;padding:54px 60px 50px;background:{PAPER};color:#0a0a0a;transform:rotate(-1.4deg);box-shadow:0 34px 70px rgba(0,0,0,.35)">
 <div class="grain" style="background-image:url(&quot;{CRUMPLE}&quot;);opacity:.35;z-index:0"></div>
 <div style="position:relative;z-index:2">
  <div style="font-weight:900;font-size:104px;line-height:1;letter-spacing:-4px">fe·cho do mês</div>
  <div style="font-family:'JB';font-weight:700;font-size:22px;color:{BLUE};margin-top:18px;letter-spacing:1px">nome masculino &nbsp;·&nbsp; uso corrente nas PME</div>
  <div style="display:flex;gap:18px;margin-top:34px;font-size:29px;font-weight:600;line-height:1.38">
   <b style="font-weight:900;color:{BLUE}">1.</b><span>Os dias em que alguém junta folhas de Excel, faturas e notas soltas para saber quanto a empresa vendeu.</span></div>
  <div style="display:flex;gap:18px;margin-top:18px;font-size:29px;font-weight:600;line-height:1.38">
   <b style="font-weight:900;color:{BLUE}">2.</b><span>Período em que essa pessoa não pode ser interrompida.</span></div>
  <div style="margin-top:30px;padding-left:22px;border-left:5px solid {BLUE};font-size:28px;font-weight:500;font-style:italic;line-height:1.35;color:#333">“Agora não posso, estou no fecho do mês.”</div>
  <div style="margin-top:30px;font-family:'JB';font-weight:700;font-size:23px">VER TAMBÉM: <span style="background:{BLUE};color:#fff;padding:2px 12px">relatório automático</span></div>
 </div>
</div>
<div style="position:absolute;z-index:3;left:72px;right:72px;bottom:62px;font-size:31px;font-weight:800;line-height:1.3">Num software de gestão à medida, o relatório do mês sai em PDF ou Excel com um clique.</div>
</div>"""

# ---------- 29 · F5 Antes/Depois (cima/baixo) · app de encomendas ligada ao sistema ----------
def chip(txt, top, right, rot):
    return (f'<div style="position:absolute;z-index:3;top:{top}px;right:{right}px;transform:rotate({rot}deg);background:rgba(255,255,255,.94);color:#0a0a0a;'
            f'font-family:\'JB\';font-weight:700;font-size:19px;padding:12px 18px;box-shadow:0 12px 26px rgba(0,0,0,.35)">{txt}</div>')

def pedido(n, estado, cor):
    return (f'<div style="display:flex;justify-content:space-between;align-items:center;padding:17px 0;border-bottom:2px solid #e6e9f2">'
            f'<span style="font-family:\'JB\';font-weight:700;font-size:20px">Encomenda {n}</span>'
            f'<span style="font-weight:800;font-size:18px;color:#fff;background:{cor};padding:6px 12px;border-radius:20px">{estado}</span></div>')

P29 = f"""<div class="post" style="padding:0;color:#fff">
<div style="position:absolute;left:0;top:0;width:1080px;height:580px;overflow:hidden">
 {foto_bg(F/'post-29-b'/'01.jpg', 'escuro', pos='center 40%')}
 <div style="position:absolute;z-index:3;left:72px;top:64px"><span style="font-family:'JB';font-weight:700;font-size:20px;letter-spacing:3px;background:#fff;color:#0a0a0a;padding:8px 16px">ANTES</span></div>
 <div style="position:absolute;z-index:3;left:72px;top:140px;width:560px;font-weight:900;font-size:56px;line-height:1.04;letter-spacing:-2px">Uma encomenda por mensagem. Outra por telefone. Outra num <span style="color:{SKY}">post-it.</span></div>
 <div style="position:absolute;z-index:3;left:72px;top:410px;font-size:30px;font-weight:700;color:#e6e9f0">Qual delas ficou por enviar?</div>
 {chip('MENSAGEM 23:14 · “manda 3 caixas”', 120, 64, 3)}
 {chip('CHAMADA PERDIDA (2)', 232, 120, -4)}
 {chip('RE: RE: RE: encomenda', 338, 54, 2)}
</div>
<div style="position:absolute;left:0;top:580px;width:1080px;height:500px;background:{SKY};color:#0a0a0a">
 <div class="grain" style="background-image:url(&quot;{GRAIN_DARK}&quot;);opacity:.35"></div>
 <div style="position:absolute;z-index:3;left:72px;top:54px"><span style="font-family:'JB';font-weight:700;font-size:20px;letter-spacing:3px;background:#0a0a0a;color:#fff;padding:8px 16px">DEPOIS</span></div>
 <div style="position:absolute;z-index:3;left:72px;top:126px;width:520px;font-weight:900;font-size:46px;line-height:1.08;letter-spacing:-1.5px">O cliente encomenda e paga na tua app.</div>
 <div style="position:absolute;z-index:3;left:72px;top:262px;width:500px;font-size:26px;font-weight:600;line-height:1.38">Cada encomenda entra direta no teu sistema, com estado à vista de todos.</div>
 <div style="position:absolute;z-index:3;right:72px;top:70px;width:380px;background:#fff;border-radius:26px;padding:24px 28px 18px;box-shadow:0 26px 50px rgba(10,20,90,.28)">
  <div style="font-weight:900;font-size:22px;letter-spacing:-.5px;margin-bottom:4px">Hoje</div>
  {pedido('0142', 'Paga', BLUE)}{pedido('0143', 'A preparar', NAVY)}{pedido('0144', 'Enviada', '#0a0a0a')}
  <div style="font-family:'JB';font-weight:500;font-size:16px;color:#667;margin-top:14px">nada por responder</div>
 </div>
 <div style="position:absolute;z-index:3;left:72px;bottom:54px">{logo_html('#0a0a0a')}</div>
 <div style="position:absolute;z-index:3;right:72px;bottom:62px;font-family:'JB';font-weight:700;font-size:20px">mldev.pt</div>
</div>
</div>"""

# ---------- 30 · F7 Checklist + interação · manutenção e segurança do site · preto, CTA completo ----------
ITENS = [
    "Sabes quem tem as passwords do alojamento e do domínio.",
    "O cadeado de segurança (HTTPS) está ativo e válido.",
    "Há uma cópia de segurança automática todos os dias.",
    "O sistema e os plugins foram atualizados este ano.",
    "Se o site for abaixo, alguém dá conta antes do cliente.",
]
LISTA = "".join(
    f'<div style="display:flex;align-items:center;gap:26px;padding:22px 0;border-top:2px solid rgba(255,255,255,.14)">'
    f'<div style="flex:none;width:44px;height:44px;border:4px solid {SKY};border-radius:8px"></div>'
    f'<span style="font-size:28px;font-weight:700;line-height:1.25">{t}</span></div>' for t in ITENS)

P30 = f"""<div class="post" style="background:#0a0a0a;color:#fff">
<div class="grain" style="background-image:url(&quot;{GRAIN}&quot;)"></div>
<div class="top"><span class="tag" style="color:{SKY}">Websites · segurança e manutenção</span>{logo_html('#fff')}</div>
<div style="position:relative;z-index:3;margin-top:54px;font-weight:900;font-size:74px;line-height:1.02;letter-spacing:-2.5px">O site tem anos.<br><span style="color:{SKY}">Quem cuida dele?</span></div>
<div style="position:relative;z-index:3;margin-top:34px;width:880px">{LISTA}</div>
<div style="position:absolute;z-index:3;right:40px;top:560px;transform:rotate(90deg);transform-origin:right top;font-family:'JB';font-weight:700;font-size:19px;letter-spacing:3px;color:#8d93a3;white-space:nowrap">GUARDA ESTA LISTA</div>
<div style="position:absolute;z-index:3;left:72px;right:72px;bottom:170px;font-size:26px;font-weight:700;color:{SKY}">Quantos conseguiste marcar? Diz-nos nos comentários.</div>
{footer('#fff', BLUE, '#fff')}
</div>"""

if __name__ == "__main__":
    render({
        "post-28-fecho-do-mes-glossario": P28,
        "post-29-encomendas-antes-depois": P29,
        "post-30-site-checklist": P30,
    }, OUT)
