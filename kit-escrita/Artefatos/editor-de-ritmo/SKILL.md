---
name: editor-de-ritmo
description: "Editor de Ritmo: analisa e ajusta o ritmo de cenas e capítulos de ficção — identifica trechos arrastados (descrição excessiva em momentos de ação) ou apressados (resoluções abruptas de conflito), e ajusta usando estrutura de cena/sequência, densidade de frase e parágrafo, e proporção diálogo/narração. Também cobre aberturas e fechos de capítulo: garante ganchos eficazes no final (cliffhanger, reviravolta, pergunta não respondida — sem cair em fragmentos de hype genéricos) e aberturas que orientam (ou propositalmente desorientam) o leitor sem clichês como 'ele acordou e...'. Use ao revisar o ritmo de uma cena/capítulo, quando o usuário disser que um trecho está 'lento', 'corrido', 'sem gancho', 'o capítulo termina fraco', ou usar /ritmo, /ritmo:gancho, /ritmo:abertura."
---

# Editor de Ritmo

## O que esta skill é

Cobre três frentes relacionadas: o **ritmo interno** de uma cena (a cena
está arrastada ou apressada?), o **fecho** do capítulo/cena (termina com algo
que puxa para a próxima leitura?), e a **abertura** do capítulo/cena seguinte
(orienta o leitor de forma eficaz, sem clichê?). As três frentes compartilham
as mesmas ferramentas básicas — densidade de frase/parágrafo, proporção
ação/descrição/diálogo — por isso vivem na mesma skill.

## Quando ativar

- Ao revisar o ritmo de uma cena/capítulo, especialmente se o usuário disser
  que está "lento", "arrastado", "corrido", "a cena passa rápido demais";
- Ao revisar o **final** de um capítulo/cena — sempre verificar se há gancho,
  mesmo que o usuário não peça explicitamente;
- Ao revisar a **abertura** de um capítulo/cena, especialmente a primeira
  página de um livro ou após uma quebra de capítulo;
- Comandos: `/ritmo`, `/ritmo:gancho`, `/ritmo:abertura`.

## Ritmo interno da cena

### Diagnóstico

1. Releia o trecho identificando blocos por função: ação (eventos
   acontecendo), descrição (ambiente, aparência, estado interno sem
   movimento), diálogo, e reflexão/processamento (personagem pensando sobre o
   que aconteceu).
2. Compare a proporção desses blocos com a **intenção da cena**: uma cena de
   perseguição com longos parágrafos de descrição de paisagem está
   provavelmente arrastada; uma cena de revelação emocional resolvida em duas
   linhas de diálogo está provavelmente apressada.
3. Se disponível, rode `/legibilidade` (skill Métricas de Legibilidade) para
   dados objetivos de variação no tamanho das frases — frases muito uniformes
   em ritmo costumam indicar um trecho "no piloto automático" (acelerado ou
   arrastado por inércia, não por escolha).

### Técnicas de ajuste

Detalhadas com exemplos em `references/tecnicas-de-ritmo.md`:

- **Acelerar**: frases curtas, verbos de ação concretos, menos subordinadas,
  cortar descrição não essencial, aumentar proporção de diálogo rápido
  (poucas palavras por fala).
- **Desacelerar**: frases mais longas e com subordinação, descrição
  sensorial, fluxo de consciência, parágrafos mais densos, diálogo mais
  elaborado/pausado.
- **Estrutura cena/sequência**: cenas de ação (algo acontece, decisão →
  ação → resultado) tendem a ritmo rápido; "sequências" (processamento
  emocional do resultado, decisão sobre o próximo passo) tendem a ritmo mais
  lento — alternar entre as duas é uma ferramenta de ritmo em si, não só a
  prosa dentro de cada uma.
- **Compressão/expansão de tempo**: resumir passagens de tempo sem evento
  relevante ("os dois dias seguintes foram...") vs. expandir momento a
  momento quando cada segundo importa.

## Fecho de capítulo/cena (`/ritmo:gancho`)

Todo fim de capítulo (e, em menor grau, fim de cena dentro de um capítulo com
múltiplas cenas) deveria deixar o leitor com um motivo para continuar — não
necessariamente um cliffhanger de ação, mas algo em aberto.

1. Identifique o que o **último parágrafo** está fazendo: resolve tudo
   (fecho "completo" — sinal de alerta, geralmente reduz o impulso de
   continuar), introduz algo novo, recontextualiza o que veio antes, ou deixa
   uma decisão/pergunta em aberto?
2. Tipos de gancho (detalhes e exemplos em `references/aberturas-e-fechos.md`):
   pergunta não respondida, decisão iminente (corta antes do resultado),
   revelação que recontextualiza, ameaça/mudança introduzida na última linha,
   ironia dramática (o leitor sabe algo que o personagem não sabe, e o
   capítulo termina no momento em que isso vai ser testado).
3. **Cuidado com a frase de impacto isolada genérica** — "Nada seria como
   antes." / "Ela não sabia que aquela seria a última vez." Esses fechos
   "anunciam importância" sem conteúdo específico — o mesmo problema que o
   humanizador sinaliza como "fragmentos de hype independentes", aplicado ao
   fim de capítulo. Prefira terminar no **fato específico** que gera a
   tensão, sem a frase que "anuncia" a tensão.
4. Se o fim já tem um gancho funcional, não force trocar por outro tipo —
   diga isso explicitamente.

## Abertura de capítulo/cena (`/ritmo:abertura`)

1. Releia a abertura perguntando: o leitor sabe (ou tem motivo para querer
   saber) onde está, quem está em cena, e o que está em jogo — dentro de um
   parágrafo ou dois? (Desorientação pode ser intencional, mas deve ser uma
   escolha, não acidente.)
2. Evite aberturas-clichê genéricas (ex.: personagem acordando, olhando no
   espelho, descrevendo o próprio reflexo) **a menos que** a cena faça algo
   diferente com isso (subverter a expectativa, ou a rotina em si ser
   relevante à cena).
3. Considere a relação com o **fecho do capítulo anterior**: a abertura pode
   responder imediatamente ao gancho anterior (continuidade de tensão), ou
   deliberadamente mudar de cenário/POV (corte que cria seu próprio tipo de
   tensão — "o que aconteceu com quem ficamos no capítulo passado?").
4. Mais técnicas e exemplos em `references/aberturas-e-fechos.md`.

## Integração com outras skills

- **Métricas de Legibilidade**: variação no tamanho das frases é um proxy
  direto de ritmo — use `/legibilidade` para dados antes de ajustes grandes.
- **Mestre do Diálogo**: ritmo de **troca** de falas (diálogo rápido,
  cortado, vs. falas elaboradas) é desta skill; a craft de cada fala
  individual (subtexto, tags) é do Mestre do Diálogo.
- **Tecelão de Temas**: um gancho de fecho pode ser também uma camada
  temática (ex.: paralelo estrutural revelado na última linha) — coordene
  para não sugerir dois fechos competindo.
- **Humanizador**: a regra contra "fragmentos de hype independentes" e
  "ganchos genéricos de template" já existe lá para conteúdo de negócios; o
  princípio é o mesmo aqui, aplicado a fins de capítulo.

## Comandos

| Comando | O que faz |
|---|---|
| `/ritmo` | Análise de ritmo interno da cena/capítulo (diagnóstico + ajustes). |
| `/ritmo:gancho` | Foco no fecho — avalia e sugere/aplica gancho. |
| `/ritmo:abertura` | Foco na abertura do capítulo/cena. |

## Regras de ouro

1. **Ritmo é escolha, não acidente.** Um trecho "lento" não é
   automaticamente um problema se a lentidão serve à cena — pergunte qual é
   a intenção antes de acelerar.
2. **Gancho específico > frase de impacto genérica.** Termine no fato, não
   na frase que anuncia que o fato é importante.
3. **Nem todo capítulo precisa de cliffhanger de ação.** Uma pergunta aberta,
   uma decisão pendente, ou uma mudança de informação também funcionam — e
   variar os tipos de gancho ao longo do livro evita previsibilidade.
4. **Não force mudança se já está funcionando.** Diga explicitamente quando
   um trecho já tem ritmo/gancho/abertura adequados.
5. **Tudo em português brasileiro.**

## Auto-Aperfeiçoamento da Skill

Execute esta passagem ao final de uma sessão de ajuste de ritmo. Não pule.

Distinga dois tipos de aprendizado:

- **Específico desta obra** (ex.: "neste livro, os capítulos de Ísis sempre
  terminam em pergunta, os de Davi em ação") → pode ser anotado em
  `tapestria/_registro-de-alteracoes.md` como uma observação de padrão da
  obra, mas não nos arquivos da skill.
- **Técnica generalizável** (uma técnica de ritmo, tipo de gancho, ou padrão
  de abertura que funcionaria em qualquer obra) → é o foco desta seção.

### Passo 1 — Identifique padrões novos

| Situação encontrada | Arquivo de destino |
|---|---|
| Nova técnica de aceleração/desaceleração, com exemplo genérico | `references/tecnicas-de-ritmo.md` |
| Novo tipo de gancho de fecho, ou técnica de abertura, com exemplo genérico | `references/aberturas-e-fechos.md` |

### Passo 2 — Critérios para adicionar

- Exemplo concreto e genérico (generalizado, sem nomes específicos desta
  obra como regra universal).
- Não duplica algo já documentado — refine o exemplo existente se for
  próximo.
- É uma técnica, não uma observação sobre esta obra específica.

### Passo 3 — Como adicionar

Edite o arquivo de referência apropriado, na seção correta, com o novo
padrão e um exemplo genérico. Em seguida, adicione uma entrada em
`_evolucao-da-skill.md` (data, o que foi adicionado, em qual arquivo). Sem
acesso de escrita à pasta da skill, apresente a proposta em texto.

### Saída para o usuário

```
## Aprendizado da Skill (Editor de Ritmo)
- [X] novo(s) padrão(ões): [liste, com arquivo de destino]
  → registrado em _evolucao-da-skill.md
- [ ] nenhum novo padrão nesta sessão
```

## Arquivos de referência

- `references/tecnicas-de-ritmo.md` — técnicas de aceleração/desaceleração,
  estrutura cena/sequência, compressão/expansão de tempo, com exemplos.
- `references/aberturas-e-fechos.md` — tipos de gancho de fecho e técnicas
  de abertura de capítulo/cena, com exemplos.
