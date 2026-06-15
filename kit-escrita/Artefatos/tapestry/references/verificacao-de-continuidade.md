# Verificação de Continuidade (Fase 4)

Procedimento para `/tapestry:verificar` ou para revisões completas de um
capítulo/trecho contra toda a base `tapestria/`. Diferente da Fase 3 (que roda
após cada trecho novo, comparando só o que mudou), esta fase é uma auditoria
mais ampla — útil antes de fechar um capítulo, antes de enviar para revisão
externa, ou periodicamente em projetos longos.

## Tipos de checagem

1. **Consistência física e de personalidade** — características de
   personagens (aparência, maneirismos, histórico) batem com as fichas?
2. **Status de personagens/facções** — alguém marcado como `morto` aparece
   ativo numa cena posterior sem explicação (fantasma, flashback,
   ressurreição)? Uma facção `extinta` ainda age coletivamente?
3. **Regras do mundo** — magia/tecnologia/leis sociais são aplicadas de forma
   consistente com `regras-do-mundo/*.md`? Exceções não documentadas?
4. **Geografia** — distâncias, tempos de viagem, climas e descrições de
   lugares coincidem com `lugares/*.md` e entre cenas diferentes?
5. **Linha do tempo** — a ordem dos eventos no texto é compatível com
   `linha-do-tempo/cronologia.md`? Idades de personagens evoluem de forma
   plausível com o tempo passado na história?
6. **Fios narrativos** —
   - Promessas em `promessas-e-pagamentos.md` com status `aberto` há muitos
     capítulos sem menção — sinalizar como possível fio esquecido.
   - Pagamentos que ocorrem antes do plantio correspondente na ordem do texto.
   - Perguntas em `perguntas-abertas.md` cuja resposta já apareceu no texto
     mas a entrada não foi marcada como respondida.
7. **Segredos / ironia dramática** — um personagem reage a uma informação que,
   pela ficha, ele não deveria conhecer ainda (ou vice-versa: esquece um
   segredo que já sabia).

## Procedimento

1. Determine o escopo: um capítulo específico, um intervalo, ou o manuscrito
   inteiro (para manuscritos muito longos, sugira ao usuário dividir em
   blocos).
2. Carregue `_indice-geral.md` para saber quais fichas existem.
3. Para o escopo definido, abra as fichas relevantes (personagens, lugares,
   facções, regras, cronologia, fios) — não precisa abrir tudo, só o que é
   mencionado/relevante ao escopo.
4. Releia o texto do escopo e aplique as 7 checagens acima.
5. Compile os achados numa tabela única, mesmo que venham de checagens
   diferentes:

```markdown
| Elemento | Valor na base | Encontrado no texto | Onde | Sugestão |
|---|---|---|---|---|
| Olhos de Ísis | castanhos (personagens/isis-carvalho.md) | "olhos verdes" | Cap. 14, cena 1 | Confirmar se é intencional; se não, ajustar para "castanhos" ou documentar a mudança na ficha. |
| Status de Davi Quental | morta (Cap. 20) | aparece dialogando | Cap. 22, cena 1 (sem indicação de flashback) | Verificar se a cena é flashback/memória; se não, revisar cronologia ou status. |
| Tempo de viagem Porto Velho → Capital | "3 dias a cavalo" (lugares/porto-velho-dos-ventos.md) | personagem chega "na manhã seguinte" partindo do porto | Cap. 9 | Ajustar tempo de viagem no texto ou revisar a distância na ficha. |
```

6. Se nenhuma inconsistência for encontrada num escopo, diga isso claramente
   (não force a tabela vazia a parecer um problema) — uma frase como "não
   encontrei inconsistências entre este capítulo e a base atual" é suficiente.
7. Itens confirmados como problemas reais pelo usuário entram em
   `_pendencias-de-revisao.md` (se ainda não estiverem) até serem corrigidos no
   texto ou na base.

## Observações

- Esta fase é de **leitura e diagnóstico** — não edite o texto do usuário nem
  as fichas automaticamente como resultado dela. As correções são feitas pelo
  usuário ou, se ele pedir explicitamente, pelo assistente num passo separado.
- Para integração com a skill `verificador-de-consistencia`: essa skill pode
  ser usada como uma checagem mais leve e rápida (sem necessariamente abrir
  toda a base), enquanto `/tapestry:verificar` é a auditoria completa
  referenciando `tapestria/` como fonte de verdade.

## Modo ad-hoc (sem pasta `tapestria/`)

Se o projeto ainda não tem uma base `tapestria/` criada, `/tapestry:verificar`
não fica indisponível — ele funciona em modo ad-hoc:

1. Peça ao usuário (se ainda não fornecido) o material de referência: capítulos
   anteriores, notas de worldbuilding, ou uma descrição rápida dos fatos que
   precisam ser respeitados.
2. Aplique as mesmas 7 checagens da seção "Tipos de checagem" comparando o
   texto novo contra esse material fornecido, em vez de contra arquivos da
   base.
3. Produza a mesma tabela de saída.
4. Ao final, sugira (sem insistir) criar a base `tapestria/` com
   `/tapestry:iniciar` para que essas checagens passem a ser automáticas e
   acumulativas nas próximas sessões.

Esse modo ad-hoc é o equivalente direto ao que a skill
`verificador-de-consistencia` fazia — então um projeto sem base `tapestria/`
não perde nenhuma funcionalidade.
