"""Restr, semana-02 (15 e 17/12/2026).
post-03 R2 Faixa dividida: a mesa quer saber quanto vai a conta, mas ainda vem a sobremesa; solução: Pré-conta
        (imprimir sem fechar) no menu da mesa. Faixa bordô com CONTA na vertical, lado creme, bolo a sair pelo canto, CTA completo.
post-04 R5 Conversa sala/bar: "A imperial da Mesa 1 já saiu?"; solução: ecrã das Bebidas, por mesa e com o tempo à vista.
        Fundo escuro com foto de bar desfocada, só logótipo e site.
Fotos: candidatas restr-post-03/04.jpg e restr-post-04/05.jpg (apagadas do repo depois de usadas; ver fotos_usadas.json).
"""
import os, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from kit_restr import *
from PIL import Image

F = pathlib.Path(os.environ.get("RESTR_FOTOS", REPO / "fotos" / "candidatas"))
TMP = pathlib.Path(os.environ.get("RESTR_TMP", "/tmp/restr-semana02")); TMP.mkdir(parents=True, exist_ok=True)
OUT = RESTR / "imagens" / "semana-02"

# Recortes das fotografias (o bolo sem os guardanapos com marca)
bolo = TMP / "bolo.jpg"
Image.open(F / "restr-post-03" / "04.jpg").convert("RGB").crop((790, 450, 1400, 1020)).save(bolo, quality=94)
bar = TMP / "bar.jpg"
Image.open(F / "restr-post-04" / "05.jpg").convert("RGB").save(bar, quality=92)

L = C["laranja"]; B = C["bordo"]; CR = C["creme"]; K = C["tinta"]

# post-03: R2 Faixa dividida, bordô + creme
p3 = f"""<div class="post" style="background:{CR};padding:0">
  <div style="position:absolute;left:0;top:0;bottom:0;width:300px;background:{B};z-index:1"></div>
  <div style="position:absolute;left:70px;top:170px;z-index:2;writing-mode:vertical-rl;transform:rotate(180deg);
       font-weight:900;font-size:205px;line-height:1;letter-spacing:6px;color:rgba(255,244,236,.14)">CONTA</div>
  <div style="position:absolute;left:60px;top:56px;z-index:3">{simbolo("creme", 74)}</div>
  <div style="position:absolute;right:64px;top:58px;z-index:3">{logo("bordo", 52)}</div>
  <div style="position:absolute;left:360px;top:150px;width:660px;z-index:3">
    <div style="font-weight:400;font-size:36px;line-height:1.2;color:#8a7a70;letter-spacing:-1px">Querem saber quanto vai a conta,<br>mas ainda vem a sobremesa?</div>
    <h1 style="margin-top:18px;font-size:76px;color:{B}">Mostra o valor <em style="color:{C['laranja_escuro']}">sem fechar</em> a mesa.</h1>
  </div>
  <div style="position:absolute;left:100px;top:545px;z-index:4">{tablet("menu-mesa", 560, -4, recorte=(244, 0, 852, 360))}</div>
  <div style="position:absolute;right:-170px;top:490px;width:440px;height:440px;border-radius:50%;overflow:hidden;z-index:2;
       box-shadow:0 30px 60px rgba(85,0,0,.35);background:url({foto_uri(bolo, 900)}) 40% 45%/cover"></div>
  <div style="position:absolute;left:44px;bottom:50px;z-index:3;color:{CR};line-height:1.3">
    <div style="font-weight:600;font-size:20px">+351 231 109 068</div>
    <div style="font-weight:400;font-size:13px;opacity:.85">chamada para a rede fixa nacional</div></div>
  <div style="position:absolute;left:360px;bottom:56px;z-index:3;display:flex;align-items:center;gap:30px">
    {cta_pill(B, CR, B)}
    <div style="font-weight:700;font-size:24px;color:{B}">restr.mldev.pt</div></div>
</div>"""

# post-04: R5 Conversa sala/bar, fundo escuro com foto
def bolha(quem, texto, fundo, cor, lado):
    raio = "34px 34px 34px 8px" if lado == "esq" else "34px 34px 8px 34px"
    al = "flex-start" if lado == "esq" else "flex-end"
    return (f'<div style="display:flex;flex-direction:column;align-items:{al}">'
            f'<div style="font-weight:600;font-size:19px;letter-spacing:2px;text-transform:uppercase;color:{C["cinza"]};margin:0 14px 8px">{quem}</div>'
            f'<div style="background:{fundo};color:{cor};border-radius:{raio};padding:22px 34px;font-weight:600;font-size:36px;line-height:1.2;max-width:820px;'
            f'box-shadow:0 18px 40px rgba(0,0,0,.35)">{texto}</div></div>')

p4 = f"""<div class="post" style="background:{C['escuro']}">
  {foto_bg(bar, "escuro", "center", blur=6)}
  <div class="z" style="display:flex;justify-content:space-between;align-items:center">{logo("creme", 52)}{site(C['creme'])}</div>
  <div class="z" style="margin-top:60px;display:flex;flex-direction:column;gap:26px">
    {bolha("Sala", "A imperial da Mesa 1 já saiu?", CR, K, "esq")}
    {bolha("Bar", "Qual imperial? Não vi talão nenhum.", L, K, "dir")}
  </div>
  <h1 style="margin-top:70px;font-size:96px;color:{C['texto']};letter-spacing:-3px">O bar <em style="color:{C['laranja2']}">já sabe.</em></h1>
  <div class="z" style="margin-top:16px;font-size:29px;font-weight:500;color:{C['texto']};line-height:1.35;width:900px">
    Cada pedido chega ao ecrã das <b style="font-weight:700;color:{C['laranja2']}">Bebidas</b>, por mesa e com o tempo à vista.</div>
  <div style="position:absolute;left:72px;right:72px;bottom:64px;z-index:3">{tablet("bebidas", 900, 0, recorte=(0, 0, 1340, 250))}</div>
</div>"""

if __name__ == "__main__":
    render({"post-03-preconta-sem-fechar": p3, "post-04-bebidas-bar": p4}, OUT)
