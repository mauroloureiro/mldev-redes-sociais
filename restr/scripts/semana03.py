"""Restr, semana-03 (22 e 24/12/2026).
post-05 R4 Carrossel "um turno" (6 slides): jantar de grupo de Natal contado hora a hora; juntar mesas, pedidos pelo QR
        ou pelo empregado, ecrã da Cozinha, conta com o total à vista; CTA completo no último slide. Fundo bordô.
post-06 R7 Checklist do fecho do dia: talão creme com perguntas sobre fundo laranja, café a sair pelo canto,
        entrada Relatórios da Gestão. Só logótipo e site.
Fotos: candidatas restr-post-05/02.jpg, restr-post-05/04.jpg e restr-post-06/04.jpg (apagadas do repo depois de usadas; ver fotos_usadas.json).
"""
import os, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from kit_restr import *

F = pathlib.Path(os.environ.get("RESTR_FOTOS", REPO / "fotos" / "candidatas"))
OUT = RESTR / "imagens" / "semana-03"
natal = F / "restr-post-05" / "02.jpg"
prato = F / "restr-post-05" / "04.jpg"
cafe = F / "restr-post-06" / "04.jpg"

B = C["bordo"]; CR = C["creme"]; K = C["tinta"]; L2 = C["laranja2"]; L = C["laranja"]
HORAS = ["20h00", "20h30", "21h00", "23h00"]


def linha_tempo(ativa):
    """Linha do turno em baixo, com a hora atual acesa."""
    pts = ""
    for i, h in enumerate(HORAS):
        on = i == ativa
        pts += (f'<div style="display:flex;flex-direction:column;align-items:center;gap:12px;width:130px">'
                f'<div style="width:{26 if on else 16}px;height:{26 if on else 16}px;margin:{0 if on else 5}px 0;border-radius:50%;'
                f'background:{L if i <= ativa else "#8a4a45"}"></div>'
                f'<div style="font-weight:{700 if on else 500};font-size:24px;color:{CR if on else "#d3aaa2"}">{h}</div></div>')
    return (f'<div style="position:absolute;left:72px;right:72px;bottom:58px;z-index:3">'
            f'<div style="position:absolute;left:65px;right:65px;top:11px;height:4px;background:#8a4a45"></div>'
            f'<div style="position:relative;display:flex;justify-content:space-between">{pts}</div></div>')


def slide(i, titulo, texto, ecra):
    return f"""<div class="post" style="background:{B}">
  <div class="z" style="display:flex;justify-content:space-between;align-items:center">{logo("creme", 52)}
    <div style="font-family:'Fraunces';font-style:italic;font-weight:600;font-size:64px;line-height:1;color:{L2}">{HORAS[i]}</div></div>
  <h1 style="margin-top:46px;font-size:80px;color:{CR}">{titulo}</h1>
  <div class="z" style="margin-top:24px;font-size:32px;font-weight:500;line-height:1.35;color:{CR}">{texto}</div>
  <div style="position:absolute;left:0;right:0;top:488px;height:400px;z-index:3;display:flex;align-items:center;justify-content:center">{ecra}</div>
  {linha_tempo(i)}
</div>"""


def dest(t):
    return f'<b style="font-weight:700;color:{L2}">{t}</b>'


s1 = f"""<div class="post" style="background:{B};padding:0">
  <div style="position:absolute;left:0;right:0;top:0;height:560px;background:url({foto_uri(natal)}) center 42%/cover"></div>
  <div style="position:absolute;left:0;right:0;top:0;height:300px;background:linear-gradient(180deg,rgba(40,0,0,.96),rgba(40,0,0,.75) 45%,rgba(40,0,0,0))"></div>
  <div style="position:absolute;left:0;right:0;top:360px;height:201px;background:linear-gradient(180deg,rgba(85,0,0,0),{B})"></div>
  <div style="position:absolute;left:72px;top:60px;z-index:3">{logo("creme", 60)}</div>
  <div style="position:absolute;left:72px;right:72px;top:560px;z-index:3">
    <div style="font-weight:600;font-size:32px;color:{L2}">Jantar de grupo, semana do Natal.</div>
    <h1 style="margin-top:18px;font-size:106px;letter-spacing:-4px;color:{CR}">Reservaram oito.<br>Vieram <em style="color:{L2}">doze.</em></h1></div>
  <div style="position:absolute;left:72px;right:72px;bottom:62px;z-index:3;display:flex;justify-content:space-between;align-items:center;color:{CR}">
    <div style="font-weight:500;font-size:32px">Um turno, hora a hora.</div>
    <div class="pill" style="background:{L};color:{K}">Desliza {seta(K)}</div></div>
</div>"""

s2 = slide(0, f'Falta mesa<br>para <em style="color:{L2}">quatro.</em>',
           f'Tocas na mesa, escolhes {dest("Associar mesa")} e juntas as mesas na aplicação.',
           tablet("menu-mesa", 860, -2, recorte=(252, 366, 836, 254)))
s3 = slide(1, f'Todos pedem<br>ao <em style="color:{L2}">mesmo tempo.</em>',
           f'Cada um pede no telemóvel, pelo {dest("QR da mesa")}, ou o empregado regista em {dest("Novo Pedido")}.',
           tablet("novo-pedido", 620, 2, recorte=(0, 82, 848, 510)))
s4 = slide(2, f'A cozinha não<br>pode <em style="color:{L2}">adivinhar.</em>',
           f'Os pratos chegam ao ecrã da {dest("Cozinha")}, por mesa e com o tempo à vista.',
           tablet("cozinha", 430, -2, recorte=(0, 0, 446, 392)))
s5 = slide(3, f'“Quanto é<br>que <em style="color:{L2}">ficou?”</em>',
           f'O {dest("total da conta")} está sempre à vista. Pagam em Dinheiro, MBWay ou Multibanco.',
           tablet("conta", 850, 2, recorte=(0, 78, 1340, 460)))

s6 = f"""<div class="post" style="background:{B}">
  <div style="position:absolute;right:-150px;top:-130px;width:600px;height:600px;border-radius:50%;z-index:1;
       box-shadow:0 30px 70px rgba(0,0,0,.4);background:url({foto_uri(prato, 1400)}) 42% 100%/145%"></div>
  <div class="z">{logo("creme", 72)}</div>
  <h1 style="margin-top:350px;font-size:100px;letter-spacing:-3.5px;color:{CR}">Um serviço,<br>do princípio <em style="color:{L2}">ao fim.</em></h1>
  <div class="z" style="margin-top:28px;font-size:34px;font-weight:500;line-height:1.35;color:{CR}">Sala, cozinha, bar e conta numa só aplicação.</div>
  <div style="position:absolute;left:72px;right:72px;bottom:64px;z-index:3">
    {cta_pill(L, K, L)}
    <div style="margin-top:30px">{contactos(CR)}</div></div>
</div>"""

# post-06: talão creme com a checklist
dentes = "M0 0 " + " ".join(f"L{i*20+10} 16 L{i*20+20} 0" for i in range(33)) + " Z"
VISTO = (f'<svg width="44" height="44" viewBox="0 0 44 44" style="flex:none"><rect x="2.5" y="2.5" width="39" height="39" rx="10" fill="none" stroke="{B}" stroke-width="4"/></svg>')
perg = ["Quanto faturaste hoje?", "Quantas contas fechaste?", "Quantos pedidos saíram?", "O que mais se vendeu?", "Quanto fez cada turno?"]
linhas = "".join(f'<div style="display:flex;align-items:center;gap:24px;padding:12px 0;border-bottom:3px dashed rgba(85,0,0,.25);font-weight:600;font-size:36px;color:{K}">'
                 f'{VISTO}{q}</div>' for q in perg)

p6 = f"""<div class="post" style="background:{L}">
  <div style="position:absolute;right:-160px;top:372px;width:460px;height:460px;border-radius:50%;z-index:1;
       box-shadow:0 30px 60px rgba(90,30,0,.4);background:url({foto_uri(cafe, 1400)}) 47% 57%/166%"></div>
  <div class="z" style="display:flex;justify-content:space-between;align-items:center">{logo("preto", 54)}{site(K)}</div>
  <h1 style="margin-top:36px;font-size:86px;letter-spacing:-3px;color:{K}">Fechaste a porta.<br>E o dia, <em style="color:{CR}">como correu?</em></h1>
  <div style="position:absolute;left:72px;top:352px;width:660px;z-index:3;transform:rotate(-1.5deg);filter:drop-shadow(0 24px 34px rgba(90,30,0,.4))">
    <div style="background:{CR};padding:28px 44px 20px">
      <div style="display:flex;justify-content:space-between;font-weight:700;font-size:24px;color:{B};padding-bottom:12px;border-bottom:4px solid {B}"><span>Checklist do fecho</span><span>Para guardar</span></div>
      {linhas}</div>
    <svg width="660" height="17" viewBox="0 0 660 17" style="display:block;margin-top:-1px"><path d="{dentes}" fill="{CR}"/></svg></div>
  <div style="position:absolute;right:56px;bottom:56px;z-index:4">{tablet("gestao", 500, 0, recorte=(326, 84, 486, 138))}</div>
  <div style="position:absolute;left:72px;bottom:98px;width:390px;z-index:3;font-weight:600;font-size:30px;line-height:1.3;color:{K}">As respostas estão nos Relatórios do Restr.</div>
</div>"""

if __name__ == "__main__":
    nomes = {f"post-05-jantar-grupo-{i}": s for i, s in enumerate((s1, s2, s3, s4, s5, s6), 1)}
    render({**nomes, "post-06-checklist-fecho": p6}, OUT)
