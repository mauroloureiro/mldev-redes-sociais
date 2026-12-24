"""Festr, semana-08 (qua 27/01/2027 e sáb 30/01/2027, 10:30 Lisboa).
post-15: FS5 Antes / Depois, fundo claro, cartolina do bar: acabaram as bifanas; alerta de stock abaixo do mínimo.
post-16: FS6 Passos numerados, fotografia de serpentinas e fundo roxo: baile de Carnaval como ensaio geral; captura vender-bilhetes.
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from kit_festr import *

OUT = FESTR / "imagens" / "semana-08"

risco = '<svg style="position:absolute;left:-14px;top:2px" width="330" height="84" viewBox="0 0 330 84" fill="none" stroke="#E5383B" stroke-width="13" stroke-linecap="round"><path d="M10 52 C90 34 220 44 318 26"/><path d="M22 66 C120 50 210 60 306 44"/></svg>'
item = lambda t, x="": f'<div style="position:relative;font-family:Marcador;font-size:58px;line-height:1.42;white-space:nowrap">{t}{x}</div>'
post15 = f"""
<div class="post">
  {fundo("claro")}
  {topo("claro", botao=False)}
  {papel('<div style="font-family:Marcador;font-size:70px;line-height:1;margin-bottom:26px;border-bottom:7px solid #1A1A2E;padding-bottom:18px">Hoje há</div>'
         + item("Bifanas", risco) + item("Caldo verde") + item("Febras") + item("Sardinhas")
         + '<div style="font-family:Marcador;font-size:44px;color:#E5383B;transform:rotate(-7deg);position:absolute;right:26px;top:196px">acabou!</div>',
         "left:528px;top:96px;width:500px;height:590px", rot=4, cor=FESTA["amarelo"], margem="44px 46px")}
  {fita("left:716px;top:66px", rot=6, largura=170)}
  <h1 style="font-size:98px;letter-spacing:-4.4px;margin-top:92px;width:480px;line-height:1">23:10.<br>Lá se foram as bifanas.</h1>
  <div class="z" style="position:absolute;left:0;right:0;bottom:0;height:322px;background:{C["roxo"]};color:#fff;padding:50px 72px 0">
    <div style="font-weight:800;font-size:60px;letter-spacing:-2.4px;line-height:1.06">O alerta chega antes.</div>
    <div style="font-weight:500;font-size:31px;line-height:1.36;margin-top:16px;width:800px">Quando um produto desce abaixo do mínimo, o Festr avisa. Ainda dá tempo de ir buscar mais.</div>
    <div style="position:absolute;left:72px;bottom:46px;font-weight:800;font-size:22px">festr.mldev.pt</div></div>
</div>
"""

passo = lambda n, t: (f'<div style="display:flex;gap:22px;align-items:flex-start"><div style="width:58px;height:58px;border-radius:16px;background:#fff;color:{C["roxo"]};flex:none;'
                      f'display:flex;align-items:center;justify-content:center;font-weight:800;font-size:31px">{n}</div><div style="padding-top:8px">{t}</div></div>')
post16 = f"""
<div class="post" style="color:#fff">
  <div style="position:absolute;inset:0;z-index:0;background:{C["roxo"]}"></div>
  <div style="position:absolute;left:0;right:0;top:0;height:470px;z-index:0;background:url({foto_uri(FESTR / "fotos" / "semana-08-post-16.jpg")}) 50% 78%/1180px;clip-path:polygon(0 0,100% 0,100% 100%,0 86%)">
    <div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(21,21,42,.62) 0%,rgba(21,21,42,0) 40%)"></div></div>
  <div class="z" style="display:flex;justify-content:space-between;align-items:center">{logo("escuro")}<span style="font-weight:800;font-size:22px;background:rgba(21,21,42,.72);border-radius:99px;padding:10px 20px">festr.mldev.pt</span></div>
  <h1 style="position:absolute;left:72px;top:478px;font-size:86px;letter-spacing:-3.8px;line-height:1;color:#fff">O baile de Carnaval<br><b style="color:{C["tinta"]}">é o ensaio geral.</b></h1>
  <div class="z" style="position:absolute;left:72px;top:706px;width:520px;display:flex;flex-direction:column;gap:24px;font-weight:600;font-size:29px;line-height:1.3;letter-spacing:-.4px">
    {passo(1, "Criem o evento e os tipos de bilhete.")}{passo(2, "Vendam e validem à porta, com QR code.")}{passo(3, "Fechem a caixa e vejam o relatório.")}</div>
  {ecra("vender-bilhetes", 700, rot=-4, recorte=(8, 192, 470, 204), css="left:640px;top:716px", raio=24)}
</div>
"""

if __name__ == "__main__":
    render({"post-15-bifanas-stock": post15, "post-16-baile-carnaval": post16}, OUT)
