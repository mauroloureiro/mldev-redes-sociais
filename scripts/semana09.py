"""Semana 09 (30/11 a 04/12/2026): F3 Tipografia pura (consultoria, seleção de ferramentas) · F4 Mito vs Realidade (design personalizado) · F9 Conversa + interação (correção de bugs incluída no suporte).
Uso: python3 scripts/semana09.py
"""
import sys, pathlib, os
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from kit import *

REPO = pathlib.Path(__file__).resolve().parent.parent
OUT = REPO / "imagens" / "semana-09"
F = pathlib.Path(os.environ.get("MLDEV_FOTOS", REPO / "fotos" / "candidatas"))  # fotos apagadas do repo depois de usadas
SKY, BLUE, NAVY, PAPER = "#4EC2F9", "#103CE7", "#172041", "#ECECE8"

# ---------- 22 · F3 Tipografia pura · consultoria (seleção de ferramentas) ----------
P22 = f"""<div class="post" style="color:#fff;text-align:center">
{foto_bg(F/'post-22'/'02.jpg', 'escuro', blur=3)}
<div style="position:absolute;inset:0;z-index:2;background:radial-gradient(circle at 50% 46%,rgba(10,10,10,.55) 0%,rgba(10,10,10,.15) 70%)"></div>
<div style="position:absolute;z-index:3;left:0;right:0;top:64px"><span class="tag" style="color:#cfd6e6">Consultoria IT</span></div>
<div style="position:absolute;z-index:3;left:40px;right:40px;top:170px">
 <div style="font-weight:900;font-size:138px;line-height:1.02;letter-spacing:-6px">Comprado.</div>
 <div style="font-weight:900;font-size:138px;line-height:1.02;letter-spacing:-6px">Instalado.</div>
 <div style="font-weight:900;font-size:138px;line-height:1.02;letter-spacing:-6px;color:{SKY}">Esquecido.</div>
</div>
<div style="position:absolute;z-index:3;left:120px;right:120px;top:660px">
 <div style="width:90px;height:6px;background:{SKY};margin:0 auto 34px"></div>
 <div style="font-size:36px;font-weight:800;line-height:1.3">Já pagaste por um programa que a equipa nunca chegou a usar?</div>
 <div style="font-size:28px;font-weight:600;line-height:1.4;margin-top:18px;color:#d5dbea">Antes do próximo, descobre o que precisas mesmo.</div>
</div>
<div style="position:absolute;z-index:3;left:0;right:0;bottom:58px;display:flex;justify-content:center">{logo_html('#fff')}</div>
</div>"""

# ---------- 23 · F4 Mito vs Realidade · websites (design personalizado vs template) ----------
P23 = f"""<div class="post" style="padding:0;background:{PAPER}">
<div style="position:absolute;left:0;top:0;width:540px;height:1080px;overflow:hidden;color:#fff">
 {foto_bg(F/'post-23'/'01.jpg', 'azul', pos='60% center')}
 <div style="position:absolute;z-index:3;left:56px;top:64px"><span class="tag" style="color:#dfe6ff">Websites</span></div>
 <div style="position:absolute;z-index:3;left:56px;right:48px;top:330px">
  <div style="display:inline-block;font-family:'JB';font-weight:700;font-size:26px;letter-spacing:4px;background:#0a0a0a;color:#fff;padding:10px 18px">MITO</div>
  <div style="font-weight:900;font-size:62px;line-height:1.08;letter-spacing:-2px;margin-top:30px">“Um template serve.<br><span style="text-decoration:line-through;text-decoration-thickness:6px;text-decoration-color:{SKY}">Ninguém repara.</span>”</div>
 </div>
</div>
<div style="position:absolute;left:540px;top:0;width:540px;height:1080px;color:#0a0a0a">
 <div class="grain" style="background-image:url(&quot;{CRUMPLE}&quot;);opacity:.55"></div>
 <div style="position:absolute;z-index:3;left:56px;right:56px;top:330px">
  <div style="display:inline-block;font-family:'JB';font-weight:700;font-size:26px;letter-spacing:4px;background:{BLUE};color:#fff;padding:10px 18px">REALIDADE</div>
  <div style="font-weight:900;font-size:62px;line-height:1.08;letter-spacing:-2px;margin-top:30px">O cliente <span style="color:{BLUE}">repara.</span></div>
  <div style="font-size:29px;font-weight:600;line-height:1.4;margin-top:28px;color:#26262b">Se o teu site parece igual ao do concorrente, o que sobra para comparar é o preço.</div>
  <div style="font-size:24px;font-weight:700;line-height:1.4;margin-top:26px;color:{BLUE}">Design personalizado, pensado para quem te compra.</div>
 </div>
 <div style="position:absolute;z-index:3;right:56px;bottom:58px">{logo_html('#000')}</div>
 <div style="position:absolute;z-index:3;left:56px;bottom:70px;font-family:'JB';font-weight:500;font-size:20px;color:#55565c">mldev.pt</div>
</div>
</div>"""

# ---------- 24 · F9 Conversa + interação · suporte (correção de bugs incluída) ----------
CHAT_CSS = """<style>
.msg{max-width:660px;font-size:28px;font-weight:600;line-height:1.3;padding:18px 28px;border-radius:30px;box-shadow:0 12px 30px rgba(0,20,60,.16)}
.who{font-family:'JB';font-weight:700;font-size:16px;letter-spacing:2px;text-transform:uppercase;margin-bottom:6px;opacity:.65}
.me{align-self:flex-end;background:#0a0a0a;color:#fff;border-bottom-right-radius:8px}
.them{align-self:flex-start;background:#fff;color:#0a0a0a;border-bottom-left-radius:8px}
</style>"""
P24 = f"""{CHAT_CSS}<div class="post" style="background:{SKY};color:#0a0a0a">
<div class="grain" style="background-image:url(&quot;{GRAIN_DARK}&quot;);opacity:.35"></div>
<div class="top">{logo_html('#000')}<span class="tag" style="color:#0a2a55">Suporte e manutenção</span></div>
<h1 style="font-size:72px;text-transform:none;letter-spacing:-3px;line-height:1.02;margin-top:40px">Pagar para corrigir<br>o que <span style="color:#fff;background:#0a0a0a;padding:0 12px">já pagaste?</span></h1>
<div style="position:relative;z-index:3;display:flex;flex-direction:column;gap:16px;margin-top:38px">
 <div class="msg me"><div class="who">Tu</div>O programa deixou de gravar encomendas desde ontem.</div>
 <div class="msg them"><div class="who">Fornecedor</div>Isso fica fora do contrato. Enviamos orçamento para a correção.</div>
 <div class="msg me"><div class="who">Tu</div>Orçamento? Mas o erro é do programa.</div>
</div>
<div style="position:absolute;z-index:3;left:72px;right:72px;bottom:172px;font-size:27px;font-weight:700;line-height:1.35">No nosso suporte, a correção de bugs está incluída. <span style="font-weight:900">Já te aconteceu? Comenta “já”.</span></div>
<div style="position:absolute;z-index:3;left:72px;right:72px;bottom:150px;height:2px;background:rgba(10,10,10,.25)"></div>
{footer('#0a0a0a', '#0a0a0a', SKY)}
</div>"""

if __name__ == "__main__":
    render({
        "post-22-ferramentas-tipografia": P22,
        "post-23-template-mito-realidade": P23,
        "post-24-bugs-conversa": P24,
    }, OUT)
