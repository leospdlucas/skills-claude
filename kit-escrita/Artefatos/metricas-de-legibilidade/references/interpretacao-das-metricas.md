# Interpretação das Métricas

Como ler cada saída de `scripts/legibilidade.py` no contexto de craft de
ficção — não como nota de "qualidade do texto".

## Índice de Flesch (adaptado PT-BR)

Fórmula (Martins, Ghiraldelo, Nunes & Oliveira Jr., 1996):

```
ILF = 248,835 − 1,015 × (palavras/frase) − 84,6 × (sílabas/palavra)
```

Faixas aproximadas (adaptadas da literatura sobre o índice):

| Faixa | Classificação |
|---|---|
| 75-100 | muito fácil |
| 50-75 | fácil/médio |
| 25-50 | difícil |
| 0-25 | muito difícil |

**Limitações importantes:**
- A contagem de sílabas é uma aproximação (grupos de vogais) — hiatos como
  em "saída" podem ser subcontados. Trate o índice como uma medida
  *relativa*, não absoluta.
- Em ficção, "fácil" não é uma meta. Narração densa/reflexiva pode ter Flesch
  mais baixo de propósito; diálogo rápido tende a Flesch mais alto. Isso é
  esperado.

**Como usar de forma útil:**
- Compare o **mesmo narrador/personagem** entre capítulos — uma queda
  brusca pode indicar uma cena que ficou involuntariamente mais densa (ou
  intencionalmente, se for uma escolha de ritmo).
- Compare **personagens entre si** nos diálogos — diferenças grandes sugerem
  vozes diferenciadas (ver seção "Comparação por personagem" abaixo).

## Variação no tamanho das frases (coeficiente de variação)

Coeficiente de variação = desvio padrão ÷ média do tamanho das frases (em
palavras).

- **Baixo (< 0.3)**: frases com tamanhos parecidos. Em textos informativos
  isso pode ser neutro, mas em narrativa costuma soar monótono ou
  "robótico" — o mesmo princípio do humanizador ("todos os parágrafos têm
  aproximadamente o mesmo comprimento"), aplicado a frases.
- **Alto (> 0.3)**: mistura de frases curtas e longas — geralmente desejável
  em prosa narrativa, cria ritmo.
- **Muito alto, com muitas frases de 1-2 palavras**: pode ser uma escolha de
  estilo (frases fragmentadas para tensão) — verifique se é intencional ou
  se há fragmentos de frase que deveriam ser unidos.

**Como usar:** se um capítulo inteiro tem coeficiente baixo, releia
procurando por um padrão "sujeito + verbo + complemento" repetido em
sequência — esse é o padrão mais comum por trás de baixa variação.

## Ecos de palavra

Lista palavras de conteúdo (4+ letras, fora de uma lista de palavras comuns)
que se repetem dentro de uma janela de ~30 palavras.

**Como avaliar cada eco:**
- A repetição está **chamando atenção para si** (o leitor provavelmente
  notaria)? Se sim, considerar variar.
- A repetição é **intencional** — um motivo (ver Tecelão de Temas), um tique
  de um personagem específico (ver Mestre do Diálogo), ou ênfase deliberada?
  Se sim, manter.
- A repetição é de uma palavra **funcionalmente neutra** no contexto (ex.:
  "olhou" usado para duas ações de observação diferentes em uma cena onde
  há pouco vocabulário alternativo natural)? Avaliar se vale a troca ou se
  forçaria um sinônimo artificial.

Não trate a lista como uma lista de "erros" — é um ponto de partida para
revisão seletiva.

## Densidade de advérbios em "-mente"

Não há um número "correto". O valor é útil para:

- Comparar capítulos entre si — um capítulo com densidade muito acima da
  média do livro pode ter sido escrito num "modo" diferente (revisão rápida,
  trecho ditado, etc.) e merece uma segunda passada.
- Identificar advérbios específicos que se repetem nos exemplos listados —
  às vezes é a mesma palavra ("realmente", "definitivamente") usada como
  intensificador vazio repetidamente, mais do que muitos advérbios
  diferentes.

## Comparação por personagem

Para cada personagem com falas suficientes no formato `NOME: fala`, o
relatório mostra Flesch, média de palavras por frase, e desvio padrão das
frases.

**Como avaliar:**
- Personagens com papéis/educação/idades muito diferentes que têm números
  muito parecidos → candidato a trabalho do Mestre do Diálogo
  (`/dialogo:perfil`).
- Personagens que deveriam ser parecidos (ex.: irmãos com educação similar)
  tendo números muito diferentes não é necessariamente um problema — pode
  refletir personalidades diferentes (um mais verboso, outro mais seco).
- Poucas falas (menos de ~10 frases) tornam a comparação pouco confiável —
  trate como indicativo, não conclusivo, para personagens com poucas
  aparições.
