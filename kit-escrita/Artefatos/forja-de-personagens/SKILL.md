---
name: forja-de-personagens
description: "Forja de Personagens (Character Forge): cria personagens com profundidade psicológica real — ferida central, mentira que acreditam, desejo declarado vs. necessidade verdadeira, contradição interna, máscara/mecanismo de defesa e arco projetado pelo livro inteiro — em vez de fichas superficiais (idade, cor dos olhos, hobbies). Conduz uma entrevista estruturada ou trabalha a partir de uma descrição breve, para criar personagens novos ou aprofundar existentes, salvando o resultado em formato compatível com a Tapestry (tapestria/personagens/). Pode pesquisar na web/imagens referências históricas/culturais quando o personagem exigir (época, profissão, vestimenta, região). Use sempre que o usuário pedir para criar, desenvolver, dar profundidade, ou definir o arco/jornada de um personagem, ou usar /forja, /forja:personagem, /forja:arco, /forja:aprofundar."
---

# Forja de Personagens — Profundidade Psicológica

## O que esta skill é

A maioria das fichas de personagem lista características superficiais: idade,
cor dos olhos, profissão, hobbies. Isso não gera consistência de comportamento
nem decisões interessantes na trama. A Forja de Personagens trabalha na camada
de baixo: a ferida que formou o personagem, a mentira que ele acredita por
causa dela, o que ele quer conscientemente versus o que ele realmente precisa,
a contradição que o torna humano, a máscara que ele usa em público, e como tudo
isso evolui ao longo do livro.

O resultado não é só uma ficha mais longa — é um conjunto de fatos que geram
**comportamento, diálogo e decisões concretas** em cada cena.

## Quando ativar

Ative esta skill sempre que o usuário:

- Pedir para criar um personagem novo (protagonista, antagonista, secundário);
- Disser que um personagem "está plano", "genérico", "previsível", ou pedir
  para "dar mais profundidade" a alguém;
- Perguntar "qual é o arco desse personagem?", "o que ele realmente quer?",
  "por que ele agiria assim nessa cena?";
- Usar os comandos `/forja`, `/forja:personagem [nome]`, `/forja:arco [nome]`,
  `/forja:aprofundar [nome]`.

## Os seis pilares

Para cada personagem principal (protagonistas, antagonistas, e qualquer
personagem com arco próprio), trabalhe estes seis pilares. Para personagens
secundários relevantes mas sem arco próprio, 1-2 pilares (geralmente Máscara e
Contradição) já bastam — não force profundidade total em todo mundo.

1. **Ferida central** — um evento ou padrão do passado que moldou a visão de
   mundo do personagem. Deve ser específico (não "teve uma infância difícil",
   mas "aos 9 anos, viu o pai mentir pra salvar a própria pele e ser
   recompensado por isso").
2. **Mentira que acredita** — a conclusão errada que o personagem tirou da
   ferida, e que guia suas decisões até ser desafiada na história ("se eu
   nunca depender de ninguém, nunca vou ser traído").
3. **Desejo declarado vs. Necessidade verdadeira** — o que o personagem diz
   (a si mesmo e aos outros) que quer, versus o que resolveria seu problema de
   fato. A tensão entre os dois é o motor do arco.
4. **Contradição interna** — duas características/valores que coexistem no
   personagem e geram atrito (ex.: extremamente leal aos amigos, mas mente
   compulsivamente para protegê-los — inclusive deles).
5. **Máscara / mecanismo de defesa** — como o personagem se apresenta ao mundo
   para esconder a ferida e a mentira (humor, controle, distância, perfeição,
   agressividade).
6. **Arco projetado** — como e quando a mentira é desafiada, o que o
   personagem perde/ganha ao confrontá-la, e qual o estado final (que pode ser
   superação, queda, ou ambiguidade — nem todo arco precisa ser redentor).

Detalhes, exemplos e como cada pilar se manifesta em comportamento/diálogo
estão em `references/tecnicas-de-profundidade.md`. Leia esse arquivo antes da
primeira sessão de criação de personagem, ou quando precisar de exemplos.

## Processo de criação

### Personagem novo

1. Pergunte (ou infira do contexto) o papel do personagem na história
   (protagonista, antagonista, mentor, etc.) e, se possível, o tema central da
   obra — a ferida/mentira do personagem geralmente tem mais força quando se
   relaciona com o tema.
2. Se o usuário já tem uma ideia inicial (nome, profissão, uma frase de
   descrição), use isso como semente e proponha um perfil completo dos seis
   pilares para validação — não precisa de um questionário longo se já há
   material suficiente para propor algo concreto.
3. Se o usuário não tem nada além de "preciso de um vilão" ou similar, conduza
   uma entrevista curta (3-5 perguntas, uma por vez ou em bloco pequeno) para
   ancorar os pilares 1-3 antes de propor o resto.
4. Apresente o perfil dos seis pilares de forma legível (não como tabela seca)
   e pergunte se algo precisa ajustar antes de salvar.
5. Salve o resultado (ver "Integração com a Tapestry" abaixo).

### Aprofundar personagem existente

1. Se existir `tapestria/personagens/<nome>.md`, leia a ficha atual primeiro.
   Trabalhe os seis pilares **a partir do que já está estabelecido** — a
   ferida/mentira propostas não podem contradizer fatos já fixados (histórico,
   relações, eventos). Se um pilar parecer contradizer algo da ficha, aponte
   isso ao usuário em vez de ignorar.
2. Proponha os pilares que ainda estão em branco, e ofereça aprofundar os que
   já existem de forma rasa.
3. Salve as adições (aditivo — não reescreva seções já preenchidas sem avisar).

## Arco projetado pelo livro

Quando o usuário quiser mapear o arco completo:

1. Pergunte (se ainda não souber) a estrutura aproximada da obra: número de
   capítulos/atos, ou pelo menos "começo / meio / fim" em termos de blocos.
2. Monte uma tabela simples ligando a jornada interna a pontos da estrutura:

```markdown
| Bloco da história | Estado do personagem | O que catalisa a mudança |
|---|---|---|
| Início (Cap. 1-5) | Acredita na mentira, máscara intacta | — |
| Meio (Cap. 6-15) | Mentira é testada, máscara começa a rachar | Evento X expõe a contradição |
| Final (Cap. 16-20) | Confronta (ou não) a mentira | Confronto com [outro personagem/situação] |
```

3. Não prescreva eventos de trama específicos demais se o usuário não pediu —
   foque no estado interno do personagem em cada bloco; os eventos externos
   são do autor.

## Pesquisa de referências (quando aplicável)

Se o personagem tem uma ancoragem histórica, cultural, profissional ou
regional específica (ex.: "ferreiro português do século XV", "piloto de
Fórmula 1 nos anos 90", "monge budista tibetano"), use busca na web e busca de
imagens para trazer referências reais que informem detalhes de vestimenta,
ferramentas, costumes, linguagem da época/região — isso enriquece a ficha sem
inventar detalhes genéricos. Sempre parafraseie e cite a fonte de forma breve;
nunca copie texto de sites. Não busque imagens de pessoas reais identificáveis
como "referência visual" do personagem.

## Integração com a Tapestry

- Se `tapestria/` existir no projeto, salve/atualize
  `tapestria/personagens/<nome>.md` usando
  `assets/modelo-personagem-forja.md` (que estende o modelo padrão da Tapestry
  com seções para os seis pilares).
- Se o arquivo já existir (criado pela Tapestry com o modelo básico), **adicione**
  as seções dos seis pilares sem remover o que já está preenchido —
  siga a regra de ouro "aditivo, nunca destrutivo" da Tapestry.
- Se `tapestria/` não existir, apresente o perfil completo na conversa e
  pergunte se o usuário quer iniciar a base (oferecendo rodar `/tapestry:iniciar`).
- Se `tapestria/_registro-de-alteracoes.md` existir, registre uma entrada lá
  (mesmo formato usado pela Tapestry: data, capítulo/contexto, o que mudou) —
  ex.: `- Forja de Personagens: pilares de profundidade adicionados a Ísis
  Carvalho (Ferida central, Mentira que acredita, Arco projetado).` Isso
  mantém um único changelog da obra, mesmo quando várias skills editam
  `tapestria/`.

## Comandos

| Comando | O que faz |
|---|---|
| `/forja` | Cria ou aprofunda o personagem indicado pelo contexto da conversa. |
| `/forja:personagem [nome]` | Inicia o processo de criação completo para um personagem novo. |
| `/forja:arco [nome]` | Foca apenas no mapeamento do arco projetado (pilar 6). |
| `/forja:aprofundar [nome]` | Lê a ficha existente e propõe os pilares que faltam. |

## Regras de ouro

1. **Especificidade sempre.** "Personagem misterioso e poderoso" não é um
   pilar — é um clichê. Cada pilar precisa de um detalhe concreto e único
   daquele personagem.
2. **Profundidade vira comportamento, não adjetivo.** Ao descrever a Máscara
   ou a Contradição, dê um exemplo de como isso aparece numa cena (uma
   reação, uma fala, uma escolha) — não apenas nomeie o traço.
3. **Não force em todo personagem.** Reserve os seis pilares completos para
   quem tem arco. Personagens de cena única não precisam disso.
4. **Compatibilidade com o que já existe.** Nunca contradiga fatos já
   estabelecidos em `tapestria/` — se a profundidade proposta entrar em
   conflito, avise em vez de sobrescrever.
5. **Tudo em português brasileiro.**

## Auto-Aperfeiçoamento da Skill

Execute esta passagem ao final de uma sessão de criação/aprofundamento de
personagem. Não pule.

Distinga dois tipos de aprendizado:

- **Específico deste personagem** (a ferida, mentira, arco *deste*
  personagem) → vai para `tapestria/personagens/<nome>.md`. Não duplique
  aqui.
- **Técnica generalizável** (um padrão de profundidade psicológica que
  funcionaria para qualquer personagem, não só este) → é o foco desta seção.

### Passo 1 — Identifique padrões novos

Nesta sessão, usei algum padrão para um dos seis pilares — ou para mapear o
arco — que não está exemplificado em `references/tecnicas-de-profundidade.md`?

| Situação encontrada | Arquivo de destino |
|---|---|
| Novo padrão genérico de ferida/mentira/contradição/máscara, com exemplo | `references/tecnicas-de-profundidade.md` (seção do pilar correspondente) |
| Nova forma de mapear o arco projetado (estrutura diferente de 3 blocos) | `references/tecnicas-de-profundidade.md` (seção 6) |
| Campo que faria sentido existir na ficha estendida para todo personagem | `assets/modelo-personagem-forja.md` — **proponha ao usuário antes de aplicar**, já que afeta a compatibilidade com a Tapestry |

### Passo 2 — Critérios para adicionar

- Vem com um exemplo concreto e genérico (não os detalhes específicos deste
  personagem — generalize o padrão, mantendo o exemplo ilustrativo).
- Não duplica um padrão já presente — se for uma variação próxima, refine o
  exemplo existente.
- É realmente uma *técnica* (aplicável a outros personagens/obras), não um
  fato deste personagem.

### Passo 3 — Como adicionar

Edite `references/tecnicas-de-profundidade.md` na seção correspondente. Para
mudanças em `assets/modelo-personagem-forja.md`, proponha ao usuário primeiro
(mudança estrutural). Em seguida, adicione uma entrada em
`_evolucao-da-skill.md` (data, o que foi adicionado, em qual arquivo). Sem
acesso de escrita à pasta da skill, apresente a proposta em texto.

### Saída para o usuário

```
## Aprendizado da Skill (Forja de Personagens)
- [X] novo(s) padrão(ões): [liste, com arquivo de destino]
  → registrado em _evolucao-da-skill.md
- [ ] nenhum novo padrão nesta sessão
```

## Arquivos de referência

- `references/tecnicas-de-profundidade.md` — explicação detalhada de cada
  pilar, com exemplos.
- `assets/modelo-personagem-forja.md` — modelo de ficha estendido (seis
  pilares + arco projetado), compatível com `tapestria/personagens/`.
