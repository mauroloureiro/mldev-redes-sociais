# Festr: base da marca para publicações

> Marca separada da MLDEV e do Restr: pasta, cores, tom, hashtags, numeração, histórico e fila próprios.
> Fontes: site https://festr.mldev.pt (lido a 08/12/2026), código da app (lido em outubro de 2026), capturas reais da app e decisões do Mauro
> (guia do projeto FESTR de 13/10/2026 e respostas de 08/12/2026).

## O que é
- Frase do site (hero): "A vossa festa organizada por inteiro."
- Subtítulo do site: "Restauração, bar, bilheteira e financeiro num único tablet. Em tempo real entre todos os dispositivos da comissão."
- Aplicação de gestão para comissões de festas populares. Desenvolvida pela MLDEV, na Figueira da Foz. Feito em Portugal.
- Ao contrário do Restr, **pode** dizer-se que o Festr é desenvolvido pela MLDEV (está no site), mas não se fala dos serviços da MLDEV.

## Público
- Comissões de festas populares em Portugal (presidente, tesoureiro, voluntários do bar, da cozinha e da bilheteira).
- Trata-se o leitor por "vocês" / "a vossa comissão" e o CTA usa "Peça". Português de Portugal.

## Factos confirmados (usar só estes)
No site:
- Restauração, bar, bilheteira e financeiro na mesma aplicação, em tempo real entre os dispositivos da comissão.
- Sincronização em 10 segundos. Funciona 100% offline e sincroniza automaticamente quando há ligação.
- Android: tablets e telemóveis. **Não funciona em iOS.**
- Sem limite de dispositivos. "Sem instalações complicadas nem formação de dias."
- Equipamentos: Tablet Sala (POS, mesas, contas), Tablet Cozinha (pedidos em tempo real), Tablet Bar (vendas e stock), Telemóvel Bilheteira (venda de bilhetes).

Na app (código e capturas), todos autorizados pelo Mauro para divulgação:
- Restauração: mapa da sala por zonas e mesas (mesa normal com capacidade, mesa corrida, balcão), conta balcão, notas do pedido; juntar contas, dividir em nova conta, mover pedido ou itens, cancelar pedido, imprimir comanda.
- Cozinha: contadores Enviados, Em preparação e Prontos; botão "Pronto".
- Bar: vendas e stock; "Imprimir 1 por 1" (cada unidade imprime um bilhete separado) ou recibo normal com totais.
- Pagamento em Dinheiro, MBWay, MB ou Outro.
- Bilheteira: tipos de bilhete; códigos de desconto (percentagem, valor fixo, bilhete grátis; validade; limite de usos; ativar e desativar); bilhete impresso com QR code assinado; validação à entrada por QR com BILHETE VÁLIDO, JÁ UTILIZADO ou INVÁLIDO; histórico de vendas de bilhetes.
- Caixa: abrir com fundo inicial e PIN do staff, entradas e saídas manuais, fecho com valor contado e diferença face ao esperado (o fecho pede o PIN do Presidente).
- Tesouraria (receitas e despesas); patrocinadores (contacto, telefone, email, valor prometido; pagamentos em dinheiro, MB Way, Multibanco, transferência, outro).
- Encomendas de doces por nome do cliente (produtos com tamanhos e preços; pago, por pagar, por levantar; dias de venda com histórico).
- Compras (fornecedor, referência ou fatura, linhas com quantidade e custo unitário, estado paga, parcial ou pendente, entradas de stock); inventário; importação em massa de produtos.
- Alertas: sincronização pendente, compras pendentes, patrocínios por receber, stock abaixo do mínimo, diferenças de caixa, dia aberto sem caixa, dia aberto sem fecho (severidade alta, média, baixa).
- Dashboard Ao Vivo (saldo do dia, receitas por sector, bilhetes vendidos, vendas do bar, despesas, distribuição das receitas; precisa de dia aberto).
- Relatório do evento com saldo final e resumo por dia; relatórios da restauração (faturado, ticket médio, contas, canceladas, pedidos por estado, top produtos, vendas por zona, por mesa e por método de pagamento; filtro por evento e datas).
- Documentos operacionais: resumo do dia, de caixa e do evento, com pré-visualização e impressão. Fecho do dia com relatório impresso. Exportação em CSV.
- Dinheiro angariado antes da festa (ex.: Janeiras) regista-se como receita na tesouraria e aparece em "Receitas Outras" no relatório do evento (confirmado pelo Mauro em dezembro de 2026).
- A comissão define o stock mínimo de cada produto; abaixo desse valor aparece o alerta (confirmado pelo Mauro em dezembro de 2026).
- Impressoras térmicas Bluetooth, papel de 58 mm (portátil) e 80 mm (standard). Reimpressões e registo de impressões. Sincronização manual.
- 8 perfis com acesso por PIN: Presidente, Staff Bar, Staff Bilheteira, Staff Tesouraria, Staff Geral, Staff Cozinha, Staff Pedidos, Staff Restaurante. Abrir o dia é permissão do Presidente.

## Proibido
- **Preços**: nunca. Usar sempre "peça demonstração".
- Números de comissões ou festas clientes, avaliações, percentagens, poupanças ou tempos que não estejam acima.
- Testemunhos: o da Comissão de Festas da Esperança só com o texto enviado e a autorização do Mauro.
- Dizer que o Presidente "controla tudo" (no código, esse perfil não tem as permissões da restauração).
- Dizer que funciona em iPhone ou iPad.
- Funcionalidades que não estejam nesta lista.

## Cuidados com capturas da app (`festr/marca/app/`)
Todas já estão **sem a barra de estado e sem a barra de navegação do Android** (pedido do Mauro, 08/12/2026), em 1340×703 (horizontais).
| Captura | Mostra | Cuidados |
|---|---|---|
| `menu-presidente` | Menu do Presidente: Eventos, Dia Atual, Ao Vivo, Tipos, Vender | O topo diz "TESTE GERAL": recortar abaixo do cabeçalho (y ≥ 126) |
| `sala-mesas` | Sala / Mesas, filtro Todas/Recinto, Mesa 1 livre, botão Conta Balcão | Só uma mesa: usar em pormenor |
| `cozinha` | Cozinha: Total, Enviados, Em prep., Prontos; pedido com itens e botão Pronto | Aparece "Mauro 5 pessoas" (nome do cliente do pedido de teste) |
| `vender-bilhetes` | Vender Bilhetes: tipos Normal e VIP com preços, quantidade, método de pagamento | Os preços (50,00 € e 125,00 €) são de teste: não comentar valores |
| `validacao-bilhetes` | Validação de Bilhetes com câmara e contadores | O fundo é a imagem da câmara (cartão): usar recortado ou pequeno |
| `docs-operacionais` | Resumo do Dia, Resumo de Caixa, Resumo do Evento com Pré-visualizar e Imprimir | |
| `impressoras` | Impressoras Bluetooth, papel 58 mm e 80 mm | Endereço Bluetooth já tapado |
| `relatorio-evento` | Relatório de Evento (horizontal), totais por sector | Valores a 0,00 e "TESTE DE EVENTO" |
| `relatorio-evento-vertical` | Relatório de Evento (vertical, 800×1248) com 86,10 € no bar | Nome do evento "teste" |
| `relatorios-restauracao` | Relatórios Restauração: resumo e vendas por zona/mesa | "Sem dados" |
| `eventos` | Lista de eventos (Activo, Pronto p/ abrir) | "TESTE DE EVENTO" |

**Não usar** (decisões anteriores): capturas com fotografias de marcas (Luso, Castello, Super Bock, Frize), o ecrã "Dia actual" com 742h/1558h, o ecrã "O meu apartamento" (não é do Festr), o menu vertical com o nome desfocado.
Nunca desenhar ecrãs inventados. Pode recortar uma zona de uma captura.

## CTA e contactos
- Único CTA: **pedir demonstração gratuita**.
- Link do formulário: https://festr.mldev.pt/#form-section (no Facebook; o ERP troca-o por um link com UTM).
- Instagram: "link na bio" (os links não abrem).
- E-mail: geral@mldev.pt (pode aparecer). **Telefone: não usar** (decisão do Mauro).

## Identidade visual
**Logótipo**: símbolo da app (hexágono com pinhata, confettis e nota musical; enviado pelo Mauro a 22/12/2026) em `festr/marca/logos/simbolo.png` (PNG transparente, fundo claro) e `simbolo_branco.png` (o mesmo com contorno branco, para fundos escuros, roxos e fotografias) + a palavra "Festr" em Plus Jakarta Sans 800, com `logo()`/`topo()`. Não usar a palavra "FESTR" de letras arredondadas da versão com texto: nas publicações a palavra é sempre em Plus Jakarta Sans.

**Paleta** (cores da app)
| Cor | Hex | Uso |
|---|---|---|
| Roxo | #6C63FF | principal, palavra em destaque, botões |
| Azul-escuro | #1A1A2E | texto |
| Claro | #F5F5FA | fundo claro (com mancha roxa suave) |
| Escuro | #15152A | fundo escuro |
| Lilás | #ECEBFF | quadrados dos ícones |
| Verde #10B981 · Âmbar #F59E0B · Vermelho #EF4444 | | só quando têm significado (estados) |

**Tipografia**: Plus Jakarta Sans. Títulos em 800, espaçamento apertado, alinhados à esquerda, só a parte principal a roxo. Nada de letras arredondadas nem caixas coloridas inclinadas.

## Hashtags
3 por legenda, ligadas ao tema. Base: #festr #comissaodefestas #festaspopulares. Outras: #arraial #bilheteira #tesouraria #voluntariado.

## Redes e calendário (decisões do Mauro)
- **Facebook e Instagram**, conta festr.pt. Sem LinkedIn nem TikTok.
- **2 publicações por semana: quarta e sábado às 10:30 (Lisboa)** (decisão de 08/12/2026). A MLDEV publica seg/qua/sex às 10:00 e o Restr ter/qui às 10:30.
- Legendas: tom profissional, **sem emojis**, listas com pontos ou números, 3 hashtags, uma pergunta às comissões em algumas publicações.
- **Sem travessões** (— ou –) em imagens, títulos, descrições, alt text e scripts (decisão de 08/12/2026, igual à MLDEV e ao Restr).
- Fotografias de banco (Pixabay/Pexels) de festas, arraiais, recintos e comida de festa: autorizadas (08/12/2026), pelo menos 1 por semana. Sem caras em grande plano, sem marcas, sem texto legível, nada de Natal ou neve.

## Publicação pelo ERP (desde 08/12/2026)
- O ERP (app.mldev.pt, página Marketing) tem a marca **Festr** (slug `festr`, cor #6C63FF, redes Facebook e Instagram, fila `festr/`).
- O ERP lê `festr/erp/fila.json` de hora a hora e importa `festr/imagens/semana-NN/descricoes.json` (chave `festr/semana-NN/post-XX`).
- **Nunca** escrever em `erp/fila.json` (MLDEV) nem em `restr/` (Restr).
- Enquanto as contas do Festr não estiverem ligadas no ERP (Marketing → Marcas e redes → Festr → ligar a página do Facebook e o Instagram), as publicações ficam agendadas mas não saem: avisar o Mauro.
