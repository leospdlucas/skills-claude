# Guia do Kit de Escritor

Referência rápida de como as 7 skills se encaixam, a estrutura de arquivos
em `tapestria/`, e todos os comandos.

## As 7 skills

| Skill | O que faz | Onde escreve em `tapestria/` |
|---|---|---|
| **tapestry** | Base de conhecimento do universo: personagens, lugares, facções, regras do mundo, linha do tempo, fios narrativos. Aprende sozinha após cada cena. | tudo (orquestradora) |
| **forja-de-personagens** | Profundidade psicológica: ferida central, mentira que acredita, desejo x necessidade, contradição, máscara, arco projetado. | `personagens/<nome>.md` (seções extras) |
| **tecelao-de-temas** | Tema central como pergunta/tensão; 4 camadas de subtexto; motivos e símbolos recorrentes. | `temas/tema-central.md`, `temas/motivos-e-simbolos.md` |
| **mestre-do-dialogo** | Remove exposition dump, monólogos sem fricção, "sentimento dito"; diferencia vozes nos diálogos. | `personagens/<nome>.md` (perfil de diálogo) |
| **editor-de-ritmo** | Ritmo interno de cena, ganchos de fecho de capítulo, técnicas de abertura. | (não escreve em tapestria/ diretamente) |
| **metricas-de-legibilidade** | Script Python PT-BR: Flesch adaptado, monotonia, ecos de palavra, advérbios em "-mente", comparação por personagem. | (ferramenta de diagnóstico, sem escrita própria) |
| **dna-da-voz** | Perfil de voz narrativa (por POV) a partir de amostras de prosa do autor. | `dna-da-voz.md` ou `vozes-narrativas/<nome>.md` |

## Como tudo se encaixa

**Antes de começar um projeto** (faça uma vez, no início):

1. `/tapestry:iniciar` — cria a pasta `tapestria/`. Se já houver capítulos
   escritos, oferece varredura inicial para popular a base.
2. `/tema:definir` — define o tema central como pergunta/tensão (não como
   moral).
3. Forja de Personagens — cria os protagonistas/antagonistas principais com
   os seis pilares de profundidade.
4. `/voz:perfil` (opcional) — se você tiver amostras da sua própria escrita,
   cria o perfil de voz narrativa por POV.

**A cada capítulo** (ciclo que se repete):

1. **Escrever ou continuar** — o assistente consulta `tapestria/` (fatos
   estabelecidos) e aplica o perfil de voz, se existir.
2. **Aprendizado automático** — roda sozinho, sem pedir: a Tapestry (Fase 3)
   extrai fatos novos do trecho e atualiza personagens, lugares, regras,
   linha do tempo e fios narrativos.
3. **Revisão sob demanda** — conforme a necessidade:
   - `/ritmo`, `/ritmo:gancho`, `/ritmo:abertura` — ritmo de cena, fecho,
     abertura.
   - `/dialogo:revisar`, `/dialogo:perfil` — craft de diálogo e
     diferenciação de voz.
   - `/tema:analisar`, `/tema:simbolismo` — camadas de subtexto e motivos.
   - `/legibilidade` — diagnóstico ocasional (não a cada capítulo).
4. Volta ao passo 1 para o próximo capítulo.

**Periodicamente** (a cada alguns capítulos, ou antes de fechar uma parte do
livro):

- `/tapestry:verificar` — auditoria de continuidade completa contra toda a
  base (física, regras, geografia, linha do tempo, fios narrativos,
  segredos/ironia dramática).
- `/tapestry:indice` — regenera `_indice-geral.md` (útil em universos
  grandes).

## Estrutura completa de `tapestria/`

```
tapestria/
├── _indice-geral.md            ← painel: lista tudo, com status e link
├── _registro-de-alteracoes.md  ← changelog ÚNICO da obra (todas as skills escrevem aqui)
├── _pendencias-de-revisao.md   ← contradições/dúvidas para decisão do autor
├── dna-da-voz.md                (ou vozes-narrativas/<nome>.md, se multi-POV)
├── personagens/
│   └── <nome>.md                ← ficha base (Tapestry) + pilares (Forja) + perfil de diálogo (Mestre do Diálogo)
├── lugares/
│   └── <nome>.md
├── faccoes/
│   └── <nome>.md
├── regras-do-mundo/
│   ├── magia-e-tecnologia.md
│   ├── geografia-e-historia.md
│   ├── sociedade-e-cultura.md
│   └── religiao-e-cosmologia.md
├── linha-do-tempo/
│   └── cronologia.md
├── fios-narrativos/
│   ├── promessas-e-pagamentos.md
│   └── perguntas-abertas.md
└── temas/
    ├── tema-central.md
    └── motivos-e-simbolos.md
```

## Os dois tipos de relatório

- **`tapestria/_registro-de-alteracoes.md`** — changelog da **obra**.
  Qualquer skill que altera `tapestria/` (Tapestry, Forja, Tecelão, Mestre do
  Diálogo, DNA da Voz) registra uma linha aqui. Um arquivo só, ordem
  cronológica, mais recente no topo.
- **`_evolucao-da-skill.md`** (um por skill, dentro do pacote de cada skill)
  — changelog da **própria ferramenta**. Quando uma skill aprende uma técnica
  generalizável nova (não específica desta obra), ela documenta em
  `references/` e registra aqui.

## Referência de comandos

| Comando | Skill |
|---|---|
| `/tapestry`, `/tapestry:iniciar`, `/tapestry:ficha`, `/tapestry:atualizar`, `/tapestry:verificar`, `/tapestry:linha-do-tempo`, `/tapestry:fios`, `/tapestry:indice` | tapestry |
| `/forja`, `/forja:personagem`, `/forja:arco`, `/forja:aprofundar` | forja-de-personagens |
| `/tema`, `/tema:definir`, `/tema:analisar`, `/tema:simbolismo`, `/tema:motivos` | tecelao-de-temas |
| `/dialogo`, `/dialogo:revisar`, `/dialogo:perfil`, `/dialogo:subtexto` | mestre-do-dialogo |
| `/ritmo`, `/ritmo:gancho`, `/ritmo:abertura` | editor-de-ritmo |
| `/legibilidade`, `/legibilidade:personagens`, `/legibilidade:ecos` | metricas-de-legibilidade |
| `/voz`, `/voz:perfil`, `/voz:aplicar` | dna-da-voz |

## Pendência

- **`verificador-de-consistencia`** (skill antiga): pode ser desinstalada. A
  Tapestry (incluindo o modo ad-hoc da Fase 4) cobre tudo que ela fazia, e
  mais.
- **`humanizador`**: continua como está, sem alterações — útil para seus
  textos de negócio/igreja. Para narração de ficção, use `dna-da-voz` em vez
  dele.

## Instalação

Cada skill é um arquivo `.skill` (zip com `SKILL.md` + `references/` +
`assets/` + scripts, quando houver). No Cowork: **Customize > Skills > "+" >
Upload**, um arquivo por vez.
