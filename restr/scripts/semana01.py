"""Restr, semana-01 (08 e 10/12/2026).
post-01 R1 Montra: apresenta o Restr (fundo laranja, tablet com o mapa de Sala, prato português a sair pela margem, CTA completo).
post-02 R10 Foto de ambiente: talões de papel entre a sala e a cozinha; solução: ecrã da Cozinha (fundo escuro com foto, só logótipo e site).
Fotos: candidatas restr-post-01/01.jpg e restr-post-02-b/04.jpg (apagadas do repo depois de usadas; ver fotos_usadas.json).
"""
import os, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from kit_restr import *
from PIL import Image

F = pathlib.Path(os.environ.get("RESTR_FOTOS", REPO / "fotos" / "candidatas"))
TMP = pathlib.Path(os.environ.get("RESTR_TMP", "/tmp/restr-semana01")); TMP.mkdir(parents=True, exist_ok=True)
OUT = RESTR / "imagens" / "semana-01"

# Recortes das fotografias
prato = TMP / "prato.jpg"
Image.open(F / "restr-post-01" / "01.jpg").convert("RGB").crop((0, 140, 1400, 1260)).resize((1000, 800)).save(prato, quality=92)
cozinha = TMP / "cozinha.jpg"
Image.open(F / "restr-post-02-b" / "04.jpg").convert("RGB").crop((0, 0, 920, 920)).save(cozinha, quality=92)

L = C["laranja"]; K = C["tinta"]

# post-01: R1 Montra, fundo laranja
p1 = f"""<div class="post" style="background:{L}">
  <div style="position:absolute;right:-230px;top:-150px;width:660px;height:660px;border-radius:50%;overflow:hidden;
       box-shadow:0 30px 70px rgba(80,20,0,.45);z-index:1;background:url({foto_uri(prato, 900)}) 55% 50%/cover"></div>
  <div class="z">{logo("preto", 58)}</div>
  <h1 style="margin-top:34px;font-size:78px;color:{K};width:600px">A tua sala.<br>A tua cozinha.<br>O teu <em style="color:{C['creme']}">controlo.</em></h1>
  <div class="z" style="margin-top:18px;font-size:27px;font-weight:500;color:{K};width:560px;line-height:1.3">
    Gestão de sala e pedidos para restaurantes, cafés e bares.</div>
  <div style="position:absolute;left:250px;top:500px;z-index:2">{tablet("sala", 640, -5)}</div>
  <div class="z" style="position:absolute;left:72px;right:72px;bottom:56px;display:flex;justify-content:space-between;align-items:flex-end">
    {cta_pill("transparent", K)}
    <div style="text-align:right;color:{K}"><div style="font-weight:700;font-size:26px">restr.mldev.pt</div>
      <div style="font-weight:600;font-size:20px;margin-top:4px">+351 231 109 068</div>
      <div style="font-weight:400;font-size:15px">chamada para a rede fixa nacional</div></div>
  </div>
</div>"""

# post-02: R10 Foto de ambiente, fundo escuro
p2 = f"""<div class="post" style="background:{C['escuro']}">
  {foto_bg(cozinha, "escuro", "center", blur=3)}
  <div class="z">{logo("creme", 54)}</div>
  <h1 style="margin-top:300px;font-size:96px;color:{C['texto']};width:900px;letter-spacing:-3px">Quantos talões se perdem num <em style="color:{C['laranja2']}">sábado?</em></h1>
  <div class="z" style="margin-top:34px;display:flex;align-items:center;gap:22px">
    <div style="width:8px;align-self:stretch;border-radius:4px;background:{L}"></div>
    <div style="font-size:31px;font-weight:500;color:{C['texto']};line-height:1.35;width:820px">
      Com o Restr, cada pedido chega ao ecrã da <b style="font-weight:700;color:{C['laranja2']}">Cozinha</b>, por mesa e com o tempo à vista.</div>
  </div>
  <div class="z" style="position:absolute;right:72px;bottom:60px">{site(C['creme'])}</div>
</div>"""

if __name__ == "__main__":
    render({"post-01-restr-apresentacao": p1, "post-02-taloes-cozinha": p2}, OUT)
