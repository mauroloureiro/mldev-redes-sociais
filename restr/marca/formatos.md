# Restr: catálogo de formatos (variar sempre)

Visual próprio do Restr, que não se pode confundir com o feed da MLDEV (a MLDEV usa Montserrat em maiúsculas, azul e papel cinzento).
Kit técnico: `restr/scripts/kit_restr.py` (cores `C`, `logo()`, `simbolo()`, `tablet()`, `cta_pill()`, `foto_bg()`, `render()`).

## Referências do Mauro (02/12/2026): `restr/marca/referencias/`
- **ref-01** (fundo de cor sólida + aparelho + comida): título enorme em 2 linhas no canto superior esquerdo, subtítulo curto, aparelho inclinado com o ecrã da app ao centro, prato fotografado cortado pela margem, botão em pílula com contorno em baixo à esquerda ("Build with…") e o site em baixo à direita. Fundo de uma só cor (laranja).
- **ref-02** (faixa dividida): faixa vertical de cor à esquerda com uma palavra gigante na vertical e semitransparente, lado direito claro com o título a misturar texto fino cinzento e palavras-chave grandes a cor, aparelho a atravessar a divisão, comida desfocada a sair pelos cantos, logótipo no topo e contacto em baixo.
- O que se aproveita: hierarquia muito clara (título > aparelho > comida > CTA), uma cor dominante por publicação, comida verdadeira como contexto, aparelho com ecrã real, pílula de CTA, muito espaço.
- O que **não** se copia: o ecrã de telemóvel inventado (o Restr usa as capturas reais do tablet, `tablet()`), marcas de terceiros (Starbucks, McDonald's…), avaliações e números ("4.5", "12 min"), textos em inglês.

## Foco no cliente (obrigatório)
- Cada publicação parte de uma situação real de um restaurante, café ou bar e mostra a funcionalidade do Restr que a resolve. O dono tem de pensar "isto acontece-me".
- O título fala da dor ou do resultado; a funcionalidade vai no subtítulo, no ecrã mostrado ou no último slide.
- Sem números inventados: para quantificar, usa perguntas ("Quantos talões se perdem num sábado?").
- Dores de partida: talões de papel perdidos ou ilegíveis entre a sala e a cozinha; cliente na esplanada à espera para pedir; cozinha sem saber que mesa vem primeiro; bebidas que saem antes ou depois do tempo; juntar mesas ou mudar um grupo e a conta ficar baralhada; pedir a conta e ter de fechar a mesa só para mostrar o valor; fechar o dia sem saber o que mais se vendeu nem quanto se faturou em cada turno; vários espaços e informação espalhada; o menu muda e ninguém atualiza os papéis; empregado novo que não sabe as mesas.

## Regras visuais
- Cores: escuro `#0D0F14`, laranja `#FF6B35`/`#FF8C42`, bordô `#550000`, creme `#FFF4EC`. **Uma cor dominante por publicação** e alternar: nunca o mesmo fundo em duas publicações seguidas.
- Títulos: Poppins 800, frase normal (sem maiúsculas forçadas), ≥ 72 px. Uma palavra-chave em Fraunces itálico (laranja claro em fundo escuro, laranja escuro `#B5400F` em creme, creme ou escuro em fundo laranja).
- Logótipo do Restr sempre visível (lockup `logo()` ou símbolo). Nunca o logótipo da MLDEV.
- Ecrãs da app: **só capturas reais** de `restr/marca/app/` dentro de `tablet()` (pode recortar uma zona). Nunca desenhar ecrãs inventados nem telemóveis com UI falsa. A página do cliente (QR) não tem captura: não mostrar.
- Fotografias (comida, sala, cozinha, esplanada, balcão, mãos, ambiente): pelo menos 1 das 2 publicações da semana. Duas formas: `foto_bg()` escurecida com o texto por cima, ou `foto_recorte()` sem filtro a sair pela margem (como nas referências). Sem caras em grande plano, sem marcas ou logótipos de terceiros, sem texto legível.
- O texto manda: se alguma palavra se perde na foto, escurece mais ou troca a foto.
- Contactos nas imagens: `restr.mldev.pt`, `geral@mldev.pt`, `+351 231 109 068` com "chamada para a rede fixa nacional". CTA completo (pílula + site + telefone) em **no máximo 1 publicação por semana**; na outra, só logótipo e site.
- Sem travessões (`—` ou `–`) em imagens, títulos, descrições, alt text e scripts.

## Formatos
| Código | Formato | Ideia |
|---|---|---|
| R1 | Montra (ref-01) | Fundo de cor sólida, título enorme em cima à esquerda, tablet inclinado com o ecrã que resolve a dor, prato a sair pela margem, pílula de CTA e site em baixo. |
| R2 | Faixa dividida (ref-02) | Faixa de cor com uma palavra gigante na vertical (SALA, COZINHA, CONTA…), lado creme com título misto fino/grosso, tablet a atravessar a divisão, comida no canto. |
| R3 | Antes / Depois | Talões de papel (creme, bordo serrilhado, letra manuscrita) contra o ecrã real da app. |
| R4 | Carrossel "um turno" (4 a 6 slides) | Um sábado à noite contado hora a hora: cada slide uma situação e o ecrã que a resolve; último slide com CTA. |
| R5 | Conversa sala/cozinha | Bolhas de conversa fictícias ("Mesa 4 já pediu?") e a resposta mostrada pelo ecrã da Cozinha ou Bebidas. |
| R6 | Pergunta / sondagem | Pergunta grande a donos de restaurante com opções A/B/C para comentar. |
| R7 | Checklist do fecho do dia | Lista com vistos ("Sabes quanto faturaste ao almoço?"), boa para guardar; termina no ecrã Relatórios. |
| R8 | Mito vs realidade | Ecrã dividido: "Mito: os clientes não querem pedir pelo telemóvel." / "Realidade: …" (só com factos do site). |
| R9 | Tipografia pura | Só uma frase do site ou uma pergunta forte, gigante, sem aparelho. |
| R10 | Foto de ambiente | Fotografia escurecida de sala, esplanada ou cozinha com a dor em grande e a solução numa linha. |
| R11 | Pormenor do ecrã | Zoom num pedaço de uma captura (o cartão "Mesa 4" da Cozinha, os botões Dinheiro/MBWay/Multibanco) com uma legenda curta. |

## Regras de variedade (obrigatórias)
1. 2 publicações por semana (terça e quinta às 10:30), com formatos diferentes entre si e diferentes dos da semana anterior.
2. R1 e R2 (os das referências) no máximo 1 por semana e nunca o mesmo duas semanas seguidas.
3. Pelo menos 1 carrossel (R4) a cada 3 semanas.
4. Pelo menos 1 publicação de interação (R6, ou pergunta no fim de outro formato) a cada 2 semanas.
5. Variar fundo, posição do título, aparelho e fotografia. Comparar com as últimas 6 publicações de `restr/historico.md` e refazer se parecerem da mesma família.
6. Descrições: abrir de formas diferentes (situação de serviço, pergunta, frase curta); variar o CTA ("Marca uma reunião", "Fala connosco", "Vamos conversar sobre o teu restaurante") e os emojis.

## Carrosséis
- Um PNG por slide (`post-XX-tema-1.png`, `-2.png`, …) e todos em `images`, pela ordem. O ERP publica no Facebook e no Instagram como carrossel.

## TikTok
- Só vídeo (9:16, MP4). As publicações de imagem não vão para o TikTok (não pôr o campo `tiktok`).

## Qualidade (desde 24/12/2026, obrigatório)
O objetivo é que cada publicação pareça feita por um bom estúdio, não por um modelo. Antes de entregar, cada imagem e cada descrição passam por estes pontos.

### Imagem
- **Um só ponto de foco** por imagem: o título, o ecrã ou a foto manda; o resto apoia. Se tudo tem o mesmo peso, corta elementos.
- **Ecrãs legíveis no telemóvel**: recorta e amplia a zona da captura que interessa (`tablet(..., recorte=...)`) para o texto da app ficar com pelo menos 14 px na imagem final. Nunca um ecrã inteiro minúsculo.
- **Comida e ambiente com força**: quando há foto, ocupa pelo menos um terço da imagem, com boa luz e recorte cuidado (prato a sair pela margem, círculo grande, faixa inteira). Nada de fotos pequenas a fazer de enfeite.
- **Margens e alinhamentos**: margem de segurança de 64 a 72 px; títulos, texto e botões alinhados pela mesma linha; espaço vazio de propósito.
- **Hierarquia tipográfica**: título ≥ 72 px, texto de apoio 28 a 36 px, nada abaixo de 20 px (exceto a nota "chamada para a rede fixa nacional"). No máximo 2 frases de texto além do título.
- **Variar a composição** dentro do mesmo formato: posição do título, ângulo do tablet, lado da foto, cor de fundo. Duas publicações seguidas nunca com o mesmo esqueleto.
- **Teste do telemóvel**: vê cada PNG reduzido a 360 × 360; se o título não se lê de relance ou a imagem parece cheia, refaz.
- **Segunda opinião**: no fim, pede a um subagente que não viu o trabalho para avaliar cada imagem (foco, legibilidade, cortes, sobreposições, se parece amador) e corrige o que ele apontar.

### Descrição
- **Primeira linha é o gancho** (até cerca de 125 carateres, é o que aparece antes do "mais"): uma cena concreta de serviço, uma pergunta ou uma frase curta e forte. Nunca começar por "O Restr…".
- **Uma cena, uma dor, uma funcionalidade**: conta a situação como quem a viveu (hora, mesa, o que correu mal), depois mostra como o Restr resolve. Não listar todas as funcionalidades.
- **Frases curtas e parágrafos de 1 a 3 linhas**, linguagem de quem trabalha em restauração, sem jargão de marketing ("solução inovadora", "revolucionar", "otimizar").
- **Emojis com conta**: 2 a 4 no Instagram, a marcar o ritmo; 0 a 1 no Facebook.
- **Facebook mais curto** do que o Instagram (3 a 5 frases antes do CTA), não uma cópia.
- **Alt text**: descreve o que se vê, por ordem de importância, sem repetir a descrição.
- Lê a descrição em voz alta: se soa a anúncio genérico, reescreve.
