"""Festr, semana-04 (qua 30/12/2026 e sáb 02/01/2027, 10:30 Lisboa).
post-07: FS12 Objeto da festa, fundo escuro, cadeiras empilhadas (fotografia recortada): a comissão começa em janeiro.
post-08: FS1 Ecrã em destaque, fundo roxo, acordeão (fotografia recortada) e relatório do evento: o dinheiro das Janeiras.
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from kit_festr import *

OUT = FESTR / "imagens" / "semana-04"

post07 = f"""
<div class="post" style="color:#fff">
  {fundo("escuro")}
  <div style="position:absolute;z-index:1;left:0;right:0;bottom:0;height:330px;background:linear-gradient(180deg,rgba(60,58,120,0),rgba(60,58,120,.42))"></div>
  <div style="position:absolute;z-index:1;left:570px;bottom:78px;width:520px;height:70px;border-radius:50%;background:rgba(0,0,0,.55);filter:blur(22px)"></div>
  {topo("escuro", botao=False)}
  {recorte_foto("cadeiras", 434, "left:614px;top:112px", sombra="0 20px 30px rgba(0,0,0,.35)")}
  {papel('<div style="font-family:Marcador;font-size:47px;line-height:1.12;text-align:center">Reservado<br>para agosto</div>', "left:671px;top:214px;width:320px", rot=-4, margem="34px 10px 30px")}
  {fita("left:768px;top:192px", rot=3, largura=130)}
  <h1 style="font-size:92px;letter-spacing:-3.6px;margin-top:118px;width:560px;color:#fff">A festa é em agosto.<br><b style="color:#A8A3FF">A comissão começa agora.</b></h1>
  <div class="z sub" style="margin-top:34px;font-size:30px;color:#D5D4EA;width:500px">Patrocinadores, compras e tipos de bilhete: tudo na mesma aplicação, desde o primeiro mês.</div>
  {rodape("escuro", completo=True)}
</div>
"""

post08 = f"""
<div class="post" style="color:#fff">
  {fundo("roxo")}
  <div class="z" style="display:flex;justify-content:space-between;align-items:center">{logo("roxo")}<span style="font-weight:800;font-size:22px">festr.mldev.pt</span></div>
  <h1 style="font-size:78px;letter-spacing:-3px;margin-top:54px;color:#fff;white-space:nowrap"><span style="color:#D3D0FF">Cantaram-se as Janeiras.</span><br><span style="font-size:89px;letter-spacing:-3.8px">Onde ficou o dinheiro?</span></h1>
  {recorte_foto("acordeao", 830, "left:-6px;top:366px")}
  <div class="z" style="position:absolute;left:722px;top:398px;width:300px;font-weight:600;font-size:29px;line-height:1.36;letter-spacing:-.4px">No Festr, entra como receita da comissão e aparece no relatório do evento.</div>
  {ecra("relatorio-evento-vertical", 600, rot=-4, recorte=(20, 672, 430, 154), css="left:650px;top:792px", raio=22)}
</div>
"""

if __name__ == "__main__":
    render({"post-07-comissao-janeiro": post07, "post-08-janeiras": post08}, OUT)
