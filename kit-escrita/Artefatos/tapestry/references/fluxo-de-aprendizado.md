# Fluxo de Aprendizado Automático (Fase 3)

Este documento detalha o algoritmo que torna a Tapestry uma base "que aprende
sozinha". Execute esta passagem sempre que um trecho de ficção for produzido,
continuado ou revisado dentro de um projeto com pasta `tapestria/` — mesmo que
o usuário não peça explicitamente.

A passagem deve ser rápida e direta: não é necessário anunciar cada micro-passo
ao usuário. No final, um resumo curto do que foi atualizado é suficiente (ou
nada, se nada relevante mudou) — exceto contradições, que **sempre** devem ser
comunicadas.

## Passo 1 — Releitura analítica

Releia o trecho recém-produzido/revisado com a pergunta: "que fatos sobre o
universo este trecho estabelece, confirma ou contradiz?" Ignore prosa/estilo —
foco em fatos verificáveis: quem, o quê, onde, quando, por quê, com que regras.

## Passo 2 — Lista de candidatos

Monte uma lista mental (não precisa ser exposta ao usuário) de candidatos a
entidades novas ou atualizadas, separados por tipo:

- **Personagens**: nomes próprios mencionados, novos ou já conhecidos, com
  qualquer característica nova (física, personalidade, histórico, relação,
  segredo, voz).
- **Lugares**: nomes de locais, geografia, distâncias, clima, descrições.
- **Facções/organizações**: grupos, hierarquias, objetivos, membros.
- **Regras do mundo**: magia, tecnologia, leis físicas alternativas, costumes,
  religião, política — qualquer "isto é assim no nosso mundo" implícito ou
  explícito.
- **Linha do tempo**: eventos com posição temporal (mesmo relativa: "há vinte
  anos", "no dia seguinte").
- **Fios narrativos**: algo é plantado (um objeto, uma pergunta, um mistério,
  uma habilidade mencionada mas não usada) ou pago (uma promessa anterior é
  resolvida/explicada/usada).

## Passo 3 — Resolução por candidato

Para cada candidato, verifique se já existe ficha correspondente em
`tapestria/` (use `_indice-geral.md` para localizar rapidamente em projetos
grandes).

### Caso A — Ficha não existe (entidade nova)

1. Copie o modelo apropriado de `assets/` para a pasta certa, nomeando o
   arquivo conforme a convenção (`references/estrutura-da-base.md`).
2. Preencha **somente** o que o trecho efetivamente estabelece. Campos sem
   informação ficam em branco ou recebem `(não estabelecido ainda)` — nunca
   invente para completar.
3. Marque `primeira_aparicao` com a referência do trecho atual.
4. Adicione uma linha em `_indice-geral.md` (ou agende
   `scripts/atualizar_indice.py`).
5. Registre em `_registro-de-alteracoes.md`.

**Exemplo**: o trecho introduz "Davi Quental, um homem magro de barba rala que
falava pouco". Não existe `personagens/davi-quental.md` → cria o arquivo com
seção "Aparência física" preenchida com essa descrição e o resto em branco.

### Caso B — Ficha existe, informação nova e compatível

1. Adicione a informação na seção correta da ficha existente, com a citação
   de origem entre parênteses.
2. Atualize `ultima_atualizacao`.
3. Se o status mudou (ex.: personagem morre, facção é dissolvida), atualize o
   campo `status` no frontmatter.
4. Registre em `_registro-de-alteracoes.md`.

**Exemplo**: a ficha de Ísis já existia; o novo trecho revela "ela nunca conta
que sabe nadar". Adicione essa frase em "Personalidade" ou "Segredos" (o que
fizer mais sentido), citando o capítulo atual.

### Caso C — Ficha existe, informação contradiz o registrado

1. **Não sobrescreva** o campo existente.
2. Adicione uma entrada em `_pendencias-de-revisao.md` no formato mostrado em
   `references/estrutura-da-base.md`, com as duas versões e suas origens.
3. Avise o usuário em texto, de forma breve (1-3 linhas), citando a
   contradição específica — não espere até o final de uma sessão longa para
   mencionar.
4. Não bloqueie o trabalho: continue normalmente, apenas deixe o registro para
   decisão posterior.

**Exemplo de aviso ao usuário**:
> Detectei uma possível inconsistência: a ficha da Ísis registra olhos
> castanhos (Cap. 1), mas este trecho descreve "olhos verdes" (Cap. 14). Anotei
> em `_pendencias-de-revisao.md` — me avisa se foi intencional (ex.: efeito
> mágico) pra eu documentar o motivo, ou se é pra eu corrigir o texto.

### Caso D — Mudança intencional de estado (não é contradição)

Personagens mudam: morrem, são transformados, mudam de lado. Isso não é
contradição, é progressão. Distinga pelo contexto narrativo (ex.: "Davi morreu
no Cap. 20" não contradiz "Davi está vivo no Cap. 5" — é desenvolvimento).
Nesses casos:

1. Atualize `status` no frontmatter (ex.: `viva` → `morta`).
2. Mantenha o histórico anterior na ficha (não delete a seção "Personalidade"
   antiga) — apenas adicione uma nota indicando a mudança e quando ocorreu.
3. Registre em `_registro-de-alteracoes.md`.

## Passo 4 — Linha do tempo

Se o trecho ancorar um evento no tempo (mesmo vagamente — "três anos antes
disso", "na véspera da batalha"), adicione/ajuste uma linha em
`tapestria/linha-do-tempo/cronologia.md`. Se a referência temporal for vaga e
não houver como posicioná-la com confiança, anote o evento numa seção
"Eventos sem posição confirmada" no mesmo arquivo, em vez de chutar uma data.

## Passo 5 — Fios narrativos

- **Plantio**: um objeto, segredo, habilidade ou pergunta é introduzido sem
  resolução imediata → adicione linha em `promessas-e-pagamentos.md` (status
  `aberto`) ou `perguntas-abertas.md`.
- **Pagamento**: algo plantado anteriormente é resolvido/explicado/usado →
  atualize a linha correspondente para `pago`, com a referência de onde foi
  pago. Se o "pagamento" ocorre ANTES do "plantio" registrado na base (ordem
  dos capítulos), isso é uma inconsistência estrutural — trate como Caso C.

## Passo 6 — Changelog

Sempre adicione uma entrada em `_registro-de-alteracoes.md`, mesmo que seja
curta:

```markdown
## 2026-06-14 — Cap. 14, cena 1
- Pendência aberta: cor dos olhos de Ísis Carvalho (ver _pendencias-de-revisao.md).
- Linha do tempo: nenhuma alteração.
- Fios narrativos: nenhuma alteração.
```

Se literalmente nada na base mudou (cena puramente de transição, sem fatos
novos), uma entrada `- Nenhuma alteração na base.` é suficiente — ou pode ser
omitida, a critério de fluidez da conversa.

## Passo 7 — Índice

Em projetos pequenos (menos de ~15 entradas), edite `_indice-geral.md`
manualmente. Em projetos grandes, prefira rodar
`python3 scripts/atualizar_indice.py <caminho-da-pasta-tapestria>` no final da
sessão (ou quando o usuário rodar `/tapestry:indice`).

## Varredura inicial (popular a base a partir de material existente)

Quando o usuário já tem capítulos escritos e pede para "alimentar" a base do
zero (`/tapestry:iniciar` com material existente):

1. Processe os capítulos **em ordem cronológica de escrita/leitura** (não
   pule para o final).
2. Para cada capítulo, aplique os Passos 1-6 como se o capítulo tivesse
   acabado de ser escrito.
3. Para projetos muito longos, processe em lotes (ex.: a cada 3-5 capítulos,
   faça uma pausa e mostre um resumo do que foi adicionado, perguntando se o
   usuário quer continuar) — evita que uma sessão fique excessivamente longa
   sem feedback.
4. Contradições encontradas durante a varredura inicial são esperadas (o
   autor pode ter mudado de ideia entre capítulos) — registre todas em
   `_pendencias-de-revisao.md` e apresente um resumo consolidado ao final,
   em vez de interromper a cada uma.
