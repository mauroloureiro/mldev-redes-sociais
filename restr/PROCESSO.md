# Processo semanal automático: publicações do Restr

Corre todas as **segundas-feiras de manhã** (Lisboa) como tarefa agendada do Claude. Gera as 2 publicações **dessa semana**
(terça e quinta às 10:30, hora de Lisboa) e entrega-as ao ERP pela fila própria do Restr. Primeira execução: segunda 07/12/2026 (semana-01: 08 e 10/12).

O ERP (app.mldev.pt, página Marketing, marca Restr) lê `restr/erp/fila.json` de hora a hora, descarrega as imagens de
`restr/imagens/semana-NN/` e agenda as publicações no Facebook e no Instagram do Restr. Cada publicação só é importada uma vez
(chave `restr/semana-NN/post-XX`), por isso nunca se reescreve uma semana já entregue.

## Separação de marcas (obrigatório)
- Trabalhar só dentro de `restr/`. Para fotografias: `fotos/pedidos.json` (slugs `restr-…`) e `fotos_usadas.json` (com `"marca": "restr"`).
- **Nunca** escrever em `erp/fila.json`, `historico.md`, `PROCESSO.md`, `marca/`, `imagens/` ou `scripts/semana*.py` da raiz (são da MLDEV).
- Não falar dos serviços da MLDEV nem dizer que o Restr é da MLDEV.

## Passos

1. **Verificações iniciais**
   - Número da semana: a seguir à última de `restr/historico.md` (a primeira é semana-01). Numeração das publicações também própria (post-01, post-02…).
   - Se a semana já estiver em `restr/erp/fila.json` ou já existir `restr/imagens/semana-NN/descricoes.json` com datas desta semana, termina e avisa (não duplicar).

2. **Escolher 2 temas e 2 formatos**
   - Lê `restr/marca/base.md` (factos: usar só estes), `restr/marca/formatos.md` (formatos R1 a R11 e regras de variedade, obrigatórias) e `restr/historico.md`.
   - Na semana-01: post-01 apresenta o Restr (o que é e para quem), post-02 uma dor e a funcionalidade que a resolve. Daí em diante, uma dor e uma funcionalidade por publicação, sem repetir o histórico.
   - Olha para as referências em `restr/marca/referencias/` antes de desenhar.

3. **Fotografias** (pelo menos 1 das 2 publicações)
   1. Escreve em `fotos/pedidos.json` um pedido por publicação: `[{"slug": "restr-post-NN", "query": "pesquisa em inglês, 2 a 4 palavras", "n": 6}]` (ex.: "restaurant kitchen orders", "cafe terrace tables", "portuguese food plate"). Se o ficheiro tiver pedidos da MLDEV pendentes, acrescenta sem apagar. Commit e push só desse ficheiro.
   2. O workflow `.github/workflows/fotos.yml` grava `fotos/candidatas/<slug>/NN.jpg` + `meta.json` (commit "Fotos candidatas"). Espera com `git pull` a cada 20 s, até cerca de 6 min. Sem pasta: tenta outra pesquisa com novo slug (`restr-post-NN-b`).
   3. Abre as candidatas e escolhe. Rejeita caras em grande plano, pessoas identificáveis, marcas e logótipos, texto legível, fotos fracas. Nada sem relação com o tema.
   4. Usa com `foto_bg()` ou `foto_recorte()` de `kit_restr.py` e regista em `fotos_usadas.json` (slug, semana `restr/semana-NN`, fonte, autor, link, licença, `"marca": "restr"`). Não repetir fotos (de nenhuma marca).
   5. No fim, apaga só `fotos/candidatas/restr-*` e tira os teus pedidos de `fotos/pedidos.json` (fica `[]` se não houver outros).
   - Sem fotos aproveitáveis: faz sem foto e avisa.

4. **Gerar imagens**
   - Cria `restr/scripts/semanaNN.py` com `from kit_restr import *` (o kit acrescenta `scripts/` ao caminho para o técnico). Desenha cada publicação de raiz segundo o formato escolhido.
   - Ecrãs da app: só `tablet('<captura>')` com as capturas de `restr/marca/app/` (sala, menu-mesa, novo-pedido, conta, bebidas, quantas-pessoas, cozinha, qr-codes, gestao, produtos, categorias, utilizadores, zonas, relatorios, modo-edicao, adicionar-elemento, nova-mesa). Não inventar ecrãs.
   - `python3 restr/scripts/semanaNN.py` → `restr/imagens/semana-NN/` (PNG 1080×1080; carrosséis com um PNG por slide).
   - **Abre cada PNG e verifica**: sem sobreposições nem cortes, logótipo do Restr visível, texto legível no telemóvel e mais forte do que a foto, nenhum QR legível, nenhum "470h". As 2 publicações claramente diferentes entre si e das últimas 6. Corrige e volta a gerar até estar limpo.

5. **Descrições** em `restr/imagens/semana-NN/descricoes.json`:
   ```json
   {"post-01-tema": {"titulo": "...", "tema": "...", "formato": "R1 Montra", "date": "2026-12-08T10:30:00+00:00",
     "images": ["post-01-tema.png"], "alt": "...", "instagram": "...", "facebook": "..."}}
   ```
   - `date` às 10:30 de Lisboa: `+00:00` no inverno, `+01:00` no verão. Carrosséis: `alts` (um por slide).
   - Instagram: CTA "reunião gratuita" com "link na bio" (redação variável) + "+351 231 109 068 (chamada para a rede fixa nacional)" + cerca de 7 hashtags do Restr.
   - Facebook: link `https://restr.mldev.pt/#form` (o ERP troca-o por um link com UTM) + telefone + 2 hashtags.
   - **Sem `linkedin`.** `tiktok` só em publicações com vídeo (1 MP4 em `images`).
   - Variar as aberturas e o CTA. Trata por "tu". Sem números inventados nem preços.

6. **Sem travessões**: procura `—` e `–` em `descricoes.json` e no script da semana e corrige antes do push.

7. **Entrega**
   - Commit e push para `main` das imagens, do script e do `descricoes.json`. Confirma que os links raw (`https://raw.githubusercontent.com/mauroloureiro/mldev-redes-sociais/main/restr/imagens/semana-NN/...`) devolvem 200.
   - Acrescenta `"semana-NN"` a `restr/erp/fila.json`, atualiza `restr/historico.md` (número, datas, formato, fundo, foto, tema, título) e faz push.
   - O ERP importa dentro de 1 hora. Se as contas do Restr ainda não estiverem ligadas no ERP, as publicações ficam agendadas e não saem: lembra o Mauro.

8. **Resumo ao Mauro**: envia as imagens e um resumo curto (títulos, formatos, datas). Se algo falhar, avisa com o motivo.
