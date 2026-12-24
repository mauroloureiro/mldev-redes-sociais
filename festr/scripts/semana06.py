"""Festr, semana-06 (qua 13/01/2027 e sáb 16/01/2027, 10:30 Lisboa).
post-11: FS7 Carrossel "uma noite de festa" (6 slides), da noite para a manhã com um fio de luzes contínuo: fechar a caixa.
post-12: FS12 Objeto da festa, fundo claro, bolo (fotografia recortada): encomendas de doces por nome do cliente.
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from kit_festr import *

OUT = FESTR / "imagens" / "semana-06"
N = 6
# céu de cada slide: a cor de cima de um slide liga à do seguinte (da noite para a manhã)
CEU = {2: ("#15152A", "#262357"), 3: ("#1E1C46", "#3A3490"), 4: ("#332E82", "#6C63FF"), 5: ("#8A83FF", "#FFD9B8"), 6: ("#F5F5FA", "#ECEBFF")}


def topo_c(n, tema):
    cor = "#fff" if tema != "claro" else C["roxo"]
    off = "rgba(255,255,255,.35)" if tema != "claro" else C["lilas2"]
    p = "".join(f'<span style="width:{40 if i == n else 12}px;height:12px;border-radius:6px;background:{cor if i == n else off}"></span>' for i in range(1, N + 1))
    return f'<div class="z" style="display:flex;justify-content:space-between;align-items:center">{logo(tema)}<div style="display:flex;gap:9px">{p}</div></div>'


def slide(n, hora, titulo, sub, extra, luz=1.0, tema="escuro"):
    a, b = CEU[n]
    dia = luz < .3   # de manhã, letra escura
    return f"""
<div class="post" style="color:#fff">
  <div style="position:absolute;inset:0;z-index:0;background:linear-gradient(180deg,{a},{b})"></div>
  {luzes(n, y=168, queda=64, acesas=luz)}
  {topo_c(n, tema)}
  <div class="z" style="margin-top:196px;font-weight:800;font-size:40px;letter-spacing:-1px;color:{C["tinta"] if dia else "#FFD98A"}">{hora}</div>
  <h1 style="font-size:96px;letter-spacing:-4px;margin-top:8px;color:{C["tinta"] if dia else "#fff"}">{titulo}</h1>
  <div class="z sub" style="margin-top:24px;font-size:31px;text-wrap:balance;color:{"#2B2950" if dia else "rgba(255,255,255,.88)"};width:880px">{sub}</div>
  {extra}
</div>
"""


s1 = f"""
<div class="post" style="color:#fff">
  <div style="position:absolute;inset:0;z-index:0;background:url({foto_uri(FESTR / "fotos" / "semana-06-post-11.jpg")}) 50% 30%/cover"></div>
  <div style="position:absolute;inset:0;z-index:1;background:linear-gradient(180deg,rgba(21,21,42,.55) 0%,rgba(21,21,42,0) 26%,rgba(21,21,42,.25) 45%,rgba(21,21,42,.90) 88%)"></div>
  {topo_c(1, "escuro")}
  <div class="z" style="position:absolute;left:72px;right:60px;bottom:66px">
    <div style="font-weight:800;font-size:44px;letter-spacing:-1px;color:#FFD98A">02:40</div>
    <h1 style="font-size:122px;letter-spacing:-5.4px;margin-top:4px;color:#fff;line-height:.98">A música parou.<br>Falta a caixa.</h1>
    <div style="margin-top:30px;display:flex;align-items:center;gap:14px;font-weight:700;font-size:28px">Do último copo às contas feitas {seta("#fff", 34)}</div>
  </div>
</div>
"""

s2 = slide(2, "02:45", "Conta-se a gaveta.", "O valor contado compara-se com o esperado. A diferença vê-se logo, e o fecho pede o PIN do Presidente.",
           moedas(8, "position:absolute;z-index:3;left:492px;bottom:124px", w=236)
           + moedas(6, "position:absolute;z-index:3;left:770px;bottom:124px", w=236, falta=2)
           + '<div class="z" style="position:absolute;left:492px;width:236px;bottom:66px;text-align:center;font-weight:700;font-size:26px">Esperado</div>'
           + '<div class="z" style="position:absolute;left:770px;width:236px;bottom:66px;text-align:center;font-weight:700;font-size:26px">Contado</div>')

s3 = slide(3, "02:50", "Imprime-se o<br>resumo de caixa.", "Fundo inicial, entradas, saídas e total esperado, tudo na mesma folha.",
           ecra("docs-operacionais", 1130, rot=-3, recorte=(20, 302, 700, 152), css="left:72px;top:752px", raio=26))

s4 = slide(4, "02:55", "E fecha-se o dia.", "O resumo do dia junta bilheteira, bar, receitas, despesas e saldo. Pré-visualiza-se e imprime-se ali mesmo.",
           ecra("docs-operacionais", 1130, rot=3, recorte=(20, 132, 700, 152), css="left:72px;top:690px", raio=26), luz=.8)

s5 = slide(5, "Na manhã seguinte", "A comissão já<br>sabe como correu.", "O relatório do evento mostra o resultado de cada dia, por setor.",
           ecra("relatorio-evento-vertical", 936, rot=0, recorte=(19, 1040, 762, 158), css="left:72px;top:776px", raio=26), luz=0)

s6 = f"""
<div class="post">
  <div style="position:absolute;inset:0;z-index:0;background:linear-gradient(180deg,{CEU[6][0]},{CEU[6][1]})"></div>
  {bandeirinhas(y=150, queda=70, cores=[FESTA["rosa"], FESTA["amarelo"], C["roxo"], FESTA["azul"]], fio="#B9B5E8")}
  {topo_c(6, "claro")}
  <h1 style="font-size:112px;letter-spacing:-5px;margin-top:290px">Fechar a festa<br><b>sem somar talões.</b></h1>
  <div class="z sub" style="margin-top:32px;font-size:33px;color:{C["cinza"]};width:800px">Vejam o fecho de um dia inteiro numa demonstração gratuita.</div>
  <div class="z" style="margin-top:46px">{cta_pill("claro", "Peça a demonstração", grande=True)}</div>
  {rodape("claro")}
</div>
"""

bandeira = ('<div style="position:absolute;z-index:4;left:792px;top:206px;width:9px;height:372px;background:linear-gradient(90deg,#C99B5E,#E8C48C);border-radius:4px"></div>'
            + papel('<div style="font-family:Marcador;font-size:148px;line-height:1;text-align:center">?</div>', "left:800px;top:206px;width:220px", rot=0, cor=FESTA["amarelo"], margem="14px 10px 18px"))
post12 = f"""
<div class="post">
  {fundo("claro")}
  <div style="position:absolute;z-index:1;left:300px;top:330px;width:900px;height:900px;border-radius:50%;background:{C["lilas2"]}"></div>
  {topo("claro", botao=False)}
  <h1 style="font-size:124px;letter-spacing:-5.6px;margin-top:74px;line-height:.98">Este bolo<br><b>é de quem?</b></h1>
  {bandeira}
  {recorte_foto("bolo", 860, "left:262px;top:424px", sombra="0 30px 40px rgba(60,40,90,.30)")}
  <div class="z" style="position:absolute;left:72px;bottom:118px;width:372px;background:#fff;border-radius:26px;padding:30px 32px;box-shadow:0 30px 60px rgba(26,26,46,.24);font-weight:600;font-size:27px;line-height:1.36;letter-spacing:-.3px">
    Cada encomenda tem o nome do cliente e o que falta: <span style="color:{C["roxo"]};font-weight:800">pagar ou levantar.</span></div>
  <div class="z" style="position:absolute;left:72px;bottom:52px;font-weight:800;font-size:22px">festr.mldev.pt</div>
</div>
"""

if __name__ == "__main__":
    posts = {f"post-11-fechar-caixa-{i}": s for i, s in enumerate((s1, s2, s3, s4, s5, s6), 1)}
    posts["post-12-bolo-de-quem"] = post12
    render(posts, OUT)
