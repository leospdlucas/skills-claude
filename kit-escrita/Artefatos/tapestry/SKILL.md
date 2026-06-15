---
name: tapestry
description: "Tapestry (Tapeçaria): cria e mantém a 'bíblia' do universo — personagens, lugares, facções, regras do mundo, linha do tempo e fios narrativos — para romances, roteiros e projetos de ficção longos. APRENDE SOZINHA: após escrever, continuar ou revisar qualquer cena/capítulo, extrai fatos novos do texto, atualiza a base e avisa sobre contradições com o que já foi estabelecido, sem precisar ser pedida. Use sempre ao escrever/continuar capítulos, criar personagens/lugares, definir regras de magia/tecnologia/sociedade, ou quando o usuário perguntar 'o que já sabemos sobre X', 'isso bate com o que já escrevi', 'quando isso aconteceu', ou usar /tapestry, /tapestry:iniciar, /tapestry:ficha, /tapestry:atualizar, /tapestry:verificar, /tapestry:linha-do-tempo, /tapestry:fios, /tapestry:indice."
---

# Tapestry — Tecelão de Universos Ficcionais

## O que esta skill é

Tapestry transforma o assistente num "escritor de continuidade" permanente do seu projeto.
Em vez de você precisar copiar e colar fichas de personagens ou lembrar manualmente o
que já foi dito sobre um lugar, a skill mantém uma pasta `tapestria/` dentro do seu
projeto de escrita, com a bíblia do universo organizada em arquivos Markdown.

A diferença em relação a uma ficha estática: **essa base aprende sozinha**. Toda vez
que o assistente escreve, continua ou revisa um trecho, ele faz uma "passagem de
aprendizado" no final — lê o que acabou de ser produzido, identifica fatos novos
(personagens, lugares, regras, eventos, promessas narrativas) e atualiza os arquivos
correspondentes, citando de onde veio cada informação. Se algo contradiz o que já
estava registrado, a skill NUNCA sobrescreve em silêncio: ela avisa o usuário.

## Quando ativar

Ative esta skill (mesmo sem comando explícito) sempre que o usuário:

- Pedir para escrever, continuar, expandir ou revisar um capítulo, cena, conto ou
  roteiro de um projeto de ficção de longa duração;
- Criar, descrever ou desenvolver um personagem, lugar, facção, sistema de
  magia/tecnologia, cultura, ou evento da história;
- Perguntar coisas como "o que já sabemos sobre [personagem/lugar]?", "isso bate
  com o que já escrevi?", "quando foi que X aconteceu?", "quem mais sabe desse
  segredo?";
- Usar os comandos: `/tapestry`, `/tapestry:iniciar`, `/tapestry:ficha`,
  `/tapestry:atualizar`, `/tapestry:verificar`, `/tapestry:linha-do-tempo`,
  `/tapestry:fios`, `/tapestry:indice`.

Se o projeto já tem uma pasta `tapestria/` (ou `tapestry/`, `base-de-conhecimento/`,
`kb/` — variações que o usuário possa já ter criado), trate-a como a base oficial
deste projeto. Se não existir nenhuma, siga a **Fase 0** abaixo.

## Visão geral da base de conhecimento

```
tapestria/
├── _indice-geral.md            ← painel de controle: lista tudo, com status e link
├── _registro-de-alteracoes.md  ← changelog: o que mudou, quando, por causa de quê
├── _pendencias-de-revisao.md   ← contradições/dúvidas que precisam do humano
├── personagens/
│   └── <nome-do-personagem>.md
├── lugares/
│   └── <nome-do-lugar>.md
├── faccoes/
│   └── <nome-da-faccao>.md
├── regras-do-mundo/
│   ├── magia-e-tecnologia.md
│   ├── geografia-e-historia.md
│   ├── sociedade-e-cultura.md
│   └── religiao-e-cosmologia.md
├── linha-do-tempo/
│   └── cronologia.md
└── fios-narrativos/
    ├── promessas-e-pagamentos.md
    └── perguntas-abertas.md
```

O esquema completo de cada arquivo (campos obrigatórios, convenções de frontmatter,
como nomear arquivos) está em `references/estrutura-da-base.md`. Leia esse arquivo
antes de criar a base pela primeira vez ou sempre que precisar criar um novo tipo
de entrada.

## Ciclo de trabalho

### Fase 0 — Primeira vez num projeto

1. Verifique se existe uma pasta de base de conhecimento no projeto (veja nomes
   alternativos acima). Se existir, use-a como está — não force a estrutura nova
   por cima de algo que já funciona, apenas adapte-se a ela.
2. Se não existir nenhuma, avise o usuário que vai criar a pasta `tapestria/` com
   a estrutura padrão (mostre a árvore acima resumida) e pergunte rapidamente:
   - Título da obra, gênero e um resumo de 1-2 frases da premissa.
   - Se ele já tem capítulos/material escrito, ofereça fazer uma "varredura
     inicial": ler todo o material existente e popular a base do zero (ver Fase 3).
3. Crie os arquivos `_indice-geral.md`, `_registro-de-alteracoes.md` e
   `_pendencias-de-revisao.md` vazios/com cabeçalho, usando os modelos em `assets/`.
4. Não crie fichas vazias para personagens/lugares que ainda não existem — a base
   cresce organicamente conforme o material é escrito.

### Fase 1 — Antes de escrever ou revisar (consulta)

Antes de gerar ou editar qualquer trecho:

1. Identifique quais personagens, lugares, facções e regras provavelmente vão
   aparecer na cena (pelo pedido do usuário, pelo capítulo anterior, ou pelo
   contexto da conversa).
2. Abra as fichas correspondentes em `tapestria/` — se não souber os nomes dos
   arquivos, consulte primeiro `_indice-geral.md`.
3. Internalize: aparência física, traços de personalidade já estabelecidos,
   segredos (e quem sabe o quê), regras de magia/tecnologia em vigor, geografia
   relevante (distâncias, clima, nomes de lugares) e o ponto da linha do tempo em
   que a cena ocorre.
4. Escreva/edite a cena respeitando rigorosamente esses fatos. Se o pedido do
   usuário exigir uma mudança que contradiz a base (ex: "o personagem agora tem
   olhos verdes" quando a ficha diz castanhos), separe isso para a Fase 3 —
   não corrija silenciosamente o pedido do usuário, mas também não ignore a
   base sem avisar.

### Fase 2 — Durante a escrita

Mantenha voz, maneirismos de fala e tom de cada personagem consistentes com o
que está registrado em sua ficha (seção "Voz e maneirismos"). Se o personagem
ainda não tem essa seção preenchida porque é a primeira aparição dele, está tudo
bem — isso será capturado na Fase 3.

### Fase 3 — Depois de escrever: aprendizado automático (NÃO PULAR)

Esta é a etapa que faz a skill "aprender sozinha". Sempre que você terminar de
produzir, continuar ou revisar um trecho de ficção dentro de um projeto com base
Tapestry, execute esta passagem **automaticamente**, sem que o usuário precise
pedir:

1. Releia o trecho que acabou de ser produzido/revisado.
2. Liste candidatos a entidades novas ou atualizadas: personagens, lugares,
   facções, regras de mundo, eventos cronológicos, promessas plantadas
   ("armas de Chekhov") e promessas pagas/resolvidas.
3. Para cada candidato, compare com a ficha existente (se houver):
   - **Informação nova e compatível** → adicione à ficha, citando o
     capítulo/cena de origem e a data da atualização.
   - **Informação nova, ficha não existe ainda** → crie a ficha usando o
     modelo apropriado em `assets/`, preenchendo o que for possível e marcando
     "primeira aparição".
   - **Contradição com o que já está registrado** → NÃO sobrescreva. Registre
     a contradição em `_pendencias-de-revisao.md` e avise o usuário em texto,
     de forma breve, com as duas versões e onde cada uma aparece.
4. Atualize `tapestria/linha-do-tempo/cronologia.md` se eventos novos com
   posição temporal aparecerem.
5. Atualize `tapestria/fios-narrativos/promessas-e-pagamentos.md` e
   `perguntas-abertas.md` conforme o caso.
6. Registre um resumo da atualização em `_registro-de-alteracoes.md` (data,
   capítulo/cena, o que mudou).
7. Atualize `_indice-geral.md` — se a base estiver ficando grande, rode
   `scripts/atualizar_indice.py` em vez de editar manualmente (ver seção
   "Universos grandes" abaixo).

O algoritmo detalhado, com exemplos de cada caso, está em
`references/fluxo-de-aprendizado.md`. Leia-o se for a primeira vez que estiver
fazendo essa passagem num projeto, ou se encontrar um caso ambíguo.

### Fase 4 — Verificação de continuidade

Quando o usuário pedir uma checagem explícita (`/tapestry:verificar`) ou quando
estiver revisando um capítulo/trecho mais longo já existente contra a base
inteira, siga o procedimento detalhado em
`references/verificacao-de-continuidade.md`. O resultado deve ser sempre uma
tabela Markdown com: elemento, valor estabelecido na base, valor encontrado no
texto, onde aparece (capítulo/cena), e sugestão de correção.

## Comandos

| Comando | O que faz |
|---|---|
| `/tapestry` | Ativa o modo geral: consulta a base, escreve/revisa o pedido, e roda o aprendizado automático (Fases 1–3). |
| `/tapestry:iniciar` | Cria a estrutura `tapestria/` num projeto novo (Fase 0), opcionalmente fazendo varredura de material já existente. |
| `/tapestry:ficha [nome]` | Mostra (ou cria, se não existir) a ficha de um personagem, lugar ou facção. |
| `/tapestry:atualizar` | Roda manualmente a passagem de aprendizado (Fase 3) sobre o(s) trecho(s) que o usuário colar ou indicar. |
| `/tapestry:verificar` | Roda a verificação de continuidade completa (Fase 4) entre o texto e a base. |
| `/tapestry:linha-do-tempo` | Mostra ou atualiza `cronologia.md`. |
| `/tapestry:fios` | Mostra promessas/fios narrativos ainda abertos (não pagos) e perguntas sem resposta. |
| `/tapestry:indice` | Regenera `_indice-geral.md` (roda `scripts/atualizar_indice.py`). |

## Universos grandes — usando o índice

Para projetos com muitos personagens/lugares, não leia todos os arquivos da base
a cada cena — isso desperdiça contexto. Em vez disso:

1. Leia `_indice-geral.md` primeiro — ele lista cada entrada com tipo, status e
   caminho do arquivo.
2. Abra só as fichas relevantes para a cena atual.
3. Depois de atualizar arquivos individuais (Fase 3), rode
   `python3 scripts/atualizar_indice.py <caminho-da-pasta-tapestria>` para
   regenerar o índice automaticamente a partir do frontmatter de cada arquivo,
   em vez de editar `_indice-geral.md` manualmente.

## Integração com as outras skills do usuário

- **verificador-de-consistencia**: pode usar `tapestria/` como fonte de verdade
  ao invés de depender só do texto de capítulos anteriores — referencie as fichas
  relevantes ao rodar essa skill.
- **editor-de-ritmo**: trabalha no nível de prosa/ritmo da cena; Tapestry trabalha
  no nível de fatos do universo. Os dois podem ser usados em sequência no mesmo
  trecho sem conflito.
- **humanizador**: aplique depois que o conteúdo já estiver consistente com a
  base — humanizar o texto não deve introduzir fatos novos não verificados.

## Regras de ouro

1. **Aditivo, nunca destrutivo.** Atualizações somam informação; contradições
   vão para `_pendencias-de-revisao.md`, nunca sobrescrevem em silêncio.
2. **Sempre cite a origem.** Toda informação na base deve indicar de qual
   capítulo/cena/arquivo ela veio.
3. **Separe o que o leitor sabe do que os personagens sabem.** Segredos e
   ironia dramática são registrados explicitamente (quem sabe o quê e desde
   quando).
4. **Não invente fatos para "preencher" uma ficha.** Se a informação não foi
   estabelecida no texto, deixe o campo em branco ou marque como
   "não estabelecido ainda" — não complete com suposições.
5. **Tudo em português brasileiro.** Nomes de arquivos, pastas e campos seguem
   os modelos em `assets/`; o conteúdo das fichas é escrito na língua da obra
   (normalmente PT-BR), salvo indicação contrária do usuário.

## Auto-Aperfeiçoamento da Skill

Execute esta passagem ao final de uma sessão de trabalho (não a cada cena —
após um bloco de trabalho, ou quando o usuário encerrar). Não pule.

Distinga dois tipos de aprendizado:

- **Específico desta obra** (personagens, lugares, regras, fios) → já é
  tratado pela Fase 3, vai para `tapestria/`. Não duplique aqui.
- **Padrão generalizável** (útil em qualquer projeto futuro que use a
  Tapestry) → é o foco desta seção.

### Passo 1 — Identifique padrões novos

Nesta sessão, surgiu algo que não se encaixa bem nos arquivos de referência
atuais?

| Situação encontrada | Arquivo de destino |
|---|---|
| Tipo de entidade recorrente que não cabe em personagens/lugares/facções/regras (ex.: itens mágicos, idiomas, criaturas, profecias, naves) | `references/estrutura-da-base.md` (nova seção + novo modelo em `assets/`) |
| Tipo de inconsistência que as 7 checagens atuais não cobrem | `references/verificacao-de-continuidade.md` |
| Situação na Fase 3 que não se encaixa nos Casos A-D | `references/fluxo-de-aprendizado.md` |

### Passo 2 — Critérios para adicionar

- É específico e vem com um exemplo concreto (não vago).
- Não duplica algo já documentado — se for variação próxima de um caso
  existente, refine o exemplo existente em vez de adicionar um novo.
- É generalizável — não é um fato deste personagem/lugar/obra específico
  (isso vai para `tapestria/`, não para os arquivos da skill).

### Passo 3 — Como adicionar

Edite o arquivo de referência apropriado, na seção correta, com o novo padrão
e um exemplo. Em seguida, adicione uma entrada em `_evolucao-da-skill.md`
(data, o que foi adicionado, em qual arquivo). Se não houver acesso de
escrita à pasta da skill neste ambiente, apresente a proposta ao usuário em
texto para aplicar manualmente ou numa sessão com acesso a arquivos
(Cowork/Claude Code).

### Saída para o usuário

```
## Aprendizado da Skill (Tapestry)
- [X] novo(s) padrão(ões): [liste, com arquivo de destino]
  → registrado em _evolucao-da-skill.md
- [ ] nenhum novo padrão nesta sessão
```

## Arquivos de referência

- `references/estrutura-da-base.md` — esquema completo da pasta `tapestria/`,
  frontmatter de cada tipo de arquivo, convenções de nomenclatura.
- `references/fluxo-de-aprendizado.md` — algoritmo detalhado da Fase 3
  (aprendizado automático), com exemplos.
- `references/verificacao-de-continuidade.md` — procedimento detalhado da
  Fase 4 (verificação de continuidade) e formato da tabela de saída.
- `assets/` — modelos Markdown para cada tipo de ficha (personagem, lugar,
  facção, regra de mundo, linha do tempo, fio narrativo, índice geral).
- `scripts/atualizar_indice.py` — regenera `_indice-geral.md` a partir do
  frontmatter dos arquivos da base.
