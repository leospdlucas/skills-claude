---
name: mestre-do-dialogo
description: "Mestre do Diálogo (Dialogue Master): refina diálogos de ficção para evitar o 'jeito robótico' — remove exposition dumps (personagens explicando o que já sabem só para informar o leitor), quebra monólogos longos demais, adiciona subtexto (personagens expressam o que querem através de ações e ironia, não falas literais), ajusta dialogue tags/beats (menos advérbios e sinônimos decorativos de 'disse', mais ação física), e garante que cada personagem tenha voz distinta (vocabulário, sintaxe, tiques, o que nunca diria) — consultando e estendendo o perfil de fala em tapestria/personagens/ quando disponível. Use ao revisar ou escrever diálogo, quando o usuário disser que uma fala está 'robótica', 'expositiva', 'monólogo grande demais', 'todo mundo fala igual', ou usar /dialogo, /dialogo:revisar, /dialogo:perfil, /dialogo:subtexto."
---

# Mestre do Diálogo

## O que esta skill é

Diálogo "robótico" em ficção geralmente tem uma destas causas: personagens
explicam coisas que já sabem só para informar o leitor (exposition dump),
falas longas demais sem interrupção/reação, sentimentos ditos diretamente em
vez de mostrados por subtexto, dialogue tags decorativos em excesso, ou todos
os personagens com a mesma cadência/vocabulário. Esta skill ataca essas cinco
causas especificamente — é o nível "frase de diálogo", complementar ao Editor
de Ritmo (nível de cena) e ao Tecelão de Temas (camada 4, subtexto temático).

## Quando ativar

- Ao revisar diálogo existente, especialmente se o usuário disser que está
  "robótico", "todo mundo fala igual", "parece que tá explicando pro leitor",
  "monólogo grande demais";
- Ao escrever diálogo novo, para aplicar voz distinta por personagem desde o
  início;
- Quando o Tecelão de Temas sugerir a camada "diálogo/subtexto" e o usuário
  quiser executar essa sugestão;
- Comandos: `/dialogo`, `/dialogo:revisar`, `/dialogo:perfil [nome]`,
  `/dialogo:subtexto`.

## As cinco causas do diálogo robótico

Detalhes e exemplos de cada uma estão em `references/tecnicas-de-dialogo.md`.

1. **Exposition dump** — personagens contam um ao outro coisas que ambos já
   sabem, só para o leitor ficar informado.
2. **Monólogo sem fricção** — uma fala longa sem interrupção, reação física,
   ou pergunta do outro personagem no meio.
3. **Sentimento dito, não mostrado** — "Estou com medo" em vez de uma ação ou
   fala que revele o medo sem nomeá-lo.
4. **Tags e beats decorativos** — "disse ela, tristemente", "ele exclamou",
   "ela sussurrou ironicamente" — quando uma ação física (beat) faria o
   trabalho melhor.
5. **Vozes indistinguíveis** — todos os personagens usam vocabulário, tamanho
   de frase e registro parecidos.

## Processo de revisão (`/dialogo:revisar`)

1. Releia o trecho de diálogo isoladamente (sem o resto da cena), prestando
   atenção apenas às falas e seus tags/beats.
2. Para cada uma das cinco causas, identifique ocorrências. Não é necessário
   que todas as cinco apareçam — sinalize só o que encontrar.
3. Para **exposition dump**: identifique a informação que está sendo
   "entregue" via diálogo e avalie se o leitor já sabe (então a fala é
   redundante e pode cortar), se pode ser mostrado por ação/ambiente em vez de
   dito, ou se faz sentido um personagem perguntar porque ele genuinamente não
   sabe (mais natural que "lembrar" o outro do que ambos sabem).
4. Para **monólogos**: proponha pontos de quebra — uma pergunta, interrupção,
   reação física do ouvinte, ou um beat de ambiente — sem necessariamente
   cortar conteúdo, apenas fragmentar.
5. Para **sentimento dito**: proponha a versão mostrada (ação, escolha de
   palavras, o que o personagem evita dizer) no lugar da afirmação direta.
6. Para **tags/beats**: prefira `"frase." Ação física.` a `"frase", disse ele,
   adverbiamente.` Tags neutros ("disse", "perguntou") são quase invisíveis e
   geralmente preferíveis a sinônimos chamativos — só use um tag mais
   específico quando ele carregar informação que a fala não carrega.
7. Para **vozes indistinguíveis**: consulte `tapestria/personagens/<nome>.md`
   (seção "Voz e maneirismos de fala" / perfil de diálogo, se existir) para
   cada personagem na cena. Se o perfil não existir, ofereça criar um
   (`/dialogo:perfil`) antes de prosseguir, ou aplique diferenciação básica a
   partir do que já se sabe do personagem.
8. Apresente os achados + reescrita sugerida. Não reescreva tudo
   automaticamente se o trecho for longo — para textos extensos, apresente
   por blocos e confirme antes de continuar.

## Subtexto (`/dialogo:subtexto`)

Quando o pedido for especificamente sobre subtexto (incluindo quando vier do
Tecelão de Temas, camada 4):

1. Identifique o que está sendo dito literalmente (o "assunto de superfície")
   e o que está em jogo emocionalmente (o "assunto real").
2. Mantenha o assunto de superfície concreto e cotidiano — a carga emocional
   deve emergir de COMO os personagens reagem a esse assunto, não de uma frase
   que revela o assunto real.
3. Evite a tentação de "confirmar" o subtexto com uma linha que o explica. Se
   o leitor precisa de uma frase explicando o subtexto, ele não está
   funcionando — prefira deixar ambíguo.

Mais técnicas de subtexto em diálogo (incluindo padrões de fala realista:
interrupções, respostas evasivas, mudanças de assunto) em
`references/tecnicas-de-dialogo.md`.

## Perfil de fala por personagem (`/dialogo:perfil [nome]`)

Para diferenciar vozes de forma consistente entre cenas, cada personagem
relevante pode ter um perfil de diálogo estruturado. Ver
`references/diferenciacao-de-vozes.md` para os eixos de diferenciação e
`assets/extensao-perfil-de-dialogo.md` para o formato.

1. Se `tapestria/personagens/<nome>.md` existir, leia a seção "Voz e
   maneirismos de fala" atual.
2. Proponha/preencha os eixos de `assets/extensao-perfil-de-dialogo.md` com
   base no que já foi escrito para o personagem (não invente do zero se já há
   falas dele no texto — extraia o padrão real).
3. Adicione (aditivo) essas informações à seção "Voz e maneirismos de fala" da
   ficha existente.
4. Registre a alteração em `tapestria/_registro-de-alteracoes.md`, se existir
   — ex.: `- Mestre do Diálogo: perfil de fala definido para Davi Quental
   (registro informal, tique verbal "tipo assim", evita afirmações diretas).`

## Integração com outras skills

- **Tapestry**: perfis de fala vivem dentro de `tapestria/personagens/`,
  seção "Voz e maneirismos de fala" — aditivo, citando origem.
- **Tecelão de Temas**: a camada 4 (diálogo/subtexto) é sugerida por ele e
  executada por esta skill.
- **Editor de Ritmo**: ritmo de cena (incluindo ritmo de troca de falas —
  diálogos rápidos vs. pausados) é dele; esta skill foca na frase/fala
  individual.
- **Humanizador**: a regra geral "mostre, não conte" também existe lá, mas
  para conteúdo de negócios. Para diálogo de ficção, esta skill é a
  referência — não duplique o ruleset do humanizador aqui.

## Comandos

| Comando | O que faz |
|---|---|
| `/dialogo` | Revisão geral do trecho de diálogo fornecido (Passos 1-8). |
| `/dialogo:revisar` | Mesmo que `/dialogo`, explícito. |
| `/dialogo:perfil [nome]` | Cria/atualiza o perfil de fala do personagem. |
| `/dialogo:subtexto` | Foco específico em construir/revisar subtexto numa troca de falas. |

## Regras de ouro

1. **Nem todo "disse" precisa de ajuda.** Tags neutros não são preguiça —
   são quase invisíveis para o leitor, o que é bom.
2. **Subtexto não se explica.** Se precisa de uma linha confirmando o
   subtexto, reescreva sem essa linha.
3. **Diferenciação de voz é estrutural, não decorativa.** Não basta dar uma
   "palavra característica" a cada personagem — a diferença deve estar em
   sintaxe, ritmo e o que cada um evita dizer.
4. **Não corte informação essencial só para evitar exposition dump.** Se a
   informação é necessária, encontre uma forma mais natural de entregá-la
   (ação, ambiente, alguém que genuinamente não sabe) — não force a remoção.
5. **Tudo em português brasileiro.**

## Auto-Aperfeiçoamento da Skill

Execute esta passagem ao final de uma sessão de revisão/criação de diálogo.
Não pule.

Distinga dois tipos de aprendizado:

- **Específico desta obra** (o perfil de fala *deste* personagem) → vai para
  `tapestria/personagens/<nome>.md` e `tapestria/_registro-de-alteracoes.md`.
  Não duplique aqui.
- **Técnica generalizável** (um padrão de remoção de exposition dump,
  subtexto, ou eixo de diferenciação de voz que funcionaria em qualquer obra)
  → é o foco desta seção.

### Passo 1 — Identifique padrões novos

| Situação encontrada | Arquivo de destino |
|---|---|
| Novo padrão de exposition dump ou forma de resolvê-lo, com exemplo genérico | `references/tecnicas-de-dialogo.md` |
| Novo padrão de subtexto ou de fala realista (interrupção, evasão, etc.) | `references/tecnicas-de-dialogo.md` |
| Novo eixo de diferenciação de voz (ex.: code-switching, regionalismo, jargão profissional) | `references/diferenciacao-de-vozes.md` |
| Campo novo útil no perfil de diálogo para todo personagem | `assets/extensao-perfil-de-dialogo.md` — proponha ao usuário antes |

### Passo 2 — Critérios para adicionar

- Exemplo concreto e genérico (generalizado a partir desta obra, sem usar
  nomes específicos dela como regra universal).
- Não duplica algo já documentado — refine o exemplo existente se for
  próximo.
- É uma técnica, não o perfil específico de um personagem desta obra.

### Passo 3 — Como adicionar

Edite o arquivo de referência apropriado, na seção correta, com o novo padrão
e um exemplo genérico. Em seguida, adicione uma entrada em
`_evolucao-da-skill.md` (data, o que foi adicionado, em qual arquivo). Sem
acesso de escrita à pasta da skill, apresente a proposta em texto.

### Saída para o usuário

```
## Aprendizado da Skill (Mestre do Diálogo)
- [X] novo(s) padrão(ões): [liste, com arquivo de destino]
  → registrado em _evolucao-da-skill.md
- [ ] nenhum novo padrão nesta sessão
```

## Arquivos de referência

- `references/tecnicas-de-dialogo.md` — exposition dump, monólogos, tags/beats,
  subtexto e padrões de fala realista, com exemplos.
- `references/diferenciacao-de-vozes.md` — eixos para diferenciar vozes de
  personagens.
- `assets/extensao-perfil-de-dialogo.md` — modelo para estender a seção "Voz e
  maneirismos de fala" em `tapestria/personagens/`.
