"""Festr, semana-01 (qua 09/12/2026 e sáb 12/12/2026, 10:30 Lisboa).
post-01: FS4 Pergunta / sondagem, fundo claro, exportação de relatórios em CSV.
post-02: FS3 Foto de ambiente, fogo de artifício escurecido, Feito na Figueira da Foz, ecrã real do menu do Presidente, CTA completo.
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from kit_festr import *

OUT = FESTR / "imagens" / "semana-01"


def opcao(letra, ic, texto, destaque=False):
    borda = C["roxo"] if destaque else C["linha"]
    fundo_c = "#FFFFFF"
    return (f'<div style="display:flex;align-items:center;gap:22px;background:{fundo_c};border:{2 if destaque else 1.5}px solid {borda};'
            f'border-radius:24px;padding:30px 28px;min-height:150px">'
            f'<div style="width:46px;height:46px;border-radius:12px;background:{C["roxo"] if destaque else C["tinta"]};color:#fff;'
            f'font-weight:800;font-size:24px;display:flex;align-items:center;justify-content:center;flex:none">{letra}</div>'
            f'{icone(ic, "claro", 56)}'
            f'<div style="font-weight:700;font-size:29px;letter-spacing:-.5px;line-height:1.2">{texto}</div></div>')


post01 = f"""
<div class="post">
  {fundo("claro")}
  {topo("claro")}
  <div class="z" style="margin-top:64px">{etiqueta("Pergunta à comissão")}</div>
  <h1 style="font-size:80px;margin-top:24px;max-width:940px">A festa acabou.<br><b>Onde ficam as contas?</b></h1>
  <div class="z" style="display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:44px">
    {opcao("A", "caderno", "Num caderno")}
    {opcao("B", "pessoa", "Na cabeça do tesoureiro")}
    {opcao("C", "folha", "Numa folha de cálculo feita à mão")}
    {opcao("D", "ficheiro", "Num ficheiro exportado da aplicação", True)}
  </div>
  <div class="z sub" style="margin-top:40px;font-size:28px;color:{C["cinza"]};max-width:920px">
    No Festr, os relatórios exportam-se em <span style="color:{C["tinta"]};font-weight:700">CSV</span>, prontos a abrir numa folha de cálculo.
    <span style="color:{C["roxo"]};font-weight:700">Respondam nos comentários: A, B, C ou D?</span>
  </div>
  {rodape("claro")}
</div>
"""

foto = FESTR / "fotos" / "semana-01-post-02.jpg"
post02 = f"""
<div class="post" style="color:#fff">
  {foto_bg(foto, "noite", pos="center 20%")}
  {topo("escuro", botao=False)}
  {ecra("menu-presidente", 600, rot=-6, recorte=(0, 126, 1340, 498), css="right:-70px;top:170px", raio=22)}
  <div class="z" style="position:absolute;left:72px;right:72px;top:560px">
    {etiqueta("Quem faz o Festr", "escuro")}
    <h1 style="font-size:70px;margin-top:20px;color:#fff">Feito na Figueira da Foz,<br><b style="color:#A8A3FF">para as festas de Portugal.</b></h1>
    <div class="sub" style="margin-top:22px;color:#E6E6F2;font-size:28px;max-width:900px">
      Desenvolvido pela MLDEV. Restauração, bar, bilheteira e financeiro da comissão numa só aplicação.
    </div>
  </div>
  {rodape("escuro", completo=True)}
</div>
"""

if __name__ == "__main__":
    render({"post-01-contas-csv": post01, "post-02-figueira-da-foz": post02}, OUT)
