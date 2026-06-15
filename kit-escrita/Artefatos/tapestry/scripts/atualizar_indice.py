#!/usr/bin/env python3
"""
atualizar_indice.py — Regenera tapestria/_indice-geral.md a partir do
frontmatter YAML dos arquivos da base de conhecimento Tapestry.

Uso:
    python3 atualizar_indice.py <caminho-da-pasta-tapestria>

Não depende de bibliotecas externas (não usa PyYAML) — faz um parsing simples
de "chave: valor" no bloco de frontmatter, suficiente para os campos definidos
em references/estrutura-da-base.md.
"""

import sys
import re
from pathlib import Path
from datetime import date


def parse_frontmatter(text: str) -> dict:
    """Extrai um dicionário simples 'chave: valor' do bloco YAML entre ---."""
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.DOTALL)
    if not m:
        return {}
    fm = {}
    for line in m.group(1).splitlines():
        line = line.strip()
        if not line or line.startswith("#") or ":" not in line:
            continue
        key, _, value = line.partition(":")
        key = key.strip()
        value = value.strip()
        # remove aspas e listas simples (não precisamos de listas no índice)
        value = value.strip('"').strip("'")
        if value.startswith("[") and value.endswith("]"):
            value = value[1:-1].strip()
        fm[key] = value
    return fm


def collect(base: Path, subfolder: str, expected_type: str) -> list[dict]:
    folder = base / subfolder
    rows = []
    if not folder.exists():
        return rows
    for f in sorted(folder.glob("*.md")):
        try:
            text = f.read_text(encoding="utf-8")
        except Exception:
            continue
        fm = parse_frontmatter(text)
        if fm.get("tipo") != expected_type and expected_type:
            # ainda inclui, mas avisa via stderr — pode ser um arquivo fora do padrão
            print(f"[aviso] {f}: tipo='{fm.get('tipo')}' (esperado '{expected_type}')",
                  file=sys.stderr)
        fm["_arquivo"] = str(f.relative_to(base))
        rows.append(fm)
    return rows


def parse_table_rows(text: str) -> list[list[str]]:
    """Extrai linhas de tabelas Markdown (ignora separadores ---)."""
    rows = []
    for line in text.splitlines():
        line = line.strip()
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if all(re.fullmatch(r"-+", c) for c in cells):
            continue
        if cells and cells[0].lower() in ("fio", "pergunta levantada"):
            continue  # cabeçalho
        if all(c == "" for c in cells):
            continue
        rows.append(cells)
    return rows


def collect_fios(base: Path) -> list[tuple[str, str, str, str]]:
    """Retorna fios narrativos com status 'aberto'/'aberta': (texto, tipo, plantado_em, arquivo)."""
    result = []
    promessas = base / "fios-narrativos" / "promessas-e-pagamentos.md"
    if promessas.exists():
        text = promessas.read_text(encoding="utf-8")
        for cells in parse_table_rows(text):
            if len(cells) >= 3 and cells[2].lower() == "aberto":
                result.append((cells[0], "promessa", cells[1], str(promessas.relative_to(base))))

    perguntas = base / "fios-narrativos" / "perguntas-abertas.md"
    if perguntas.exists():
        text = perguntas.read_text(encoding="utf-8")
        for cells in parse_table_rows(text):
            if len(cells) >= 4 and cells[3].lower() == "aberta":
                result.append((cells[0], "pergunta", cells[1], str(perguntas.relative_to(base))))

    return result


def build_index(base: Path) -> str:
    personagens = collect(base, "personagens", "personagem")
    lugares = collect(base, "lugares", "lugar")
    faccoes = collect(base, "faccoes", "faccao")
    regras = collect(base, "regras-do-mundo", "regra-do-mundo")
    fios = collect_fios(base)

    out = []
    out.append("# Índice Geral")
    out.append("")
    out.append(f"_Atualizado em: {date.today().isoformat()} (gerado automaticamente "
                f"por atualizar_indice.py)_")
    out.append("")

    out.append("## Personagens")
    out.append("| Nome | Status | Primeira aparição | Última atualização | Arquivo |")
    out.append("|---|---|---|---|---|")
    for p in personagens:
        out.append(f"| {p.get('nome','')} | {p.get('status','')} | "
                    f"{p.get('primeira_aparicao','')} | {p.get('ultima_atualizacao','')} | "
                    f"{p.get('_arquivo','')} |")
    out.append("")

    out.append("## Lugares")
    out.append("| Nome | Categoria | Primeira aparição | Última atualização | Arquivo |")
    out.append("|---|---|---|---|---|")
    for l in lugares:
        out.append(f"| {l.get('nome','')} | {l.get('categoria','')} | "
                    f"{l.get('primeira_aparicao','')} | {l.get('ultima_atualizacao','')} | "
                    f"{l.get('_arquivo','')} |")
    out.append("")

    out.append("## Facções")
    out.append("| Nome | Status | Primeira aparição | Última atualização | Arquivo |")
    out.append("|---|---|---|---|---|")
    for f in faccoes:
        out.append(f"| {f.get('nome','')} | {f.get('status','')} | "
                    f"{f.get('primeira_aparicao','')} | {f.get('ultima_atualizacao','')} | "
                    f"{f.get('_arquivo','')} |")
    out.append("")

    out.append("## Regras do mundo")
    out.append("| Categoria | Última atualização | Arquivo |")
    out.append("|---|---|---|")
    for r in regras:
        out.append(f"| {r.get('categoria','')} | {r.get('ultima_atualizacao','')} | "
                    f"{r.get('_arquivo','')} |")
    out.append("")

    out.append("## Fios narrativos abertos")
    out.append("| Fio/Pergunta | Tipo | Plantado/Levantado em | Arquivo |")
    out.append("|---|---|---|---|")
    for texto, tipo, onde, arquivo in fios:
        out.append(f"| {texto} | {tipo} | {onde} | {arquivo} |")
    out.append("")

    return "\n".join(out)


def main():
    if len(sys.argv) != 2:
        print("Uso: python3 atualizar_indice.py <caminho-da-pasta-tapestria>", file=sys.stderr)
        sys.exit(1)

    base = Path(sys.argv[1]).resolve()
    if not base.is_dir():
        print(f"Erro: '{base}' não é uma pasta válida.", file=sys.stderr)
        sys.exit(1)

    conteudo = build_index(base)
    destino = base / "_indice-geral.md"
    destino.write_text(conteudo, encoding="utf-8")
    print(f"Índice atualizado: {destino}")


if __name__ == "__main__":
    main()
