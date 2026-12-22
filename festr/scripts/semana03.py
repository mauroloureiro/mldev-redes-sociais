"""Festr, semana-03 (refeita a 22/12/2026 com o logótipo; nomes com -logo para o ERP voltar a importar) (qua 23/12/2026 e sáb 26/12/2026, 10:30 Lisboa).
post-05: FS7 Carrossel "uma noite de festa" (6 slides), fundo roxo, notas do pedido da mesa à cozinha
         (capturas reais: sala-mesas e cozinha; fotografia de grelha na capa). CTA no último slide.
post-06: FS5 Antes / Depois, fundo claro com faixa de fotografia (bandeirinhas), histórico de vendas de bilhetes.
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from kit_festr import *

OUT = FESTR / "imagens" / "semana-03"
TOTAL = 6


def cabeca(n, tema="roxo"):
    """Logótipo à esquerda e progresso do carrossel à direita."""
    on = "#FFFFFF" if tema == "roxo" else C["roxo"]
    off = "rgba(255,255,255,.35)" if tema == "roxo" else C["lilas2"]
    pts = "".join(f'<span style="width:{44 if i == n else 14}px;height:14px;border-radius:7px;background:{on if i == n else off}"></span>'
                  for i in range(1, TOTAL + 1))
    return (f'<div class="z" style="display:flex;justify-content:space-between;align-items:center">{logo(tema)}'
            f'<div style="display:flex;gap:10px;align-items:center">{pts}</div></div>')


def hora(h, onde):
    return (f'<div class="z" style="display:flex;align-items:center;gap:20px;margin-top:64px">'
            f'<div style="background:#fff;color:{C["roxo"]};font-weight:800;font-size:38px;letter-spacing:-.8px;border-radius:16px;padding:10px 22px">{h}</div>'
            f'<div style="font-weight:700;font-size:22px;letter-spacing:3.5px;text-transform:uppercase;color:#fff">{onde}</div></div>')


def legenda(texto, top):
    return (f'<div class="z" style="position:absolute;left:72px;top:{top}px;font-weight:700;font-size:20px;letter-spacing:2.5px;'
            f'text-transform:uppercase;color:#E4E2FF">{texto}</div>')


def slide(n, h, onde, titulo, sub, extra):
    return f"""
<div class="post" style="color:#fff">
  {fundo("roxo")}
  {cabeca(n)}
  {hora(h, onde)}
  <h1 style="font-size:80px;margin-top:32px;color:#fff;max-width:930px">{titulo}</h1>
  <div class="z sub" style="margin-top:26px;font-size:31px;color:#F1F0FF;max-width:880px">{sub}</div>
  {extra}
  {rodape("roxo")}
</div>
"""


ESC = f'color:{C["tinta"]}'

s1 = f"""
<div class="post" style="color:#fff">
  {foto_bg(FESTR / "fotos" / "semana-03-post-05.jpg", "roxo", pos="center")}
  {cabeca(1)}
  <div class="z" style="position:absolute;left:72px;right:72px;bottom:150px">
    {etiqueta("Uma noite de festa, da mesa à cozinha", "roxo")}
    <h1 style="font-size:112px;letter-spacing:-4px;margin-top:28px;color:#D3D0FF">“Sem cebola,<br>por favor.”<br><b style="color:#fff">A cozinha soube?</b></h1>
  </div>
  <div class="z" style="position:absolute;left:72px;right:72px;bottom:52px;display:flex;justify-content:space-between;align-items:center;font-size:24px;font-weight:700">
    <span>festr.mldev.pt</span><span style="display:flex;align-items:center;gap:12px">Deslizem para ver{seta("#fff", 30)}</span></div>
</div>
"""

s2 = slide(2, "21:10", "Na mesa", f'O pedido começa <b style="{ESC}">na mesa certa.</b>',
           "No mapa da sala, escolhe-se a zona e a mesa. Quem pede de pé fica numa conta balcão.",
           legenda("Pormenor do ecrã Sala / Mesas", 620)
           + ecra("sala-mesas", 500, rot=0, recorte=(4, 146, 480, 278), css="left:72px;top:666px", raio=24)
           + ecra("sala-mesas", 440, rot=5, recorte=(1100, 594, 234, 100), css="left:500px;top:714px", raio=24))

s3 = slide(3, "21:11", "No pedido", f'“Sem cebola” fica <b style="{ESC}">nas notas do pedido.</b>',
           "Não depende da memória de quem serve, nem de um papel que se perde entre a sala e a cozinha.",
           legenda("Na cozinha, a pesquisa também procura nas notas", 700)
           + ecra("cozinha", 1240, rot=-3, recorte=(10, 92, 700, 70), css="left:60px;top:778px", raio=24))

s4 = slide(4, "21:12", "Na cozinha", f'A cozinha vê <b style="{ESC}">o que falta preparar.</b>',
           "Pedidos em tempo real, com os contadores Enviados, Em preparação e Prontos.",
           ecra("cozinha", 936, rot=0, recorte=(445, 170, 768, 78), css="left:72px;top:636px", raio=20)
           + ecra("cozinha", 936, rot=0, recorte=(30, 341, 860, 180), css="left:72px;top:762px", raio=22))

s5 = slide(5, "21:25", "A sair", f'Saiu da grelha? <b style="{ESC}">Um toque em Pronto.</b>',
           "O pedido muda de estado e toda a cozinha sabe em que ponto está.",
           legenda("Pormenor do ecrã Cozinha", 650)
           + ecra("cozinha", 936, rot=0, recorte=(422, 604, 390, 70), css="left:72px;top:716px", raio=30))

s6 = f"""
<div class="post">
  {fundo("claro")}
  {cabeca(6, "claro")}
  <div class="z" style="margin-top:150px">{etiqueta("Restauração no Festr")}</div>
  <h1 style="font-size:98px;letter-spacing:-3.4px;margin-top:28px;max-width:940px">Do “sem cebola”<br>ao prato,<br><b>sem papéis soltos.</b></h1>
  <div class="z sub" style="margin-top:34px;font-size:32px;color:{C["cinza"]};max-width:880px">
    Sala, cozinha, bar e bilheteira na mesma aplicação, em tempo real entre os dispositivos da comissão.</div>
  <div class="z" style="margin-top:52px">{cta_pill("claro", "Peça a demonstração gratuita", grande=True)}</div>
  {rodape("claro")}
</div>
"""


def linha(texto, bom):
    cor = "#FFFFFF" if bom else "#9A9AAE"
    ic = '<path d="M5 12.5l4.5 4.5L19 7.5"/>' if bom else '<path d="M7 7l10 10M17 7L7 17"/>'
    return (f'<div style="display:flex;gap:16px;align-items:flex-start"><svg width="30" height="30" viewBox="0 0 24 24" fill="none" '
            f'stroke="{cor}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" style="flex:none;margin-top:3px">{ic}</svg>'
            f'<div>{texto}</div></div>')


def cartao(titulo, linhas, bom):
    st = (f'background:{C["roxo"]};color:#fff;box-shadow:0 30px 60px rgba(108,99,255,.30)' if bom
          else f'background:#fff;color:{C["tinta"]};border:1.5px solid {C["linha"]}')
    cor = "#E4E2FF" if bom else C["cinza"]
    return (f'<div style="flex:1;border-radius:28px;padding:32px 34px;{st}">'
            f'<div style="font-weight:700;font-size:20px;letter-spacing:3px;text-transform:uppercase;color:{cor}">{titulo}</div>'
            f'<div style="display:flex;flex-direction:column;gap:20px;margin-top:24px;font-weight:600;font-size:27px;line-height:1.28;letter-spacing:-.3px">'
            f'{"".join(linha(t, bom) for t in linhas)}</div></div>')


FAIXA = 250
post06 = f"""
<div class="post">
  {fundo("claro")}
  <div style="position:absolute;left:0;right:0;top:0;height:{FAIXA}px;z-index:1;overflow:hidden;background:url({foto_uri(FESTR / "fotos" / "semana-03-post-06.jpg")}) center 34%/cover">
    <div style="position:absolute;inset:0;background:linear-gradient(90deg,rgba(21,21,42,.90) 0%,rgba(21,21,42,.55) 38%,rgba(21,21,42,.10) 75%)"></div></div>
  <div class="z">{topo("escuro", botao=False)}</div>
  <div class="z" style="position:absolute;left:72px;right:72px;top:{FAIXA + 48}px">
    {etiqueta("Bilheteira, na manhã seguinte")}
    <h1 style="font-size:70px;margin-top:20px">Quantos bilhetes<br>se venderam ontem?<br><b>Está no histórico.</b></h1>
    <div style="display:flex;gap:24px;margin-top:38px;align-items:stretch">
      {cartao("Com papel", ["Contar canhotos, um a um", "Juntar as folhas de cada turno", "Perguntar a quem esteve na bilheteira"], False)}
      {cartao("Com o Festr", ["Vendas de bilhetes guardadas no histórico", "Na própria noite, no Dashboard Ao Vivo", "Relatório do evento com o resumo por dia"], True)}
    </div>
  </div>
  {rodape("claro")}
</div>
"""

if __name__ == "__main__":
    posts = {f"post-05-notas-pedido-logo-{i}": s for i, s in enumerate((s1, s2, s3, s4, s5, s6), 1)}
    posts["post-06-historico-bilhetes-logo"] = post06
    render(posts, OUT)
