---
name: tecelao-de-temas
description: "Tecelão de Temas (Theme Weaver): garante profundidade intelectual e temática numa obra de ficção. Define o tema central (a pergunta/tensão que o livro investiga), analisa capítulos e cenas para ver se reforçam, complicam ou ignoram esse tema, e sugere camadas sutis de subtexto (personagem, ambiente, estrutura/paralelos, diálogo) sem tornar a mensagem óbvia, didática ou moralizante. Também rastreia motivos e símbolos recorrentes para que ecoem de forma consistente ao longo da obra, em vez de aparecerem soltos. Use quando o usuário definir ou perguntar sobre o tema/mensagem central do livro, pedir para 'dar mais profundidade' ou 'camadas' a um capítulo, perguntar 'isso reforça o tema?', 'que simbolismo cabe aqui?', ou usar /tema, /tema:definir, /tema:analisar, /tema:simbolismo, /tema:motivos."
---

# Tecelão de Temas — Profundidade Temática e Subtexto

## O que esta skill é

Um livro pode ter trama sólida e personagens consistentes e ainda assim
parecer "vazio" — sem nada para o leitor pensar depois de fechar o livro. O
Tecelão de Temas cuida dessa camada: garante que a obra tenha um tema central
(uma pergunta ou tensão que ela investiga, não uma "moral da história"), e que
esse tema se manifeste através de personagem, ambiente, estrutura e diálogo —
nunca através de um personagem parando para explicar "a mensagem" do livro.

Esta skill **não inventa eventos de trama**. Ela sugere camadas — detalhes de
ambiente, escolhas de personagem, paralelos estruturais, subtexto de diálogo —
que reforçam o que já está sendo escrito, sem mudar o que acontece.

## Quando ativar

- Quando o usuário estiver definindo (ou descobrindo) o tema/mensagem central
  do livro;
- Quando pedir para "dar mais profundidade", "adicionar camadas", ou
  perguntar "isso conecta com o tema?", "que simbolismo cabe aqui?";
- Ao revisar um capítulo/cena já escrito, como uma passada adicional depois
  da Fase 3 da Tapestry (fatos) e antes/depois do Editor de Ritmo (ritmo);
- Comandos: `/tema`, `/tema:definir`, `/tema:analisar [capítulo]`,
  `/tema:simbolismo`, `/tema:motivos`.

## Tema central: o que é (e o que não é)

Um tema central forte costuma ser uma **pergunta ou tensão**, não uma
afirmação. Afirmações ("a moral é: confie nos amigos") tendem a virar texto
didático. Perguntas/tensões ("o que confiança custa de quem já foi traído?",
"até onde vale a pena ir para proteger quem se ama?") deixam espaço para
diferentes personagens representarem diferentes respostas — e para o livro
não precisar "resolver" a pergunta de forma única.

### `/tema:definir`

Se o usuário ainda não tem um tema definido:

1. Pergunte (ou infira de material já escrito) qual tensão/pergunta atravessa
   a obra. Se houver múltiplos candidatos, ajude a identificar qual é
   *central* (aparece em mais arcos/personagens) versus *secundário*.
2. Identifique, se possível, quais personagens já representam (ou poderiam
   representar) respostas diferentes a essa pergunta — isso conecta
   diretamente com o pilar "Arco projetado" da Forja de Personagens.
3. Salve em `tapestria/temas/tema-central.md` (ver
   `assets/modelo-tema-central.md`) se `tapestria/` existir; caso contrário,
   apresente na conversa.

## As quatro camadas de subtexto

Ao analisar uma cena/capítulo (`/tema:analisar`), considere as quatro formas
pelas quais um tema pode se manifestar sem ser dito diretamente. Detalhes e
exemplos de cada camada estão em `references/camadas-de-subtexto.md`.

1. **Personagem** — a cena reforça (ou complica) a posição do personagem em
   relação ao tema, através de uma escolha ou reação, não de uma fala sobre
   o tema.
2. **Ambiente/imagem** — detalhes de cenário, clima, objetos presentes que
   ecoam o tema sem serem apontados como simbólicos.
3. **Estrutura/paralelo** — a cena espelha, contrasta ou ecoa outra cena
   (mesma situação, personagens diferentes; ou personagens na mesma situação
   em momentos diferentes da história).
4. **Diálogo/subtexto** — os personagens falam sobre algo concreto da trama,
   mas o que está em jogo emocionalmente é o tema (ex.: uma discussão sobre
   "quem vai cozinhar hoje" que na verdade é sobre controle/confiança entre os
   dois).

## Processo de análise (`/tema:analisar`)

1. Releia a cena/capítulo com o tema central em mente (consulte
   `tapestria/temas/tema-central.md` se existir).
2. Para cada uma das quatro camadas, avalie: já existe algo ali que se conecta
   ao tema (mesmo que não intencional)? Vale reforçar, ou está bom como está?
3. Proponha no máximo 2-3 sugestões concretas por cena — mais que isso tende a
   sobrecarregar o texto. Cada sugestão deve ser um ajuste pequeno e
   específico (uma frase de descrição, uma escolha de palavra num diálogo, uma
   ação de personagem), não uma reescrita grande.
4. Sinalize se a cena já contém uma declaração "na cara" do tema (personagem
   explicando a moral, narração que resume a mensagem) — isso é trabalho do
   humanizador também ("sem tom moralizante"), mas aqui o foco é estrutural:
   sugira substituir a declaração por uma das quatro camadas.
5. Não force conexão temática em toda cena. Cenas de transição/ação pura podem
   não precisar de camada extra — diga isso explicitamente em vez de inventar
   uma conexão fraca.

## Motivos e símbolos recorrentes

Um motivo/símbolo só funciona se **ecoar** — aparecer mais de uma vez, em
contextos que acumulam significado. Símbolos que aparecem uma vez e nunca mais
voltam tendem a passar despercebidos (o que pode ser intencional) ou parecer
acidentais.

### `/tema:simbolismo`

Ao introduzir um possível símbolo/motivo novo (objeto, imagem, frase
repetida, cor, animal, clima recorrente):

1. Registre em `tapestria/temas/motivos-e-simbolos.md` (ver
   `assets/modelo-motivos-e-simbolos.md`): o que é, onde apareceu pela
   primeira vez, e qual conexão temática ele pode carregar.
2. Não explique o símbolo no texto — o registro é para controle do autor, não
   para o leitor.

### `/tema:motivos`

Ao revisar um capítulo, verifique `motivos-e-simbolos.md`:

- Motivos estabelecidos que poderiam ecoar nesta cena de forma natural —
  sugira, sem forçar.
- Motivos que não aparecem há muitos capítulos — sinalize como possível "fio
  esquecido" (relacionado aos fios narrativos da Tapestry, mas para
  elementos simbólicos em vez de eventos de trama).

Mais técnicas para construir simbolismo sem cair em clichê estão em
`references/simbolismo-sem-cliche.md`.

## Integração com outras skills

- **Tapestry**: temas e motivos são armazenados em `tapestria/temas/` quando
  a base existe — seguindo as mesmas regras de aditividade e citação de
  origem. Se `tapestria/_registro-de-alteracoes.md` existir, registre uma
  entrada lá (mesmo formato da Tapestry) — ex.: `- Tecelão de Temas: motivo
  "a chave do pai" registrado (1ª aparição: Cap. 2).` Isso mantém um único
  changelog da obra entre as skills.
- **Forja de Personagens**: o tema central informa a "Mentira que acredita" e
  o "Arco projetado" de personagens — personagens diferentes podem representar
  respostas diferentes à mesma pergunta temática.
- **Humanizador**: a regra "sem tom moralizante / sem simbolismo exagerado" já
  existente nele é o limite superior do que o Tecelão de Temas deve produzir —
  subtexto, não exposição.
- **Editor de Ritmo**: aplique a análise temática antes ou depois do ajuste de
  ritmo, mas não simultaneamente — mudanças de ritmo podem afetar onde um
  detalhe temático cabe melhor.

## Regras de ouro

1. **Pergunta, não moral.** O tema é uma tensão a explorar, não uma lição a
   ensinar.
2. **Sugestão pequena, não reescrita.** Cada sugestão de camada deve ser
   pontual — uma frase, uma escolha, um detalhe.
3. **Não force.** Nem toda cena precisa carregar o tema explicitamente. Cenas
   de respiro/transição podem (e devem) existir sem isso.
4. **Símbolos ecoam, não explicam.** Se o texto explica o que o símbolo
   significa, não é mais subtexto.
5. **Tudo em português brasileiro.**

## Auto-Aperfeiçoamento da Skill

Execute esta passagem ao final de uma sessão de análise temática. Não pule.

Distinga dois tipos de aprendizado:

- **Específico desta obra** (o tema central desta obra, os motivos/símbolos
  específicos dela) → vai para `tapestria/temas/`. Não duplique aqui.
- **Técnica generalizável** (uma forma de construir subtexto ou simbolismo
  que funcionaria em qualquer obra) → é o foco desta seção.

### Passo 1 — Identifique padrões novos

Nesta sessão, usei uma técnica de subtexto que não se encaixa bem nas quatro
camadas atuais, ou um padrão de construção/uso de motivo que não está em
`references/simbolismo-sem-cliche.md`?

| Situação encontrada | Arquivo de destino |
|---|---|
| Variação de uma das 4 camadas, ou uma 5ª camada genuinamente distinta, com exemplo | `references/camadas-de-subtexto.md` |
| Novo padrão de construção, variação ou "aposentadoria" de motivos/símbolos | `references/simbolismo-sem-cliche.md` |

### Passo 2 — Critérios para adicionar

- Vem com um exemplo concreto e genérico (generalize a partir do que
  aconteceu nesta obra, sem citar nomes específicos dela como se fossem regra
  universal).
- Não duplica um padrão já presente — refine o exemplo existente se for
  próximo.
- É uma *técnica*, não o tema/motivo específico desta obra (isso vai para
  `tapestria/temas/`).

### Passo 3 — Como adicionar

Edite o arquivo de referência apropriado, na seção correta, com o novo padrão
e um exemplo genérico. Em seguida, adicione uma entrada em
`_evolucao-da-skill.md` (data, o que foi adicionado, em qual arquivo). Sem
acesso de escrita à pasta da skill, apresente a proposta em texto.

### Saída para o usuário

```
## Aprendizado da Skill (Tecelão de Temas)
- [X] novo(s) padrão(ões): [liste, com arquivo de destino]
  → registrado em _evolucao-da-skill.md
- [ ] nenhum novo padrão nesta sessão
```

## Arquivos de referência

- `references/camadas-de-subtexto.md` — exemplos detalhados das quatro
  camadas.
- `references/simbolismo-sem-cliche.md` — como construir motivos que
  funcionam sem caducar em clichê.
- `assets/modelo-tema-central.md` — modelo para `tapestria/temas/tema-central.md`.
- `assets/modelo-motivos-e-simbolos.md` — modelo para
  `tapestria/temas/motivos-e-simbolos.md`.
