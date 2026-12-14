"""Festr, semana-02 (qua 16/12/2026 e sáb 19/12/2026, 10:30 Lisboa).
post-03: FS2 Pormenor do ecrã, fundo claro, reimpressões e registo de impressões (captura real: impressoras).
post-04: FS6 Passos numerados, fotografia de feira à noite (lateral), a rede falha no recinto: offline, alertas,
         sincronização automática e sincronização manual. CTA completo.
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from kit_festr import *

OUT = FESTR / "imagens" / "semana-02"


def marca_ecra(texto, tema="claro"):
    """Pequena legenda por cima de um recorte de ecrã real."""
    cor = C["cinza"] if tema == "claro" else "#C9C9E0"
    return (f'<div style="font-weight:700;font-size:19px;letter-spacing:2.5px;text-transform:uppercase;color:{cor}">{texto}</div>')


post03 = f"""
<div class="post">
  {fundo("claro")}
  {topo("claro")}
  <div class="z" style="margin-top:70px">{etiqueta("Bar, sábado à noite")}</div>
  <h1 style="font-size:82px;margin-top:24px;max-width:940px">O papel acabou a meio da senha?<br><b>Reimprime-se.</b></h1>
  <div class="z sub" style="margin-top:28px;font-size:29px;color:{C["cinza"]};max-width:900px">
    Troca-se o rolo e a senha volta a sair na impressora térmica Bluetooth.
    <span style="color:{C["tinta"]};font-weight:700">Cada reimpressão fica no registo de impressões.</span>
  </div>
  <div class="z" style="position:absolute;left:72px;top:634px">{marca_ecra("Pormenor do ecrã Impressoras")}</div>
  {ecra("impressoras", 560, rot=0, recorte=(18, 14, 640, 100), css="left:72px;top:680px", raio=18)}
  {ecra("impressoras", 1180, rot=-3, recorte=(20, 472, 1300, 170), css="left:60px;top:782px", raio=22)}
  {rodape("claro")}
</div>
"""


def passo(n, texto, destaque=False):
    bg = "rgba(108,99,255,.92)" if destaque else "rgba(255,255,255,.10)"
    borda = "rgba(255,255,255,.0)" if destaque else "rgba(255,255,255,.18)"
    num_bg = "#FFFFFF" if destaque else C["roxo"]
    num_fg = C["roxo"] if destaque else "#FFFFFF"
    return (f'<div style="display:flex;align-items:center;gap:22px;background:{bg};border:1.5px solid {borda};border-radius:22px;'
            f'padding:20px 26px">'
            f'<div style="width:52px;height:52px;border-radius:14px;background:{num_bg};color:{num_fg};font-weight:800;font-size:26px;'
            f'display:flex;align-items:center;justify-content:center;flex:none">{n}</div>'
            f'<div style="font-weight:600;font-size:26px;line-height:1.3;letter-spacing:-.3px;color:#fff">{texto}</div></div>')


foto = FESTR / "fotos" / "semana-02-post-04.jpg"
post04 = f"""
<div class="post" style="color:#fff">
  {foto_bg(foto, "lateral", pos="62% center")}
  <div style="position:absolute;left:0;right:0;bottom:0;height:260px;z-index:1;background:linear-gradient(180deg,rgba(21,21,42,0) 0%,rgba(21,21,42,.92) 70%)"></div>
  {topo("escuro", botao=False)}
  <div class="z" style="margin-top:60px">{etiqueta("Quando a rede falha", "escuro")}</div>
  <h1 style="font-size:66px;margin-top:20px;color:#fff;max-width:700px">A rede foi abaixo no recinto.<br><b style="color:#A8A3FF">A festa continua.</b></h1>
  <div class="z" style="display:flex;flex-direction:column;gap:14px;margin-top:40px;width:660px">
    {passo(1, "Continuem a vender: o Festr funciona 100% offline.")}
    {passo(2, "Os alertas mostram quando há sincronização pendente.")}
    {passo(3, "Quando a ligação volta, sincroniza automaticamente.")}
    {passo(4, "Precisam dos números já? Usem a sincronização manual.", True)}
  </div>
  {rodape("escuro", completo=True)}
</div>
"""

if __name__ == "__main__":
    render({"post-03-reimpressoes": post03, "post-04-rede-recinto": post04}, OUT)
