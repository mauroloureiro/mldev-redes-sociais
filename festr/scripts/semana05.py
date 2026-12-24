"""Festr, semana-05 (qua 06/01/2027 e sáb 09/01/2027, 10:30 Lisboa).
post-09: FS4 Pergunta / sondagem, fundo claro, senhas de rifa: quem cobra o patrocínio prometido.
post-10: FS2 Pormenor do ecrã, fotografia da chapa e fundo roxo: o papel que não se lê contra o ecrã da cozinha.
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from kit_festr import *

OUT = FESTR / "imagens" / "semana-05"

op = [("A", "O presidente, ao telefone", FESTA["rosa"], "#1A1A2E", -1.6, 0), ("B", "O tesoureiro, com um caderno", FESTA["amarelo"], "#1A1A2E", 1.2, 54),
      ("C", "Ninguém, até ser tarde", FESTA["azul"], "#1A1A2E", -1, 16), ("D", "Um alerta de patrocínio por receber", C["roxo"], "#FFFFFF", 1.4, 70)]
post09 = f"""
<div class="post">
  {fundo("claro")}
  {topo("claro")}
  <h1 style="font-size:86px;letter-spacing:-3.6px;margin-top:54px">“Contem comigo”,<br>disse o patrocinador.<br><b>E depois, quem cobra?</b></h1>
  <div class="z" style="margin-top:40px;display:flex;flex-direction:column;gap:13px;width:866px">
    {"".join(senha(l, t, c, k, f"margin-left:{x}px;width:796px", r, altura=105, fs=33) for l, t, c, k, r, x in op)}
  </div>
  {rodape("claro")}
</div>
"""

num = ('<svg width="150" height="206" viewBox="0 0 150 206" fill="none" stroke="#1E3A8A" stroke-width="13" stroke-linecap="round" stroke-linejoin="round">'
       '<path d="M22 62 C40 48 62 34 92 16 C88 70 74 130 62 192"/></svg>')
post10 = f"""
<div class="post" style="color:#fff">
  {fundo("roxo")}
  <div style="position:absolute;left:0;right:0;top:0;height:560px;z-index:1;background:url({foto_uri(FESTR / "fotos" / "semana-05-post-10.jpg")}) 50% 46%/118%;clip-path:polygon(0 0,100% 0,100% 84%,0 100%)">
    <div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(21,21,42,.72) 0%,rgba(21,21,42,.12) 34%,rgba(21,21,42,.08) 100%)"></div></div>
  {topo("escuro", botao=False)}
  {papel(f'<div style="display:flex;align-items:flex-end;gap:14px">{num}<div style="font-family:Esferografica;font-size:68px;color:#1E3A8A;line-height:1;margin-bottom:20px">bifanas</div></div><div style="font-family:Esferografica;font-size:44px;color:#1E3A8A;margin-top:2px;margin-left:30px">mesa 4</div>',
         "left:470px;top:150px;width:530px", rot=5, linhas=True, margem="30px 40px 34px")}
  <h1 style="position:absolute;left:72px;top:590px;font-size:108px;letter-spacing:-4.6px;color:#fff">É um 1<br>ou um 7?</h1>
  <div class="z sub" style="position:absolute;left:72px;top:838px;width:420px;font-size:30px;color:#fff">São seis bifanas de diferença. No ecrã da cozinha, a quantidade lê-se à primeira.</div>
  {ecra("cozinha", 700, rot=-4, recorte=(34, 436, 460, 172), css="left:560px;top:672px", raio=24)}
  <div class="z" style="position:absolute;right:72px;bottom:52px;font-weight:800;font-size:22px">festr.mldev.pt</div>
</div>
"""

if __name__ == "__main__":
    render({"post-09-patrocinio-prometido": post09, "post-10-um-ou-sete": post10}, OUT)
