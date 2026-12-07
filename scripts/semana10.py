"""Semana 10 (07 a 11/12/2026): F2 Carrossel (CRM, vendas perdidas) · F1 Objeto herói (site lento no telemóvel) · F6 Sondagem (roadmap digital para 2027).
Uso: python3 scripts/semana10.py
"""
import sys, pathlib, os
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from kit import *

REPO = pathlib.Path(__file__).resolve().parent.parent
OUT = REPO / "imagens" / "semana-10"
F = pathlib.Path(os.environ.get("MLDEV_FOTOS", REPO / "fotos" / "candidatas"))  # fotos apagadas do repo depois de usadas
SKY, BLUE, NAVY, PAPER = "#4EC2F9", "#103CE7", "#172041", "#ECECE8"

# ---------- 25 · F2 Carrossel 5 slides · CRM / módulo comercial ----------
S1 = f"""<div class="post" style="color:#fff">
{foto_bg(F/'post-25'/'01.jpg', 'lateral', pos='70% center', blur=3)}
<div class="top"><span class="tag" style="color:{SKY}">Vendas e CRM</span><span class="tag" style="color:#cfd3dc">1 / 5</span></div>
<div style="position:absolute;z-index:3;left:72px;width:640px;top:250px">
 <div style="font-weight:900;font-size:84px;line-height:1.0;letter-spacing:-3px">O orçamento foi enviado.</div>
 <div style="font-weight:900;font-size:84px;line-height:1.0;letter-spacing:-3px;color:{SKY};margin-top:26px">E depois, ninguém ligou.</div>
 <div style="font-size:32px;font-weight:700;line-height:1.35;margin-top:44px;color:#e4e7ee">Vê onde as vendas se perdem numa PME, sem ninguém dar por isso.</div>
</div>
<div style="position:absolute;z-index:3;left:72px;bottom:64px;display:flex;align-items:center;gap:18px;font-family:'JB';font-weight:700;font-size:22px;letter-spacing:2px">
 DESLIZA <svg width="44" height="24" viewBox="0 0 44 24" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M2 12h38M30 3l10 9-10 9"/></svg></div>
<div style="position:absolute;z-index:3;right:72px;bottom:58px">{logo_html('#fff')}</div>
</div>"""

def nota(n, onde, situacao, sub, bg, fg, acc, logo, note_bg, rot, extra=""):
    return f"""<div class="post" style="background:{bg};color:{fg}">
{extra}
<div class="top"><span class="tag" style="color:{acc}">Onde se perde a venda: {onde}</span><span class="tag" style="opacity:.7">{n} / 5</span></div>
<div style="position:absolute;z-index:3;left:150px;top:250px;width:780px;padding:56px 60px 64px;background:{note_bg};color:#0a0a0a;transform:rotate({rot}deg);box-shadow:0 30px 60px rgba(0,0,0,.28)">
 <div style="position:absolute;left:50%;top:-22px;width:170px;height:44px;margin-left:-85px;background:rgba(255,255,255,.55);transform:rotate({-rot*2}deg)"></div>
 <div style="font-family:'JB';font-weight:700;font-size:22px;letter-spacing:2px;opacity:.6">NOTA</div>
 <div style="font-weight:900;font-size:58px;line-height:1.1;letter-spacing:-2px;margin-top:20px">{situacao}</div>
</div>
<div style="position:absolute;z-index:3;left:72px;right:180px;bottom:76px">
 <div style="font-size:34px;font-weight:800;line-height:1.3">{sub}</div>
</div>
<div style="position:absolute;z-index:3;right:72px;bottom:70px">{logo}</div>
</div>"""

S2 = nota(2, "o contacto", "“O número do cliente? Só o vendedor é que tem.”",
          "Se o vendedor sai, os clientes vão com ele.", PAPER, "#0a0a0a", BLUE, logo_html('#000'), "#FFE36B", -3,
          f'<div class="grain" style="background-image:url(&quot;{CRUMPLE}&quot;);opacity:.55"></div>')
S3 = nota(3, "o histórico", "“Alguém sabe que desconto prometemos a este cliente?”",
          "A conversa está perdida algures numa caixa de e-mail.", NAVY, "#fff", SKY, logo_html('#fff'), "#9FE0FF", 2.5,
          f'<div class="grain" style="background-image:url(&quot;{GRAIN}&quot;);opacity:.6"></div>')
S4 = nota(4, "o seguimento", "“Ligar ao cliente do orçamento de março.”",
          "A nota ficou na secretária. O cliente fechou com o concorrente.", BLUE, "#fff", "#fff", logo_html('#fff'), "#FFB8D2", -2,
          f'<div class="grain" style="background-image:url(&quot;{GRAIN}&quot;);opacity:.6"></div>')

S5 = f"""<div class="post" style="color:#fff">
{foto_bg(F/'post-25-b'/'06.jpg', 'base', pos='center', blur=3)}
<div class="top"><span class="tag" style="color:{SKY}">A solução</span><span class="tag" style="color:#cfd3dc">5 / 5</span></div>
<div style="position:absolute;z-index:3;left:72px;right:72px;top:430px">
 <div style="font-weight:900;font-size:76px;line-height:1.02;letter-spacing:-3px">Todos os clientes<br><span style="color:{SKY}">num só sítio.</span></div>
 <div style="font-size:30px;font-weight:600;line-height:1.4;margin-top:30px;color:#e4e7ee">Contactos, orçamentos e histórico de cada cliente num CRM feito para a tua empresa, com um painel que mostra o que está por fechar. No escritório ou no telemóvel.</div>
</div>
{footer('#fff', SKY, '#0a0a0a')}
</div>"""

# ---------- 26 · F1 Objeto herói · websites (velocidade e mobile-first) ----------
PHONE = f"""<div style="position:absolute;z-index:3;right:86px;top:96px;width:360px;height:720px;border-radius:56px;background:#0a0a0a;padding:16px;transform:rotate(6deg);box-shadow:0 40px 80px rgba(0,0,0,.55)">
 <div style="width:100%;height:100%;border-radius:42px;background:#f4f5f8;overflow:hidden;position:relative">
  <div style="height:44px;display:flex;justify-content:center;align-items:center"><div style="width:110px;height:26px;border-radius:14px;background:#0a0a0a"></div></div>
  <div style="margin:8px 16px;height:46px;border-radius:14px;background:#e2e5ec;display:flex;align-items:center;padding:0 16px;font-family:'JB';font-size:17px;color:#5b6070">a-tua-empresa.pt</div>
  <div style="margin:0 16px;height:6px;border-radius:3px;background:#dde1ea"><div style="width:22%;height:6px;border-radius:3px;background:{BLUE}"></div></div>
  <div style="margin:26px 16px 0;height:150px;border-radius:16px;background:#e6e9ef"></div>
  <div style="margin:18px 16px 0;height:22px;width:70%;border-radius:8px;background:#e6e9ef"></div>
  <div style="margin:12px 16px 0;height:22px;width:85%;border-radius:8px;background:#e6e9ef"></div>
  <div style="margin:12px 16px 0;height:22px;width:55%;border-radius:8px;background:#e6e9ef"></div>
  <div style="position:absolute;left:0;right:0;top:390px;display:flex;flex-direction:column;align-items:center;gap:16px">
   <svg width="84" height="84" viewBox="0 0 50 50"><circle cx="25" cy="25" r="20" fill="none" stroke="#d3d8e2" stroke-width="5"/><path d="M25 5a20 20 0 0 1 20 20" fill="none" stroke="{BLUE}" stroke-width="5" stroke-linecap="round"/></svg>
   <div style="font-family:'JB';font-weight:700;font-size:19px;color:#5b6070;letter-spacing:1px">A carregar...</div>
  </div>
 </div>
</div>"""

P26 = f"""<div class="post" style="color:#fff">
{foto_bg(F/'post-26'/'03.jpg', 'navy', pos='30% center', blur=2)}
<div style="position:absolute;z-index:3;left:72px;top:64px">{logo_html('#fff')}</div>
{PHONE}
<div style="position:absolute;z-index:3;left:72px;width:560px;bottom:250px">
 <div style="font-weight:900;font-size:84px;line-height:.95;letter-spacing:-3px;text-transform:uppercase">Ainda a<br>carregar.</div>
</div>
<div style="position:absolute;z-index:3;left:72px;right:72px;bottom:64px">
 <div style="font-size:38px;font-weight:800;line-height:1.25">O cliente já está no site <span style="color:{SKY}">do concorrente.</span></div>
 <div style="font-size:26px;font-weight:600;line-height:1.4;margin-top:16px;color:#cfd6e6">Sites rápidos, pensados primeiro para o telemóvel. <span style="font-family:'JB';font-weight:500;font-size:22px;color:#9fb0d8;margin-left:10px">mldev.pt</span></div>
</div>
</div>"""

# ---------- 27 · F6 Sondagem 2×2 · consultoria IT (roadmap digital para 2027) ----------
def opc(letra, texto, last=False):
    bd = "" if last else "border-bottom:3px solid #0a0a0a;"
    return f"""<div style="display:flex;align-items:center;gap:30px;padding:14px 0;{bd}">
 <div style="flex:none;width:74px;height:74px;border-radius:50%;border:4px solid {BLUE};color:{BLUE};display:flex;align-items:center;justify-content:center;font-weight:900;font-size:36px">{letra}</div>
 <div style="font-weight:800;font-size:33px;line-height:1.15;letter-spacing:-1px;white-space:nowrap">{texto}</div></div>"""

P27 = f"""<div class="post" style="background:{PAPER};color:#0a0a0a">
<div class="grain" style="background-image:url(&quot;{CRUMPLE}&quot;);opacity:.55"></div>
<div style="position:absolute;z-index:2;left:46px;top:-30px;font-weight:900;font-size:300px;letter-spacing:-18px;line-height:1;color:transparent;-webkit-text-stroke:4px {BLUE};opacity:.9">2027</div>
<div style="position:absolute;z-index:3;left:72px;right:72px;top:262px">
 <div style="font-family:'JB';font-weight:700;font-size:22px;letter-spacing:2px;color:{BLUE}">COMEÇA DAQUI A 3 SEMANAS</div>
 <div style="font-weight:900;font-size:50px;line-height:1.08;letter-spacing:-2px;margin-top:14px">Se só pudesses resolver uma coisa na tua empresa, qual era?</div>
</div>
<div style="position:absolute;z-index:3;left:72px;right:72px;top:440px;border-top:3px solid #0a0a0a">
 {opc("A", "Encomendas e faturas em papel e Excel")}
 {opc("B", "Stock que nunca bate certo com o armazém")}
 {opc("C", "Um site que não traz contactos")}
 {opc("D", "Clientes à espera de resposta", True)}
</div>
<div style="position:absolute;z-index:3;left:72px;right:72px;bottom:52px;display:flex;justify-content:space-between;align-items:center">
 <div style="background:{BLUE};color:#fff;font-weight:900;font-size:30px;padding:16px 28px;border-radius:40px">Responde com a letra nos comentários</div>
 {logo_html('#000')}
</div>
</div>"""

if __name__ == "__main__":
    render({
        "post-25-vendas-perdidas-1": S1, "post-25-vendas-perdidas-2": S2, "post-25-vendas-perdidas-3": S3,
        "post-25-vendas-perdidas-4": S4, "post-25-vendas-perdidas-5": S5,
        "post-26-site-lento": P26,
        "post-27-sondagem-2027": P27,
    }, OUT)
