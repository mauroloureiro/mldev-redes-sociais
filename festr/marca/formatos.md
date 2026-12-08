# Festr: catálogo de formatos (variar sempre)

Visual próprio do Festr: claro, sóbrio e profissional, com roxo #6C63FF e azul-escuro #1A1A2E (não se confunde com a MLDEV, azul e Montserrat, nem com o Restr, laranja e bordô).
Kit técnico: `festr/scripts/kit_festr.py` (`C`, `TEMAS`, `fundo()`, `logo()`, `topo()`, `rodape()`, `etiqueta()`, `cta_pill()`, `ecra()`, `icone()`, `foto_bg()`, `render()`).

## Foco nas comissões (obrigatório)
- Cada publicação parte de uma situação real de uma festa popular e mostra a funcionalidade do Festr que a resolve. A comissão tem de pensar "isto acontece-nos".
- O título fala da situação ou do resultado; a funcionalidade vai no subtítulo, no ecrã mostrado ou no último slide.
- Sem números inventados: para quantificar, usar perguntas ("Quanto ficou na caixa do bar no sábado?").
- Situações de partida: fila no bar e trocos à mão; senhas e bilhetes de papel; à entrada não se sabe se o bilhete já entrou; a cozinha não sabe que pedido sai primeiro; o tesoureiro passa a noite a somar talões; a caixa não bate certo no fim do dia; patrocinadores que prometeram e ainda não pagaram; encomendas de doces num caderno; stock que acaba a meio da noite; rede que falha no recinto; voluntários que mexem onde não devem; papéis do fecho espalhados.

## Regras visuais
- Fundos: claro (#F5F5FA com mancha roxa), escuro (#15152A) e roxo (#6C63FF). **Nunca o mesmo fundo em duas publicações seguidas.**
- Títulos: Plus Jakarta Sans 800, alinhados à esquerda, ≥ 64 px, só a parte principal a roxo (`<b>` dentro do `h1`). Etiqueta em maiúsculas por cima do título com `etiqueta()` (quadrado roxo, sem travessão).
- Topo: `topo()` (logótipo à esquerda, botão "Demonstração gratuita" à direita) ou só o logótipo.
- Rodapé: `rodape(completo=True)` ("Peça a sua demonstração gratuita em festr.mldev.pt · Feito em Portugal") em **no máximo 1 publicação por semana**; na outra, `rodape()` só com o site.
- Ecrãs da app: **só capturas reais** de `festr/marca/app/` com `ecra()`, limpas, sem barras do Android e sem moldura de tablet. Grandes, podem sair pela margem direita ou de baixo, ou inclinadas (rot 4 a 8 graus). Ver cuidados de cada captura em `base.md`.
- Ícones de linha roxos em quadrados lilás (`icone()`); cartões brancos com contorno fino (#E4E4EE).
- Fotografias: com `foto_bg()` escurecida (o texto manda). Festas, arraiais, recintos, bancas, comida de festa. Sem caras em grande plano, marcas, texto legível, Natal ou neve.
- Sem travessões (`—` ou `–`) e sem emojis nas imagens.

## Formatos
| Código | Formato | Ideia |
|---|---|---|
| FS1 | Ecrã em destaque | Título à esquerda em cima, captura grande a sair pela direita ou por baixo. |
| FS2 | Pormenor do ecrã | Zoom num pedaço de uma captura (contadores da Cozinha, tipos de bilhete, papel 58/80 mm) com legenda curta. |
| FS3 | Foto de ambiente | Fotografia escurecida de uma festa com a situação em grande e a solução numa linha (pode levar um ecrã pequeno). |
| FS4 | Pergunta / sondagem | Pergunta grande às comissões com opções A, B, C (e D) em cartões, para comentar. |
| FS5 | Antes / Depois | Comparação lado a lado: o papel e o caderno contra o Festr (só texto e ícones, ou com um ecrã real). |
| FS6 | Passos numerados | 3 ou 4 passos de uma tarefa (abrir a caixa, vender, fechar o dia). |
| FS7 | Carrossel "uma noite de festa" (4 a 6 slides) | Hora a hora: cada slide uma situação e o ecrã que a resolve; último slide com CTA. |
| FS8 | Perguntas frequentes | 3 ou 4 perguntas curtas com resposta de uma linha (só com factos do `base.md`). |
| FS9 | Tipografia pura | Uma frase forte ou pergunta, gigante, sem aparelho nem foto. |
| FS10 | Lista em cartões | 4 a 6 cartões com ícone e uma linha cada (módulos, alertas, perfis…). |
| FS11 | Estados coloridos | Os estados reais da app (BILHETE VÁLIDO / JÁ UTILIZADO / INVÁLIDO; paga / parcial / pendente) com as cores de estado. |

## Regras de variedade (obrigatórias)
1. 2 publicações por semana (quarta e sábado às 10:30), com formatos diferentes entre si e diferentes dos da semana anterior.
2. Pelo menos 1 publicação com captura da app e pelo menos 1 com fotografia por semana (pode ser a mesma).
3. Pelo menos 1 carrossel (FS7) a cada 3 semanas.
4. Pelo menos 1 publicação de interação (FS4, ou pergunta no fim da legenda) a cada 2 semanas.
5. Variar fundo, posição do título, captura e fotografia. Comparar com as últimas 6 publicações de `festr/historico.md` e refazer se parecerem da mesma família.
6. Legendas: abrir de formas diferentes (situação da festa, pergunta, frase curta) e variar o CTA ("Peça uma demonstração gratuita", "Marque a demonstração da vossa comissão", "Veja o Festr a funcionar").

## Carrosséis
- Um PNG por slide (`post-XX-tema-1.png`, `-2.png`, …) e todos em `images`, pela ordem. O ERP publica no Facebook e no Instagram como carrossel.
