---
name: metricas-de-legibilidade
description: "Métricas de Legibilidade (PT-BR): roda um script Python embutido (sem dependências externas) para diagnosticar prosa de ficção em português — Índice de Flesch adaptado para o português (Martins et al., 1996), variação no tamanho das frases (detecta MONOTONIA, não 'dificuldade'), ecos de palavras repetidas em janelas curtas, densidade de advérbios em '-mente', e comparação de métricas por personagem nos diálogos (para checar diferenciação de voz). É um diagnóstico ocasional — antes de fechar um capítulo, ou quando suspeitar que algo está repetitivo ou que dois personagens 'soam parecidos' — não algo a rodar a cada cena. Use quando o usuário pedir uma análise de legibilidade/repetição/monotonia, perguntar se um trecho está repetitivo, se dois personagens soam parecidos, ou usar /legibilidade, /legibilidade:personagens, /legibilidade:ecos."
---

# Métricas de Legibilidade (PT-BR)

## O que esta skill é

Um script Python embutido (`scripts/legibilidade.py`, biblioteca padrão
apenas — não precisa instalar nada) que calcula métricas quantitativas sobre
um trecho de prosa em português. Diferente de ferramentas de legibilidade
para textos informativos (que avaliam "fácil de entender = melhor"), aqui o
objetivo é **diagnóstico de craft de ficção**: detectar monotonia de ritmo,
repetições não-intencionais, tiques de advérbios, e diferenças (ou falta de
diferença) de voz entre personagens.

Veja `references/interpretacao-das-metricas.md` para como ler cada número no
contexto de ficção — números altos ou baixos não são "bons" ou "maus" por si
só.

## Quando ativar

- Quando o usuário pedir uma análise de legibilidade, repetição, ou
  monotonia de um trecho/capítulo;
- Quando suspeitar que um capítulo está "repetitivo" ou "arrastado" e quiser
  dados além da leitura;
- Quando quiser verificar se dois personagens estão "soando parecidos" nos
  diálogos;
- Comandos: `/legibilidade`, `/legibilidade:personagens`, `/legibilidade:ecos`.

Esta skill é um **diagnóstico ocasional**, não um passo automático de toda
revisão — não rode a cada cena.

## Como rodar

1. Salve o trecho a ser analisado num arquivo `.txt` (ou use um arquivo de
   capítulo já existente).
2. Rode:
   ```bash
   python3 scripts/legibilidade.py <arquivo.txt>
   ```
   Para salvar o relatório em arquivo em vez de imprimir:
   ```bash
   python3 scripts/legibilidade.py <arquivo.txt> relatorio.md
   ```
3. O script produz um relatório Markdown com: Índice de Flesch (PT-BR),
   variação no tamanho das frases, ecos de palavra, densidade de advérbios em
   "-mente", e (se aplicável) comparação por personagem.

### Comparação por personagem

Para a seção "Comparação por personagem", o script procura linhas no formato
`NOME: fala` no arquivo. Isso normalmente significa extrair as falas de
diálogo do trecho original para um arquivo temporário nesse formato antes de
rodar o script — ver `references/convencao-de-entrada.md` para como montar
esse arquivo a partir de uma cena normal (com travessões/aspas).

## Como interpretar (resumo)

- **Índice de Flesch**: quanto maior, "mais simples" a frase média —
  mas em ficção isso não é uma meta. Use para comparar **o mesmo
  personagem/narrador ao longo do livro** (mudanças grandes podem ser
  intencionais — ex.: narração mais densa numa cena de reflexão — ou
  acidentais). Não trate como "nota" do texto.
- **Variação no tamanho das frases**: coeficiente de variação baixo (script
  sinaliza abaixo de 0.3) pode indicar frases todas de tamanho parecido —
  um padrão associado a prosa monótona/robótica. Coeficiente alto geralmente
  é desejável em prosa narrativa (mistura de frases curtas e longas).
- **Ecos de palavra**: repetições próximas de uma mesma palavra de conteúdo.
  Algumas repetições são intencionais (ênfase, motivo — ver Tecelão de
  Temas); outras são acidentais. Avalie caso a caso, não corte
  automaticamente.
- **Advérbios em "-mente"**: sem limite "correto", mas uma densidade muito
  acima do normal para o autor pode indicar um tique a revisar.
- **Comparação por personagem**: diferenças grandes em Flesch/tamanho médio
  de frase entre personagens sugerem vozes diferenciadas; valores muito
  parecidos entre personagens que deveriam soar diferentes é um sinal para
  o Mestre do Diálogo trabalhar.

Detalhes e exemplos de cada métrica em
`references/interpretacao-das-metricas.md`.

## Integração com outras skills

- **Mestre do Diálogo**: a comparação por personagem é um dado de entrada
  para `/dialogo:perfil` — se duas vozes aparecem estatisticamente
  parecidas, isso é um sinal concreto para diferenciá-las.
- **Editor de Ritmo**: a variação no tamanho das frases se relaciona
  diretamente com ritmo de cena — frases curtas e cortadas aceleram, frases
  longas desaceleram.
- **Tecelão de Temas**: ecos de palavra podem ser motivos intencionais
  (rastreados em `tapestria/temas/motivos-e-simbolos.md`) — não assuma que
  toda repetição é erro.
- **Humanizador / DNA da Voz**: quando existir um perfil de voz do autor,
  as métricas deste script podem compor esse perfil (médias de referência
  do próprio autor, para comparação).

## Comandos

| Comando | O que faz |
|---|---|
| `/legibilidade` | Roda o relatório completo sobre o trecho/arquivo indicado. |
| `/legibilidade:personagens` | Foca na comparação por personagem (requer falas no formato `NOME: fala`). |
| `/legibilidade:ecos` | Foca na seção de ecos de palavra. |

## Regras de ouro

1. **Diagnóstico, não veredito.** Os números apontam onde olhar — a decisão
   de mudar (ou não) é sempre do autor.
2. **Compare consigo mesmo, não com um padrão externo.** Não existe "índice
   ideal" para ficção — o valor está em comparar capítulos/personagens entre
   si, ao longo do tempo.
3. **Repetição não é sempre erro.** Cheque com o Tecelão de Temas antes de
   sugerir cortar uma repetição que pode ser motivo intencional.
4. **Não rode a cada cena.** Use como checagem ocasional.
5. **Tudo em português brasileiro** — incluindo os comentários e mensagens
   do script.

## Auto-Aperfeiçoamento da Skill

Execute esta passagem depois de rodar e interpretar um relatório. Não pule.

Distinga dois tipos de aprendizado:

- **Específico desta obra** (ex.: "a Ísis costuma ter Flesch ~90 nos
  diálogos, isso é o normal dela") → não vai para os arquivos da skill;
  pode ser anotado em `tapestria/personagens/<nome>.md` pelo Mestre do
  Diálogo, se relevante.
- **Métrica/checagem nova generalizável** (algo que o script deveria medir
  mas não mede ainda) → é o foco desta seção.

### Passo 1 — Identifique necessidades novas

| Situação encontrada | Arquivo de destino |
|---|---|
| Uma métrica nova seria útil para diagnosticar prosa (ex.: proporção de diálogo vs. narração, densidade de verbos de ligação) e é viável calcular sem dependências externas | `scripts/legibilidade.py` (nova função) + `references/interpretacao-das-metricas.md` (como interpretar) |
| Um padrão de interpretação ficou claro (ex.: "coeficiente de variação abaixo de X costuma indicar Y neste tipo de cena") | `references/interpretacao-das-metricas.md` |
| Uma convenção de entrada diferente da `NOME: fala` seria útil | `references/convencao-de-entrada.md` |

### Passo 2 — Critérios para adicionar

- A métrica é calculável com a biblioteca padrão do Python (manter "sem
  dependências" é uma restrição de design desta skill).
- Vem com explicação de como interpretar o resultado em termos de craft de
  ficção, não só o número.
- Não duplica uma métrica existente.

### Passo 3 — Como adicionar

Edite `scripts/legibilidade.py` (nova função + integração em
`gerar_relatorio`) e `references/interpretacao-das-metricas.md`. Teste a
função antes de adicionar (rode o script num trecho de exemplo). Em seguida,
adicione uma entrada em `_evolucao-da-skill.md` (data, o que foi adicionado).
Sem acesso de escrita à pasta da skill, apresente a proposta em texto.

### Saída para o usuário

```
## Aprendizado da Skill (Métricas de Legibilidade)
- [X] nova(s) métrica(s)/interpretação(ões): [liste, com arquivo de destino]
  → registrado em _evolucao-da-skill.md
- [ ] nenhuma novidade nesta sessão
```

## Arquivos de referência

- `references/interpretacao-das-metricas.md` — como ler cada métrica no
  contexto de ficção, com exemplos.
- `references/convencao-de-entrada.md` — formato `NOME: fala` para a
  comparação por personagem.
- `scripts/legibilidade.py` — o script (sem dependências externas).
