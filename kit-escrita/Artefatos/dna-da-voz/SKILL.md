---
name: dna-da-voz
description: "DNA da Voz: analisa 3-5+ páginas de prosa narrativa ORIGINAL do autor (não gerada por IA) para extrair um perfil de voz — ponto de vista/tempo verbal, estatísticas de frase e parágrafo, hábitos de pontuação, como o monólogo interior é renderizado, densidade e foco descritivo, vocabulário recorrente, o que o autor evita, e convenções de diálogo. Salva o perfil em tapestria/ (um por narrador/POV, se o livro tiver múltiplos) e instrui o assistente a aplicá-lo ao escrever/continuar a narração, sem virar caricatura dos próprios tiques do autor. É o equivalente, para narração de ficção, da 'Calibração de Voz' do humanizador (focada em conteúdo de negócios/marketing) — não a substitui. Use quando o usuário pedir para 'escrever no meu estilo', 'continuar com a minha voz', fornecer uma amostra de escrita própria, ou usar /voz, /voz:perfil, /voz:aplicar."
---

# DNA da Voz — Perfil de Voz Narrativa

## O que esta skill é

O humanizador já tem uma "Calibração de Voz" — mas ela foi desenhada para
conteúdo de negócios/marketing (evitar buzzwords corporativos, formato de
post de LinkedIn etc.). Voz **narrativa de ficção** é outra coisa: o que
importa é como a narração descreve, como o monólogo interior aparece, ritmo
de frase na prosa (não em posts), pontuação característica, e o que o autor
nunca escreveria.

Esta skill faz para narração de ficção o que a Calibração de Voz faz para
conteúdo de negócios: analisa amostras reais do autor e produz um perfil
reutilizável — mas com eixos específicos de prosa narrativa, salvo em
`tapestria/` para persistir entre sessões (a Calibração de Voz do
humanizador não persiste um arquivo; aqui, persiste).

## Quando ativar

- Quando o usuário fornecer uma amostra da própria escrita (não gerada por
  IA) e pedir para "escrever no meu estilo" ou "continuar com a minha voz";
- Antes de uma sessão longa de escrita/continuação, se ainda não existir um
  perfil de voz para o narrador/POV em questão;
- Comandos: `/voz`, `/voz:perfil`, `/voz:aplicar`.

## Construindo o perfil (`/voz:perfil`)

1. Peça (se ainda não fornecido) **3-5 páginas (ou mais) de prosa narrativa
   original do autor** — não texto já revisado por IA, e idealmente do MESMO
   narrador/POV que será perfilado. Diálogo isolado não é suficiente (isso é
   trabalho do Mestre do Diálogo); precisa de narração.
2. Se o livro tem **múltiplos POVs com vozes narrativas diferentes**, um
   perfil por POV é o ideal — pergunte qual narrador está sendo perfilado.
3. Analise a amostra nos eixos descritos em `references/eixos-de-analise.md`:
   ponto de vista/tempo verbal, estatísticas de frase/parágrafo, pontuação,
   monólogo interior, densidade/foco descritivo, vocabulário recorrente, o
   que o autor evita, convenções de diálogo.
4. Se a skill **Métricas de Legibilidade** estiver disponível, rode
   `scripts/legibilidade.py` sobre a amostra para obter números de baseline
   (Flesch, variação de frase) — inclua no perfil como referência numérica,
   não como meta.
5. Salve o perfil:
   - Único narrador: `tapestria/dna-da-voz.md`
   - Múltiplos POVs: `tapestria/vozes-narrativas/<nome-do-pov>.md`
   (modelo em `assets/modelo-perfil-de-voz.md`)
6. Registre em `tapestria/_registro-de-alteracoes.md`, se existir — ex.:
   `- DNA da Voz: perfil de voz narrativa criado para [POV/autor], baseado em
   ~4500 palavras (Caps. 1-3).`

## Aplicando o perfil (`/voz:aplicar`)

Ao escrever ou continuar narração para um POV/autor com perfil salvo:

1. Leia o perfil correspondente antes de começar.
2. Escreva normalmente, mas **verifique ao final** contra o perfil — não
   trate como um checklist a marcar frase por frase durante a escrita (isso
   tende a produzir prosa mecânica, o efeito contrário do desejado).
3. Calibre, não copie tiques de forma mecânica — um perfil aplicado de forma
   muito literal (repetir a mesma construção de frase favorita em toda
   página) vira caricatura do próprio autor. Ver
   `references/aplicando-o-perfil.md` para como evitar isso.
4. Se o pedido do usuário genuinamente pede algo fora do perfil (ex.: um
   capítulo deliberadamente em outro tom), não force o perfil — confirme com
   o usuário se é uma exceção intencional.

## Atualizando o perfil

Perfis de voz não são estáticos — o autor evolui, e narradores diferentes
podem precisar de ajustes conforme mais capítulos são escritos.

- Periodicamente (ou quando o usuário pedir), ofereça reanalisar com
  capítulos mais recentes e atualizar o perfil — de forma aditiva: mantenha o
  que ainda é válido, ajuste o que mudou, e registre a mudança em
  `_registro-de-alteracoes.md`.
- Se o perfil baseado numa amostra antiga não bate mais com capítulos
  recentes, isso não é necessariamente um problema (evolução natural) — mas
  vale mencionar ao usuário.

## Integração com outras skills

- **Humanizador**: perfis paralelos, domínios diferentes. Se o usuário
  pedir para "humanizar" um trecho de narração de ficção, prefira aplicar o
  perfil desta skill em vez do ruleset do humanizador (que sinalizaria
  termos de negócios irrelevantes para ficção).
- **Mestre do Diálogo**: o perfil de voz aqui é sobre **narração**; o perfil
  de fala em `tapestria/personagens/<nome>.md` é sobre **diálogo**. Um
  personagem pode ser POV (tem perfil de voz narrativa aqui) E ter falas
  (tem perfil de diálogo lá) — são complementares, não duplicados.
- **Métricas de Legibilidade**: fornece os números de baseline para a seção
  de estatísticas do perfil.
- **Editor de Ritmo**: a variação de frase do perfil é um baseline — uma
  queda brusca em relação ao perfil pode indicar uma mudança de ritmo não
  intencional (ou intencional, a confirmar).

## Comandos

| Comando | O que faz |
|---|---|
| `/voz` | Verifica se existe perfil aplicável; se não, oferece criar. |
| `/voz:perfil` | Cria/atualiza o perfil de voz a partir de uma amostra. |
| `/voz:aplicar` | Aplica o perfil existente ao escrever/continuar um trecho. |

## Regras de ouro

1. **Amostra real, não gerada por IA.** O perfil só é útil se vier de prosa
   que o autor realmente escreveu.
2. **Calibrar, não imitar mecanicamente.** Replicar tiques de forma rígida
   produz caricatura, não voz.
3. **Um perfil por voz narrativa, não por livro.** Livros com múltiplos POVs
   precisam de múltiplos perfis.
4. **Perfis evoluem.** Não trate como definitivo; ofereça reanalisar
   periodicamente.
5. **Tudo em português brasileiro.**

## Auto-Aperfeiçoamento da Skill

Execute esta passagem ao final de uma sessão de criação/aplicação de perfil.
Não pule.

Distinga dois tipos de aprendizado:

- **Específico deste autor/narrador** (o perfil em si) → vai para
  `tapestria/dna-da-voz.md` ou `tapestria/vozes-narrativas/<nome>.md` +
  `_registro-de-alteracoes.md`. Não duplique aqui.
- **Técnica generalizável** (novo eixo de análise útil para qualquer perfil,
  ou nova forma de aplicar um perfil sem caricatura) → é o foco desta seção.

### Passo 1 — Identifique padrões novos

| Situação encontrada | Arquivo de destino |
|---|---|
| Novo eixo de análise de voz não coberto pelos atuais, com exemplo genérico | `references/eixos-de-analise.md` |
| Novo risco de "caricatura" ao aplicar perfil, ou técnica para evitá-lo | `references/aplicando-o-perfil.md` |
| Campo novo útil no template do perfil | `assets/modelo-perfil-de-voz.md` |

### Passo 2 — Critérios para adicionar

- Exemplo concreto e genérico (generalizado, sem citar o perfil específico
  deste autor como regra universal).
- Não duplica algo já documentado.
- É uma técnica/eixo de análise, não o conteúdo de um perfil específico.

### Passo 3 — Como adicionar

Edite o arquivo de referência apropriado, na seção correta, com o novo
padrão e um exemplo genérico. Em seguida, adicione uma entrada em
`_evolucao-da-skill.md` (data, o que foi adicionado, em qual arquivo). Sem
acesso de escrita à pasta da skill, apresente a proposta em texto.

### Saída para o usuário

```
## Aprendizado da Skill (DNA da Voz)
- [X] novo(s) padrão(ões): [liste, com arquivo de destino]
  → registrado em _evolucao-da-skill.md
- [ ] nenhum novo padrão nesta sessão
```

## Arquivos de referência

- `references/eixos-de-analise.md` — o que observar numa amostra de prosa
  para construir o perfil.
- `references/aplicando-o-perfil.md` — como aplicar um perfil sem virar
  caricatura, e como lidar com exceções intencionais.
- `assets/modelo-perfil-de-voz.md` — modelo para
  `tapestria/dna-da-voz.md` / `tapestria/vozes-narrativas/<nome>.md`.
