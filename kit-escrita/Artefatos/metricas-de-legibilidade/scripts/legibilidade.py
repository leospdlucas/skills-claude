#!/usr/bin/env python3
"""
legibilidade.py — Diagnóstico de prosa de ficção em português (PT-BR).

Calcula:
- Índice de Flesch adaptado para o português (Martins, Ghiraldelo, Nunes &
  Oliveira Jr., 1996 — ICMC-USP São Carlos).
- Variação no tamanho das frases (para detectar monotonia, não "dificuldade").
- Ecos de palavra (repetições próximas de palavras de conteúdo).
- Densidade de advérbios terminados em "-mente".
- Comparação por personagem, se o texto tiver linhas no formato
  "NOME: fala" (ver references/convencao-de-entrada.md).

Uso:
    python3 legibilidade.py <arquivo.txt> [arquivo-saida.md]

Sem bibliotecas externas além da biblioteca padrão.
"""

import re
import sys
import statistics
from pathlib import Path

VOGAIS_RE = r"[aeiouáéíóúâêîôûãõàèìòùäëïöüy]+"

STOPWORDS = set("""
a o as os de da do das dos em no na nos nas um uma uns umas e ou mas que
se com por para sem sob sobre entre até desde como quando onde porque pois
não sim já mais menos muito pouco também ainda só apenas então assim isso
isto aquilo ele ela eles elas eu tu você vocês nós seu sua seus suas meu
minha meus minhas teu tua teus tuas nosso nossa nossos nossas este esta
estes estas esse essa esses essas aquele aquela aqueles aquelas era foi
ser estar está estão estava estavam ter tem têm tinha haver há lhe lhes
ao aos à às pelo pela pelos pelas num numa nuns numas
""".split())


def contar_silabas(palavra: str) -> int:
    """Aproximação por contagem de grupos vocálicos. Hiatos (ex.: 'saída')
    podem ser subcontados — use o resultado como diagnóstico relativo, não
    como contagem linguística exata."""
    palavra = palavra.lower()
    grupos = re.findall(VOGAIS_RE, palavra)
    return max(1, len(grupos))


def dividir_palavras(texto: str) -> list[str]:
    return re.findall(r"[a-zA-ZÀ-ÿ]+", texto)


def dividir_frases(texto: str) -> list[str]:
    frases = re.split(r"[.!?…]+(?:\s|$)", texto)
    return [f.strip() for f in frases if f.strip()]


def classificar_ilf(ilf: float) -> str:
    if ilf >= 75:
        return "muito fácil"
    elif ilf >= 50:
        return "fácil/médio"
    elif ilf >= 25:
        return "difícil"
    else:
        return "muito difícil"


def indice_flesch_ptbr(texto: str) -> dict | None:
    palavras = dividir_palavras(texto)
    frases = dividir_frases(texto)
    if not palavras or not frases:
        return None
    total_silabas = sum(contar_silabas(p) for p in palavras)
    media_palavras_por_frase = len(palavras) / len(frases)
    media_silabas_por_palavra = total_silabas / len(palavras)
    ilf = (
        248.835
        - 1.015 * media_palavras_por_frase
        - 84.6 * media_silabas_por_palavra
    )
    return {
        "indice": round(ilf, 1),
        "palavras": len(palavras),
        "frases": len(frases),
        "media_palavras_por_frase": round(media_palavras_por_frase, 1),
        "media_silabas_por_palavra": round(media_silabas_por_palavra, 2),
        "nivel": classificar_ilf(ilf),
    }


def variacao_tamanho_de_frases(texto: str) -> dict | None:
    frases = dividir_frases(texto)
    tamanhos = [len(dividir_palavras(f)) for f in frases if dividir_palavras(f)]
    if len(tamanhos) < 2:
        return None
    media = statistics.mean(tamanhos)
    desvio = statistics.stdev(tamanhos)
    cv = desvio / media if media else 0
    return {
        "n_frases": len(tamanhos),
        "media": round(media, 1),
        "desvio_padrao": round(desvio, 1),
        "coef_variacao": round(cv, 2),
        "min": min(tamanhos),
        "max": max(tamanhos),
    }


def ecos_de_palavra(texto: str, janela: int = 30, min_tamanho: int = 4) -> list[dict]:
    palavras = [p.lower() for p in dividir_palavras(texto)]
    contagem: dict[str, int] = {}
    for i, p in enumerate(palavras):
        if len(p) < min_tamanho or p in STOPWORDS:
            continue
        for j in range(i + 1, min(i + 1 + janela, len(palavras))):
            if palavras[j] == p:
                contagem[p] = contagem.get(p, 0) + 1
                break
    resultado = [
        {"palavra": palavra, "repeticoes_proximas": n}
        for palavra, n in sorted(contagem.items(), key=lambda x: -x[1])
        if n > 0
    ]
    return resultado[:15]


def densidade_adverbios_mente(texto: str) -> dict | None:
    palavras = dividir_palavras(texto)
    if not palavras:
        return None
    mente = [p for p in palavras if p.lower().endswith("mente") and len(p) > 6]
    return {
        "total_palavras": len(palavras),
        "adverbios_em_mente": len(mente),
        "percentual": round(100 * len(mente) / len(palavras), 2) if palavras else 0,
        "exemplos": list(dict.fromkeys(w.lower() for w in mente))[:10],
    }


def extrair_falas_por_personagem(texto: str) -> dict[str, str]:
    """Reconhece linhas no formato 'NOME: fala'. Ver
    references/convencao-de-entrada.md."""
    falas: dict[str, list[str]] = {}
    padrao = re.compile(r"^([A-ZÀ-Ý][A-Za-zÀ-ÿ\s]{0,30}):\s*(.+)$")
    for linha in texto.splitlines():
        m = padrao.match(linha.strip())
        if m:
            nome, fala = m.group(1).strip(), m.group(2).strip()
            falas.setdefault(nome, []).append(fala)
    return {nome: " ".join(f) for nome, f in falas.items()}


def analisar_personagens(texto: str) -> dict | None:
    falas = extrair_falas_por_personagem(texto)
    if len(falas) < 2:
        return None
    resultado = {}
    for nome, fala_texto in falas.items():
        resultado[nome] = {
            "flesch": indice_flesch_ptbr(fala_texto),
            "variacao": variacao_tamanho_de_frases(fala_texto),
            "palavras_totais": len(dividir_palavras(fala_texto)),
        }
    return resultado


def gerar_relatorio(texto: str) -> str:
    linhas = ["# Relatório de Legibilidade"]

    flesch = indice_flesch_ptbr(texto)
    if flesch:
        linhas.append("\n## Índice de Flesch (adaptado PT-BR — Martins et al., 1996)")
        linhas.append(f"- Índice: {flesch['indice']} ({flesch['nivel']})")
        linhas.append(f"- Palavras: {flesch['palavras']} | Frases: {flesch['frases']}")
        linhas.append(f"- Média de palavras por frase: {flesch['media_palavras_por_frase']}")
        linhas.append(f"- Média de sílabas por palavra: {flesch['media_silabas_por_palavra']}")
    else:
        linhas.append("\n(Texto muito curto para calcular o índice de Flesch.)")

    var = variacao_tamanho_de_frases(texto)
    if var:
        linhas.append("\n## Variação no tamanho das frases")
        linhas.append(
            f"- Média: {var['media']} palavras | Desvio padrão: {var['desvio_padrao']} "
            f"| Min: {var['min']} | Max: {var['max']}"
        )
        linhas.append(f"- Coeficiente de variação: {var['coef_variacao']}")
        if var["coef_variacao"] < 0.3:
            linhas.append(
                "- Aviso: variação baixa — frases com tamanhos parecidos podem "
                "indicar monotonia (ver references/interpretacao-das-metricas.md)."
            )

    ecos = ecos_de_palavra(texto)
    if ecos:
        linhas.append("\n## Ecos de palavra (repetições próximas)")
        for e in ecos:
            linhas.append(f"- \"{e['palavra']}\": {e['repeticoes_proximas']} repetição(ões) próxima(s)")

    adv = densidade_adverbios_mente(texto)
    if adv and adv["adverbios_em_mente"] > 0:
        linhas.append("\n## Advérbios em \"-mente\"")
        linhas.append(
            f"- {adv['adverbios_em_mente']} de {adv['total_palavras']} palavras "
            f"({adv['percentual']}%)"
        )
        linhas.append(f"- Exemplos: {', '.join(adv['exemplos'])}")

    personagens = analisar_personagens(texto)
    if personagens:
        linhas.append("\n## Comparação por personagem (diálogo)")
        linhas.append("| Personagem | Palavras | Flesch | Média palavras/frase | Desvio frases |")
        linhas.append("|---|---|---|---|---|")
        for nome, dados in personagens.items():
            f = dados["flesch"]
            v = dados["variacao"]
            linhas.append(
                f"| {nome} | {dados['palavras_totais']} | "
                f"{f['indice'] if f else '-'} | "
                f"{f['media_palavras_por_frase'] if f else '-'} | "
                f"{v['desvio_padrao'] if v else '-'} |"
            )

    return "\n".join(linhas)


def main():
    if len(sys.argv) < 2:
        print("Uso: python3 legibilidade.py <arquivo.txt> [arquivo-saida.md]", file=sys.stderr)
        sys.exit(1)

    caminho = Path(sys.argv[1])
    if not caminho.is_file():
        print(f"Erro: '{caminho}' não é um arquivo válido.", file=sys.stderr)
        sys.exit(1)

    texto = caminho.read_text(encoding="utf-8")
    relatorio = gerar_relatorio(texto)

    if len(sys.argv) >= 3:
        destino = Path(sys.argv[2])
        destino.write_text(relatorio, encoding="utf-8")
        print(f"Relatório salvo em {destino}")
    else:
        print(relatorio)


if __name__ == "__main__":
    main()
