# Processo mensal automático: publicações do Festr

Desde 24/12/2026 corre **uma vez por mês, no dia 20** às 09:12 (Lisboa), como tarefa agendada do Claude (modelo Opus 5.6). Gera de uma vez
as publicações de **todas as semanas do mês seguinte**: 2 por semana, quarta e sábado às 10:30 (Lisboa), e entrega-as ao ERP pela fila
própria do Festr. As semanas 01 a 03 (dezembro de 2026) foram feitas semana a semana.

**Período de cada execução** (semanas inteiras, de segunda a domingo): da semana a seguir à última de `festr/historico.md` até à semana
que contém o último dia do mês seguinte ao da execução. Exemplos: a 24/12/2026, semana-04 (28/12 a 03/01) até semana-08 (25/01 a 31/01);
a 20/01/2027, de 01/02 até à semana de 22/02 a 28/02. Cada semana continua a ter a sua pasta `festr/imagens/semana-NN/`, o seu
`descricoes.json` e o seu script `festr/scripts/semanaNN.py`.

O ERP (app.mldev.pt, página Marketing, marca Festr) lê `festr/erp/fila.json` de hora a hora, descarrega as imagens de
`festr/imagens/semana-NN/` e agenda as publicações no Facebook e no Instagram do Festr. Cada publicação só é importada uma vez
(chave `festr/semana-NN/post-XX`), por isso nunca se reescreve uma semana já entregue.

## Separação de marcas (obrigatório)
- Trabalhar só dentro de `festr/`. Para fotografias: `fotos/pedidos.json` (slugs `festr-…`) e `fotos_usadas.json` (com `"marca": "festr"`).
- **Nunca** escrever em `erp/fila.json`, `historico.md`, `PROCESSO.md`, `marca/`, `imagens/` ou `scripts/semana*.py` da raiz (MLDEV), nem em `restr/` (Restr).

## Passos

1. **Verificações iniciais**
   - Semanas do período (ver acima), numeradas a seguir à última de `festr/historico.md`. Numeração das publicações também própria e seguida (post-01, post-02…).
   - Uma semana que já esteja em `festr/erp/fila.json` ou que já tenha `festr/imagens/semana-NN/descricoes.json` com essas datas não se refaz (não duplicar). Se todas já existirem, termina e avisa.
   - Antes de começar, planeia o mês inteiro numa tabela (semana, data, formato, fundo, foto, captura, tema, título) e confirma as regras de variedade em toda a sequência, incluindo as últimas 6 publicações de `festr/historico.md`.

2. **Escolher 2 temas e 2 formatos por semana**
   - Lê `festr/marca/base.md` (factos: usar só estes), `festr/marca/formatos.md` (formatos FS1 a FS11 e regras de variedade, obrigatórias) e `festr/historico.md` (inclui os 31 temas dos lotes feitos antes do ERP: não repetir).
   - Uma situação de festa e uma funcionalidade por publicação.

3. **Fotografias** (pelo menos 1 das 2 publicações de cada semana; fazer os pedidos do mês todos de uma vez)
   1. Escreve em `fotos/pedidos.json` um pedido por publicação: `[{"slug": "festr-post-NN", "query": "pesquisa em inglês, 2 a 4 palavras", "n": 6}]` (ex.: "summer fair night stalls", "outdoor festival crowd night", "grilled sardines plate"). Se o ficheiro tiver pedidos de outra marca pendentes, acrescenta sem apagar. Commit e push só desse ficheiro.
   2. O workflow `.github/workflows/fotos.yml` grava `fotos/candidatas/<slug>/NN.jpg` + `meta.json` (commit "Fotos candidatas"). Espera com `git pull` a cada 20 s, até cerca de 6 min. Sem pasta: tenta outra pesquisa com novo slug (`festr-post-NN-b`).
   3. Abre as candidatas e escolhe. Rejeita caras em grande plano, pessoas identificáveis, marcas e logótipos, texto legível, Natal e neve, fotos fracas. Nada sem relação com uma festa.
   4. Usa com `foto_bg()` de `kit_festr.py` e regista em `fotos_usadas.json` (slug, semana `festr/semana-NN`, fonte, autor, link, licença, `"marca": "festr"`). Não repetir fotos (de nenhuma marca).
   5. No fim, apaga só `fotos/candidatas/festr-*` e tira os teus pedidos de `fotos/pedidos.json` (fica `[]` se não houver outros).
   - Sem fotos aproveitáveis: faz sem foto e avisa.

4. **Gerar imagens**
   - Cria `festr/scripts/semanaNN.py` com `from kit_festr import *` (o kit acrescenta `scripts/` ao caminho para o técnico). Desenha cada publicação de raiz segundo o formato escolhido.
   - Ecrãs da app: só `ecra('<captura>')` com as capturas de `festr/marca/app/` (lista e cuidados em `base.md`). Sem moldura de tablet e sem barras do Android. Não inventar ecrãs.
   - **Nível visual e legendas**: segue as secções "Nível visual" e "Legendas" de `formatos.md`. Antes de desenhar, abre os PNG das semanas 04 a 08 e trabalha a esse nível, com ideias novas (não copiar composições).
   - Logótipo: `logo()`/`topo()` (símbolo em `festr/marca/logos/`).
   - `python3 festr/scripts/semanaNN.py` → `festr/imagens/semana-NN/` (PNG 1080×1080; carrosséis com um PNG por slide).
   - **Abre cada PNG e verifica**: sem sobreposições nem cortes, logótipo visível, texto legível no telemóvel e mais forte do que a foto, sem "TESTE GERAL" à vista, sem endereços Bluetooth. As publicações de cada semana claramente diferentes entre si, das da semana anterior e das últimas 6. Corrige e volta a gerar até estar limpo.

5. **Descrições** em `festr/imagens/semana-NN/descricoes.json`:
   ```json
   {"post-01-tema": {"titulo": "...", "tema": "...", "formato": "FS4 Pergunta / sondagem", "date": "2026-12-09T10:30:00+00:00",
     "images": ["post-01-tema.png"], "alt": "...", "instagram": "...", "facebook": "..."}}
   ```
   - `date` às 10:30 de Lisboa: `+00:00` no inverno, `+01:00` no verão. Carrosséis: `alts` (um por slide).
   - Instagram: CTA "demonstração gratuita" com "link na bio" (redação variável) + 3 hashtags.
   - Facebook: link `https://festr.mldev.pt/#form-section` (o ERP troca-o por um link com UTM) + 3 hashtags.
   - **Sem telefone, sem emojis, sem `linkedin`, sem `tiktok`.** Trata as comissões por "vocês"; CTA com "Peça". Sem números inventados nem preços.

6. **Sem travessões**: procura `—` e `–` em `descricoes.json` e no script da semana e corrige antes do push.

7. **Entrega**
   - Commit e push para `main` das imagens, do script e do `descricoes.json`. Confirma que os links raw (`https://raw.githubusercontent.com/mauroloureiro/mldev-redes-sociais/main/festr/imagens/semana-NN/...`) devolvem 200.
   - Acrescenta todas as `"semana-NN"` do mês a `festr/erp/fila.json` (o ERP só olha para as últimas 8), atualiza `festr/historico.md` (número, datas, formato, fundo, foto, captura, tema, título, e as notas para o mês seguinte) e faz push.
   - O ERP importa dentro de 1 hora. Se as contas do Festr ainda não estiverem ligadas no ERP, as publicações ficam agendadas e não saem: lembra o Mauro.
   - **Refazer uma semana já importada** (só com pedido do Mauro): dar nomes novos às imagens e às chaves (ex.: `post-05-tema-logo`) e acrescentar `"substitui": "festr/semana-NN/post-05-tema"` (a chave antiga). O ERP (desde 22/12/2026) atualiza a publicação que já tinha (imagens, textos e data) em vez de criar outra. Só funciona na mesma semana e se ainda não tiver saído.

8. **Resumo ao Mauro**: envia as imagens e um resumo curto em tabela (data, título, formato), por ordem de publicação. Se algo falhar, avisa com o motivo.
