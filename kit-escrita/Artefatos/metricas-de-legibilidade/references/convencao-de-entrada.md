# Convenção de Entrada — `NOME: fala`

O script `legibilidade.py` calcula a "Comparação por personagem" procurando,
linha a linha, o padrão:

```
NOME: texto da fala
```

Onde `NOME` é uma palavra ou poucas palavras iniciadas em maiúscula, seguida
de dois-pontos, no começo da linha.

## Como montar o arquivo de entrada a partir de uma cena normal

Uma cena normal tem o diálogo formatado com travessões/aspas e narração
misturada:

```
— Você viu isso? — perguntou Ísis, sem se virar.

Davi se levantou, esfregando os olhos.

— Pode ser só um pescador — disse ele.
```

Para gerar a comparação por personagem, extraia apenas as falas (sem a
narração/tags) para um arquivo separado, atribuindo o personagem:

```
ÍSIS: Você viu isso?
DAVI: Pode ser só um pescador.
```

**Importante:** este arquivo de extração é **temporário**, usado só para
alimentar o script — não é o texto final do capítulo, e não deve substituir
ou ser confundido com `tapestria/personagens/<nome>.md`.

## Quando vale a pena gerar esse arquivo

- Ao investigar especificamente se duas vozes estão diferenciadas
  (`/legibilidade:personagens` ou a pedido do Mestre do Diálogo).
- Não é necessário para o relatório geral (Flesch do trecho todo, variação de
  frases, ecos, advérbios) — essas seções funcionam com o texto da cena
  normal, sem extração.

## Limitações

- Personagens com nomes compostos longos ou com partículas (ex.: "Maria da
  Silva") podem não casar perfeitamente com o padrão — use um nome curto
  consistente (ex.: "MARIA") na extração, independente de como o nome
  aparece no texto final.
- O padrão também pode capturar falsos positivos se a narração tiver linhas
  que começam com "Palavra:" por outro motivo (ex.: um título de seção). Para
  trechos extraídos especificamente para este script, isso raramente é um
  problema.
