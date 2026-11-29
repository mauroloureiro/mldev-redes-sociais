"""Anúncios pagos v2 (29/11/2026): problema -> solução, fotos reais, tom "você". Gera imagens/anuncios/*.png"""
import sys, pathlib, base64
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from kit import FONT_CSS, BASE_CSS, GRAIN, CRUMPLE, foto_bg, foto_uri, logo_html
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parent.parent
C = R / "fotos" / "anuncios"
OUT = R / "imagens" / "anuncios"
F = {k: C / v for k, v in {
 "excel": "excel.jpg", "dados": "dados.jpg", "stock": "stock.jpg",
 "pasta": "pasta.jpg", "ponto": "ponto.jpg", "enc": "enc.jpg",
 "terreno": "terreno.jpg", "site": "site.jpg"}.items()}

CSS = """
.q{font-weight:900;letter-spacing:-2.5px;line-height:1}
.q2{font-weight:800;letter-spacing:-1px;line-height:1.1}
.mono{font-family:'JB';font-weight:500}
.chip{display:inline-block;font-family:'JB';font-weight:700;font-size:20px;letter-spacing:2px;padding:9px 16px}
.card{background:#fff;color:#0a0a0a;border-radius:22px;padding:24px 28px;box-shadow:0 24px 60px rgba(0,0,0,.28)}
.card .h{font-family:'JB';font-weight:500;font-size:16px;letter-spacing:2px;color:#64748b;text-transform:uppercase}
.card .r{display:flex;justify-content:space-between;font-family:'JB';font-weight:500;font-size:20px;padding:13px 0;border-top:1.5px solid #e6ebf2}
.card .r b{font-weight:700}
.cta{position:absolute;left:72px;right:72px;bottom:54px;z-index:5;display:flex;align-items:center;justify-content:space-between}
.cta .l{display:flex;align-items:center;gap:16px}
.cta .btn{width:58px;height:58px;border-radius:50%;display:flex;align-items:center;justify-content:center}
.cta b{font-weight:800;font-size:23px;display:block}
.cta small{font-family:'JB';font-weight:500;font-size:17px;display:block;margin-top:2px;opacity:.7}
.cta .u{font-family:'JB';font-weight:500;font-size:18px;opacity:.7}
"""
def arrow(c): return f'<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
def cta(fg, btn, btnfg):
    return f'<div class="cta" style="color:{fg}"><div class="l"><div class="btn" style="background:{btn}">{arrow(btnfg)}</div><div><b>Peça a sua proposta gratuita</b><small>sem compromisso</small></div></div><div class="u">mldev.pt/contactos</div></div>'
def tag(t, c): return f'<div class="tag" style="color:{c}">{t}</div>'
def top(t, tc, logo): return f'<div class="top">{tag(t, tc)}{logo_html(logo)}</div>'

# Layout A: foto em cima (o problema), papel em baixo (a solução)
def A(foto, servico, fala1, fala2, sol_t, sol_t2, sol_p, card, pos="center"):
    return f"""<div class="post" style="padding:0;background:#ECECE8">
<div style="position:absolute;left:0;top:0;width:1080px;height:540px;overflow:hidden">{foto_bg(foto, "escuro", pos)}
 <div style="position:absolute;left:72px;top:60px;z-index:3"><span class="chip" style="background:#fff;color:#0a0a0a">ANTES</span></div>
 <div style="position:absolute;right:72px;top:56px;z-index:3">{logo_html('#fff')}</div>
 <div style="position:absolute;left:72px;right:72px;bottom:54px;z-index:3;color:#fff">
  <div class="q2" style="font-size:34px;opacity:.82">{fala1}</div>
  <div class="q" style="font-size:74px;margin-top:12px">{fala2}</div></div></div>
<div style="position:absolute;left:0;top:540px;width:1080px;height:540px;background:url(&quot;{CRUMPLE}&quot;);background-size:cover"></div>
<div style="position:absolute;left:72px;top:590px;z-index:3"><span class="chip" style="background:#103CE7;color:#fff">DEPOIS · {servico}</span></div>
<div style="position:absolute;left:72px;top:660px;width:470px;z-index:3;color:#0a0a0a">
 <div class="q" style="font-size:52px;letter-spacing:-1.8px">{sol_t}<br><span style="color:#103CE7">{sol_t2}</span></div>
 <div style="font-weight:600;font-size:23px;line-height:1.4;margin-top:16px;color:#333">{sol_p}</div></div>
<div style="position:absolute;right:72px;top:640px;width:400px;z-index:3">{card}</div>
{cta('#0a0a0a', '#0a0a0a', '#fff').replace('bottom:54px','bottom:40px')}
</div>"""

# Layout B: foto inteira, fala grande, faixa de solução em baixo
def B(foto, servico, fala1, fala2, sol, estilo="escuro", pos="center", acento="#4EC2F9"):
    return f"""<div class="post" style="padding:64px 72px;color:#fff">{foto_bg(foto, estilo, pos)}
{top(servico, '#fff', '#fff')}
<div style="position:absolute;left:72px;right:72px;top:330px;z-index:3">
 <div class="q" style="font-size:88px">{fala1}</div>
 <div class="q" style="font-size:52px;letter-spacing:-1.5px;color:{acento};margin-top:20px">{fala2}</div></div>
<div style="position:absolute;left:72px;right:72px;bottom:150px;z-index:3;border-top:1.5px solid rgba(255,255,255,.3);padding-top:26px;font-weight:700;font-size:28px;line-height:1.35">{sol}</div>
{cta('#fff', '#fff', '#0a0a0a')}
</div>"""

# Layout C: foto à direita, texto à esquerda em navy, cartão por cima
def Cl(foto, servico, fala1, fala2, sol, card, pos="center"):
    return f"""<div class="post" style="padding:64px 72px;background:#172041;color:#fff">
<div style="position:absolute;right:0;top:0;width:520px;height:1080px;overflow:hidden">
 <div style="position:absolute;inset:0;background:url({foto_uri(foto)}) {pos}/cover;filter:grayscale(.25) brightness(.8)"></div>
 <div style="position:absolute;inset:0;background:linear-gradient(90deg,#172041 0%,rgba(23,32,65,.35) 45%,rgba(23,32,65,.05) 100%)"></div></div>
<div class="grain" style="background-image:url(&quot;{GRAIN}&quot;);opacity:.5;z-index:2"></div>
{top(servico, '#4EC2F9', '#fff')}
<div style="position:absolute;left:72px;width:600px;top:220px;z-index:3">
 <div class="q2" style="font-size:32px;opacity:.75">{fala1}</div>
 <div class="q" style="font-size:80px;margin-top:14px">{fala2}</div>
 <div style="font-weight:600;font-size:26px;line-height:1.4;margin-top:34px;color:rgba(255,255,255,.85)">{sol}</div></div>
<div style="position:absolute;right:72px;bottom:170px;width:420px;z-index:4">{card}</div>
{cta('#fff', '#fff', '#172041')}
</div>"""

def card(h, linhas, cor="#103CE7"):
    rs = "".join(f'<div class="r"><span>{a}</span><b style="color:{cor if i==0 else "#0a0a0a"}">{b}</b></div>' for i,(a,b) in enumerate(linhas))
    return f'<div class="card"><div class="h">{h}</div><div style="margin-top:12px">{rs}</div></div>'

ADS = {
 "a1-versao-excel": B(F["excel"], "Software de Gestão", "“Qual é a versão certa do ficheiro?”",
   "“A final, a final_v2 ou a nova?”",
   "Um sistema à medida onde toda a equipa vê os mesmos números, no computador, tablet ou telemóvel."),
 "a2-fecho-mes": A(F["dados"], "SOFTWARE DE GESTÃO", "“O mês fecha amanhã.”", "“Ainda faltam<br>três folhas.”",
   "Os dados passam", "sozinhos.", "Ligamos o sistema à faturação e à contabilidade que já usa. Sem copiar à mão.",
   card("Fecho de novembro", [("Faturas importadas", "todas"), ("Diferenças", "0"), ("Estado", "pronto")]), "center"),
 "a3-stock": B(F["stock"], "Software de Gestão", "“Vendemos o que já não tínhamos.”",
   "“O Excel ainda dizia que havia.”",
   "Stock atualizado a cada venda e a cada entrada. Vê o que tem, onde está e o que falta.", estilo="navy", acento="#4EC2F9"),
 "a4-so-ela-sabe": Cl(F["pasta"], "Software de Gestão", "“Onde está o mapa de clientes?”", "“Só a Ana sabe.”",
   "Quando a informação vive na cabeça de uma pessoa, a empresa para quando ela falta. Num sistema, cada um vê o que deve ver.",
   card("Clientes · acesso por perfil", [("Comercial", "vê e edita"), ("Armazém", "só consulta"), ("Gerência", "tudo")])),
 "a5-registo-ponto": A(F["ponto"], "SOFTWARE DE GESTÃO", "“Pediram os registos de horas.”", "“Estão num Excel,<br>algures.”",
   "Horas e pausas", "num só sítio.", "Módulo de RH com o registo de entradas, saídas e trabalho suplementar, pronto a consultar.",
   card("Registo de tempos · semana 48", [("Entradas e saídas", "registadas"), ("Trabalho suplementar", "6 h"), ("Exportar", "PDF · Excel")])),
 "a6-encomenda": B(F["enc"], "Aplicações Móveis", "“Já saiu a minha encomenda?”",
   "“Vou ver e já lhe ligo.”",
   "Uma app onde o seu cliente acompanha o pedido e recebe notificações. Publicada na App Store e no Google Play.", estilo="escuro", acento="#4EC2F9"),
 "a7-terreno": A(F["terreno"], "APLICAÇÕES MÓVEIS", "“E o relatório da obra?”", "“Ficou em papel,<br>na carrinha.”",
   "Fica na app,", "mesmo sem rede.", "Uma app para a equipa no terreno, ligada ao seu ERP. Sincroniza quando volta a ligação.",
   card("Intervenção · Rua do Sol 12", [("Estado", "concluída"), ("Fotografias", "4 anexadas"), ("Assinatura", "do cliente")]), "center"),
 "a8-site": Cl(F["site"], "Websites", "“Procuraram-nos no Google.”", "“Encontraram o vizinho.”",
   "Um site rápido no telemóvel, com SEO e fácil de atualizar, pensado para trazer pedidos de contacto.",
   card("Pedidos de contacto", [("Novos", "esta semana"), ("Origem", "pesquisa Google"), ("Responder", "hoje")])),
}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width":1080,"height":1080})
        for n, body in ADS.items():
            pg.set_content(f"<html><head><style>{FONT_CSS}{BASE_CSS}{CSS}</style></head><body>{body}</body></html>")
            pg.wait_for_timeout(400); pg.screenshot(path=str(OUT/f"{n}.png")); print("ok", n)
        b.close()
