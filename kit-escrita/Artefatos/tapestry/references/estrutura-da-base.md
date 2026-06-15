# Estrutura da base de conhecimento (`tapestria/`)

Este documento define o esquema completo da pasta `tapestria/`: o que cada
arquivo contém, o frontmatter (cabeçalho YAML) esperado em cada tipo de ficha,
e convenções de nomenclatura. Use isto como referência ao criar a base (Fase 0)
e ao criar novas fichas (Fase 3).

## Convenções gerais

- **Nomes de arquivo**: minúsculas, sem acentos, espaços trocados por hífen.
  Ex.: personagem "Ísis Carvalho" → `isis-carvalho.md`. Lugar "Porto Velho dos
  Ventos" → `porto-velho-dos-ventos.md`.
- **Frontmatter**: todo arquivo de entidade (personagem, lugar, facção, regra,
  fio narrativo) começa com um bloco YAML entre `---`. Os campos abaixo são a
  base mínima; a skill pode adicionar campos extras conforme o gênero da obra
  exigir (ex.: `nivel_de_magia`, `especie`, `casa_nobre`), desde que documente
  o novo campo na primeira vez que for usado.
- **Citação de origem**: qualquer fato deve poder ser rastreado até uma fonte.
  Use o formato `(Cap. 7, cena 2)` ou, se o projeto não usa capítulos
  numerados, o nome do arquivo/cena (`(arquivo: rascunho-praia.md)`).
- **Datas**: use `AAAA-MM-DD` para `ultima_atualizacao`.

## `_indice-geral.md`

Painel de controle. Uma tabela por tipo de entidade:

```markdown
# Índice Geral — <Nome da Obra>

_Atualizado em: AAAA-MM-DD_

## Personagens
| Nome | Status | Primeira aparição | Última atualização | Arquivo |
|---|---|---|---|---|
| Ísis Carvalho | viva | Cap. 1 | 2026-06-10 | personagens/isis-carvalho.md |

## Lugares
| Nome | Tipo | Primeira aparição | Última atualização | Arquivo |
|---|---|---|---|---|

## Facções
| Nome | Status | Primeira aparição | Última atualização | Arquivo |
|---|---|---|---|---|

## Regras do mundo
| Categoria | Última atualização | Arquivo |
|---|---|---|

## Fios narrativos abertos
| Fio | Plantado em | Status | Arquivo |
|---|---|---|---|
```

Pode ser regenerado automaticamente via `scripts/atualizar_indice.py`.

## `_registro-de-alteracoes.md`

Changelog cronológico, mais recente no topo:

```markdown
# Registro de Alterações

## 2026-06-14 — Cap. 12, cena 3
- Novo personagem: Davi Quental (primeira aparição).
- Atualizado: Ísis Carvalho — revelado medo de espaços fechados.
- Linha do tempo: adicionado evento "Incêndio na Torre Norte" (ano 3 da história).
- Fio narrativo: "carta lacrada de Mirela" plantada.
```

## `_pendencias-de-revisao.md`

Lista de contradições/dúvidas que precisam de decisão humana:

```markdown
# Pendências de Revisão

## [ABERTO] Cor dos olhos de Ísis Carvalho
- Base atual (personagens/isis-carvalho.md): olhos castanhos (Cap. 1).
- Texto novo (Cap. 14, cena 1): "seus olhos verdes brilharam".
- Sugestão: confirmar qual está correto e, se for mudança intencional
  (ex.: efeito de magia), documentar o motivo na ficha.
```

Itens resolvidos são marcados `[RESOLVIDO: <decisão>]` e podem ser movidos para
o final do arquivo ou removidos, à critério do usuário.

## `personagens/<nome>.md`

```yaml
---
tipo: personagem
nome: Ísis Carvalho
apelidos: ["Ixi"]
status: viva            # viva | morta | desaparecida | desconhecido | transformada
especie: humana
primeira_aparicao: "Cap. 1"
ultima_atualizacao: "2026-06-14"
---

## Aparência física
- Olhos castanhos (Cap. 1).
- Cicatriz no antebraço esquerdo, ganhada no naufrágio (Cap. 3).

## Personalidade
- Pragmática, esconde nervosismo com humor ácido (Cap. 1, 4).

## Histórico / Background
- Cresceu no Porto Velho dos Ventos; órfã desde os 9 anos (Cap. 2).

## Relações
- Davi Quental: aliado desde Cap. 12; ainda não sabe que ele é espião (Cap. 12).

## Arco narrativo
- Objetivo declarado: encontrar o irmão desaparecido (Cap. 1).
- Mudança em curso: aprendendo a confiar em outros (Cap. 8 → em andamento).

## Segredos
- [Conhecido pelo leitor, não pela Ísis] Davi é espião da Coroa (Cap. 11).
- [Conhecido pela Ísis, não revelado ao leitor até Cap. 9] Ela já matou alguém.

## Voz e maneirismos de fala
- Fala curta, irônica; evita "eu sinto" — substitui por "acho que".

## Notas de continuidade
- Medo de espaços fechados revelado no Cap. 12 — checar se contradiz a cena
  do porão no Cap. 3 (ela ficou ali sem reação registrada).
```

## `lugares/<nome>.md`

```yaml
---
tipo: lugar
nome: Porto Velho dos Ventos
categoria: cidade        # cidade | região | edifício | planeta | reino | outro
primeira_aparicao: "Cap. 1"
ultima_atualizacao: "2026-06-14"
---

## Descrição geral
## Geografia e clima
- Fica a 3 dias de viagem a cavalo da Capital (Cap. 5).

## História do lugar
## Habitantes / facções presentes
## Regras locais (se diferentes do restante do mundo)
## Notas de continuidade
```

## `faccoes/<nome>.md`

```yaml
---
tipo: faccao
nome: Coroa de Ferro
status: ativa            # ativa | extinta | em conflito | dissolvida
primeira_aparicao: "Cap. 2"
ultima_atualizacao: "2026-06-14"
---

## Objetivo / motivação
## Estrutura / hierarquia
## Membros notáveis
## Relações com outras facções
## Notas de continuidade
```

## `regras-do-mundo/*.md`

Um arquivo por categoria temática (crie novas categorias se o gênero exigir,
ex.: `tecnologia-e-naves.md` para sci-fi):

```yaml
---
tipo: regra-do-mundo
categoria: magia-e-tecnologia
ultima_atualizacao: "2026-06-14"
---

## Regra
- Magia consome a memória de quem a usa: 1 lembrança por feitiço de nível alto
  (Cap. 4).

## Exceções conhecidas
## Onde foi estabelecido
- Cap. 4, explicação do Mestre Tobar.

## Implicações para a trama
- Personagens que usam muita magia devem mostrar perda de memória progressiva —
  checar consistência a partir do Cap. 10.
```

## `linha-do-tempo/cronologia.md`

```markdown
# Cronologia

> Formato: ano/dia relativo ao "Ano 0 da história" (ajuste a referência conforme
> o calendário da obra). Sempre que possível, vincule ao capítulo/cena.

| Quando (in-universe) | Evento | Onde aparece | Personagens envolvidos |
|---|---|---|---|
| Ano -20 | Incêndio na Torre Norte | Mencionado retrospectivamente (Cap. 12) | Mestre Tobar (testemunha) |
| Ano 0, Dia 1 | Início da história — Ísis chega ao porto | Cap. 1 | Ísis |
| Ano 0, Dia 4 | Naufrágio | Cap. 3 | Ísis, tripulação |
```

## `fios-narrativos/promessas-e-pagamentos.md`

```markdown
# Promessas e Pagamentos (armas de Chekhov)

| Fio | Plantado em | Status | Pago em | Notas |
|---|---|---|---|---|
| Carta lacrada de Mirela | Cap. 6 | aberto | — | Ísis carrega sem abrir desde Cap. 6. |
| Cicatriz misteriosa de Davi | Cap. 9 | pago | Cap. 15 | Revelada como marca de tortura na prisão real. |
```

## `fios-narrativos/perguntas-abertas.md`

```markdown
# Perguntas Abertas

| Pergunta levantada | Onde | Resposta esperada até | Status |
|---|---|---|---|
| Quem matou o pai de Ísis? | Cap. 2 | — | aberta |
| O que há atrás da porta lacrada do porão? | Cap. 3 | Cap. 16 (planejado) | aberta |
```
