# Processo mensal automático: publicações MLDEV

Desde 24/12/2026 (pedido do Mauro) corre **uma vez por mês, no dia 20** às 07:45 (Lisboa), como tarefa agendada do Claude (modelo Opus 5.6).
Gera de uma vez as publicações de **todas as semanas do mês seguinte** (3 por semana: seg, qua e sex às 10:00, hora de Lisboa, ou o ritmo do plano do mês) e entrega-as ao **ERP da MLDEV** (página Marketing).

**Período de cada execução** (semanas inteiras, de segunda a domingo): da semana a seguir à última de `historico.md` até à semana que contém o último dia do mês seguinte ao da execução.
Exemplo: a 20/01/2027, da semana de 01/02 até à semana de 22/02 a 28/02. Cada semana continua a ter a sua pasta `imagens/semana-NN/`, o seu `descricoes.json` e o seu script `scripts/semanaNN.py`.
As semanas 13 a 17 (28/12/2026 a 29/01/2027) foram feitas todas a 24/12/2026.

Desde 01/11/2026 já não se usa o Buffer. O ERP lê `erp/fila.json` deste repositório de hora a hora, descarrega as imagens e agenda
as publicações no calendário: publica sozinho no Facebook, no Instagram e no **perfil pessoal do Mauro no LinkedIn** (desde 21/12/2026, se estiver ligado no ERP)
e envia à equipa o texto da **página da MLDEV no LinkedIn** à hora marcada, para publicar à mão.
Cada publicação só é importada uma vez (chave `semana-NN/post-XX-…`), por isso nunca se reescreve uma semana já entregue.

## Plano de janeiro de 2027 (textos com a mensagem nova, v3, aprovados pelo Mauro a 22/12/2026)

**Já feito a 24/12/2026** (semanas 14 a 17). Fica aqui como referência e modelo para planos futuros (`marca/plano-AAAA-MM.md`).

De **4/1 a 29/1/2027** (4 semanas) **não escolhas temas nem formatos**: segue `marca/plano-2027-01.md` à letra (temas, formatos, títulos, textos, briefs das fotos).
- Nessas semanas há **4 publicações** por semana, nas datas e horas do plano: seg 10:00 imagem ou carrossel; qua 12:30 carrossel; qui 08:30 publicação no LinkedIn pessoal; sex 12:00 reel.
- Se o ERP não aceitar uma publicação sem imagem (quinta) ou um reel (sexta), gera uma imagem simples no estilo da semana para essa publicação e avisa o Mauro no resumo.
- As regras de variedade de `marca/formatos.md` e a escolha de temas pelo `historico.md` ficam suspensas nessas 4 semanas; tudo o resto (fotos, verificações, sem travessões, entrega ao ERP, histórico) mantém-se.
- **Reels:** só publiques um MP4 que termine com «Um programa de gestão só para a tua empresa.» Se terminar com outra frase, é a versão antiga: não o publiques e avisa o Mauro.
- **Quinta:** o ERP aceita publicações sem imagem no LinkedIn. Deixa `images` vazio, preenche só `linkedin_perfil` e deixa `instagram`, `facebook` e `linkedin` vazios (""). As stories e a sondagem de 28/1 são feitas à mão pelo Mauro: não as cries e lembra-o no resumo.
- **Sexta (reel): este ponto manda sobre os anteriores.** Os 4 reels já estão feitos e aprovados em `marca/reels-janeiro/`. Não geres imagem nem vídeo para sexta.
  1. Em `marca/reels-janeiro/entradas-reels.json`, escolhe a entrada com a data da sexta desta semana (8/1 R1, 15/1 R2, 22/1 R3, 29/1 R4).
  2. Copia o MP4 indicado em `images` para `imagens/semana-NN/`, com o mesmo nome.
  3. Copia a entrada para `imagens/semana-NN/descricoes.json`, junto das outras publicações da semana, sem mudar textos, data nem chave. `images` leva só o MP4: nenhuma capa nem imagem ao lado, senão o ERP recusa. Mantém `{link}` tal como está.
  4. Confirma que o endereço raw do MP4 devolve 200 antes de acrescentares a semana a `erp/fila.json`.
  5. No `historico.md`, regista «Reel R1» (ou R2, R3, R4) com o título, sem gastar um número de publicação.
  6. Se a pasta ou o MP4 não existir: gera uma imagem simples no estilo da semana, deixa `linkedin_perfil` vazio (o texto fala de um vídeo) e avisa o Mauro.
- Depois de 29/1/2027 volta ao processo normal abaixo.

## Passos

1. **Verificações iniciais**
   - Se a data de hoje for anterior a 2026-11-16, termina sem fazer nada (as semanas até 13/11 já estão tratadas).
   - Lê `erp/fila.json` e `historico.md` e faz a lista das semanas do período (ver acima). Uma semana que já lá esteja (ou que já tenha `imagens/semana-NN/descricoes.json` com essas datas) não se refaz. Se todas já existirem, termina e avisa.
   - Se houver `marca/plano-AAAA-MM.md` para o mês, segue-o à letra e salta o passo 2.
   - **Planeia o mês inteiro numa tabela** (data, tema, serviço, formato, fundo ou foto, título) antes de desenhar, e confirma as regras de variedade em toda a sequência, incluindo as últimas 6 publicações já feitas. Tem em conta feriados e datas úteis para uma PME.
   - Não uses o Buffer (nem para consultar nem para agendar).

2. **Escolher 3 temas e 3 formatos por semana**
   - Lê `marca/base.md` (identidade, factos, regras), `marca/formatos.md` (catálogo e **regras de variedade — obrigatórias**) e `historico.md` (temas e formatos já usados).
   - Escolhe 3 temas que não repitam o histórico, um por serviço diferente sempre que possível.
   - Escolhe 3 formatos **diferentes entre si e diferentes dos da semana anterior**, cumprindo as regras de `marca/formatos.md` (F1 objeto herói no máximo 1 vez a cada 2 semanas, carrossel pelo menos 1 vez a cada 2 semanas, 1 publicação de interação por semana, CTA completo no rodapé em no máximo 1 imagem).
   - Varia também fundo, composição e cor de uma publicação para a outra. O objetivo é que o feed não pareça repetitivo.
   - **Foco no cliente** (obrigatório desde 16/11/2026): cada publicação parte de uma dor/situação real de uma PME e mostra o serviço como solução. Ver `marca/formatos.md` → "Foco no cliente e fotografias".
   - **Mensagem** (obrigatória desde 22/12/2026): a solução é um programa novo feito pela MLDEV para a empresa. Segue `marca/base.md` → "Mensagem em vigor", mesmo que publicações antigas digam outra coisa.
   - Regras: nunca nomear projetos nem clientes; usar só os factos confirmados em `marca/base.md`; tratar por "tu" (LinkedIn institucional).

3. **Gerar imagens**
   - Cria `scripts/semanaNN.py` (NN = número da semana). Usa `scripts/kit.py` para fontes, logótipo, texturas e `render()`; exemplos técnicos: `scripts/semana06.py` (F9 conversa, F2 carrossel, F6 pergunta) e `scripts/exemplo_f1.py` (F1 objeto herói). **Não copies os layouts** — desenha cada publicação de raiz segundo o formato escolhido.
   - **Fotografias** (automático via GitHub Actions, autorizado pelo Mauro a 15/11/2026): pelo menos 2 das 3 publicações com foto de fundo ligada ao tema.
     0. Faz os pedidos do mês todos de uma vez. O ficheiro é partilhado com o Restr e o Festr: acrescenta e retira só os teus pedidos (`post-…`) e apaga só as tuas pastas de `fotos/candidatas/`. Mal as candidatas cheguem, copia-as para fora do repositório e limpa logo (os scripts leem-nas com a variável `MLDEV_FOTOS`).
     1. Escreve em `fotos/pedidos.json` um pedido por publicação: `[{"slug": "post-NN", "query": "pesquisa em inglês, 2–4 palavras", "n": 6}]`, faz commit e push (só esse ficheiro).
     2. O workflow `.github/workflows/fotos.yml` corre sozinho, pesquisa (Pixabay com o secret `PIXABAY_API_KEY`; sem ele, Pexels; sem nenhum, Openverse) e faz commit de `fotos/candidatas/<slug>/NN.jpg` + `meta.json`. Espera com `git pull` a cada 20 s, até ~6 min (commit "Fotos candidatas"). Se um slug não tiver pasta, a pesquisa não deu nada: tenta outra query (novo slug, ex. `post-NN-b`).
     3. **Abre as candidatas e escolhe** a que encaixa no tema. Rejeita: pessoas reais identificáveis ou figuras públicas, caras em grande plano, fardas/militares, documentos ou ecrãs com nomes/texto legível, logótipos e marcas, fotos de má qualidade ou com ar amador. Se nenhuma servir, faz novo pedido ou usa fundo sem foto.
     4. Usa a foto escolhida com `foto_bg(caminho, estilo)` de `kit.py` (exemplo técnico em `scripts/exemplo_foto.py`) e acrescenta-a a `fotos_usadas.json` (slug, fonte, autor, link, licença) para não repetir.
     5. Antes do push final, confirma que já não há candidatas nem pedidos teus no repositório.
   - `render(posts, pasta, h=1350)` e `foto_bg(..., h=1350, recorte=(x0,y0,x1,y1))` fazem imagens 4:5 e recortes (para tirar caras ou marcas do enquadramento).
   - Numeração das publicações continua a partir do histórico. Carrosséis: um PNG por slide (`post-XX-tema-1.png`, `-2.png`, …).
   - `python3 scripts/semanaNN.py` → `imagens/semana-NN/`.
   - **Abre cada PNG e verifica**: sem sobreposições nem quebras estranhas, nada cortado, logótipo visível, legível no telemóvel, **texto claramente mais destacado do que a foto** (nenhuma palavra se perde no fundo). Verifica também que as 3 publicações parecem claramente diferentes entre si e das últimas 6. Corrige e volta a gerar até estar limpo.

4. **Descrições** em `imagens/semana-NN/descricoes.json` (mesma estrutura JSON da semana 6, mas texto variado — ver regra 9 de `marca/formatos.md`).
   O ERP lê este ficheiro tal como está, por isso cada publicação tem de ter: `titulo`, `tema`, `formato`, `date` (ISO com o offset de Lisboa: +00:00 no inverno, +01:00 no verão, sempre às 10:00 de Lisboa), `images` (nomes dos PNG da pasta, pela ordem do carrossel), `alt`/`alts`, `instagram`, `facebook`, `linkedin`, `linkedin_perfil`.
   - Instagram: CTA com "link na bio" (redação variável) + WhatsApp + no máximo 5 hashtags.
   - Facebook: link direto https://mldev.pt/contactos + telefone + 2 hashtags.
   - LinkedIn (`linkedin`, página da MLDEV): por agora fica vazio ("") por decisão do Mauro (20/12/2026); o ERP ignora redes sem texto. O LinkedIn é só o perfil pessoal (`linkedin_perfil`).
   - LinkedIn pessoal (`linkedin_perfil`, desde 21/12/2026, publicado sozinho no perfil do Mauro Loureiro): **escrito como se fosse o Mauro a falar**, na 1.ª pessoa do singular. Mesma imagem, texto próprio (não é o texto da página reescrito). Regras em `marca/base.md` → "LinkedIn pessoal do Mauro". **Leva sempre https://mldev.pt/contactos** no fim do texto, antes das hashtags: o ERP troca-o pelo link de acompanhamento (UTM) para medir as visitas de cada publicação (decisão do Mauro, 23/12/2026). Vale também para as semanas do plano de janeiro: acrescenta o link ao texto do plano.
   - Contacto sempre: "WhatsApp +351 925 940 539" (decisão do Mauro, 20/12/2026; deixa de se usar o fixo 231 109 068).
   - altText descritivo em cada imagem (inclui o que a foto mostra).
   - **Sem travessões** (`—` ou `–`) em nenhum texto, nem nas imagens nem nas descrições (pedido do Mauro, 16/11/2026). Ver `marca/base.md`. Confirma com `python3 -c "import re,sys;t=open(sys.argv[1]).read();print(re.findall('[—–]',t))" imagens/semana-NN/descricoes.json` (tem de dar `[]`) e o mesmo para `scripts/semanaNN.py`.
   - Abre as descrições pela dor do cliente (pergunta ou situação do dia a dia), depois a solução — sem repetir o título palavra por palavra.

5. **GitHub**: `git add -A && git commit && git push` para `main`. Confirma que
   `https://raw.githubusercontent.com/mauroloureiro/mldev-redes-sociais/main/imagens/semana-NN/<ficheiro>.png` e `…/semana-NN/descricoes.json` devolvem 200.

6. **Entregar ao ERP** (só depois do passo 5 estar confirmado): acrescenta cada `"semana-NN"` do mês ao fim da lista `semanas` em `erp/fila.json` (só as que passaram a verificação; o ERP olha apenas para as últimas 8), faz commit e push.
   Confirma que `https://raw.githubusercontent.com/mauroloureiro/mldev-redes-sociais/main/erp/fila.json` já mostra a semana nova.
   O ERP importa dentro de 1 hora; as publicações aparecem no calendário da página Marketing como "Agendado".

7. **Fecho**: acrescenta a semana a `historico.md` com o tema **e o formato** (código F) de cada publicação, faz commit e push, e envia ao Mauro as imagens e um resumo curto em tabela por ordem de data (data, título, formato), com a nota de que pode alterar ou apagar as publicações no ERP (Marketing) até à hora de saída.

Se algum passo falhar numa semana (sem acesso ao GitHub, imagens com erro), não acrescentes essa semana a `erp/fila.json`, continua com as outras e avisa o Mauro com o motivo.
