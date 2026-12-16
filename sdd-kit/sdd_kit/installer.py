"""Planejamento e execução da instalação/atualização do kit SDD.

Regras:
- Arquivos ausentes no destino são criados.
- Arquivos existentes com conteúdo idêntico ao do kit são substituídos sem
  aviso (já instalados).
- Arquivos existentes com conteúdo diferente são preservados (edição local ou
  artefato do usuário) e reportados como "preservados".
- Um manifesto `.sdd/manifest.json` registra versão, seleção e hashes,
  permitindo ao `sdd update` discriminar o que é do kit do que é do usuário.
"""

from __future__ import annotations

import hashlib
import json
import re
import shutil
from datetime import datetime, timezone
from pathlib import Path

from . import manifest as m

MANIFEST_REL = ".sdd/manifest.json"

LINK_RE = re.compile(r"\]\(([^)\s]+)\)")
HEADING_RE = re.compile(r"^(#{1,6})\s")


def kit_version(kit_root: Path) -> str:
    return (kit_root / "sdd" / "VERSION").read_text(encoding="utf-8").strip()


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _link_targets(text: str, base: Path) -> list[Path]:
    targets: list[Path] = []
    for match in LINK_RE.finditer(text):
        target = match.group(1).split("#")[0]
        if not target or target.startswith(("http://", "https://", "mailto:", "/")):
            continue
        targets.append((base / target).resolve())
    return targets


def _prune_markdown(path: Path) -> None:
    """Remove linhas com links apenas para arquivos ausentes no destino e
    seções que ficam sem conteúdo, mantendo os READMEs de standards sem
    links quebrados após a filtragem por stack."""
    lines = path.read_text(encoding="utf-8").splitlines()
    pruned: list[str] = []
    for line in lines:
        stripped = line.strip()
        if stripped:
            targets = _link_targets(stripped, path.parent)
            if targets and all(not target.exists() for target in targets):
                continue
        pruned.append(line)
    # Remove headings cuja seção ficou vazia. Uma seção termina na próxima
    # heading de nível igual ou superior; subseções com conteúdo contam.
    result: list[str] = []
    i = 0
    while i < len(pruned):
        hm = HEADING_RE.match(pruned[i])
        if hm:
            level = len(hm.group(1))
            j = i + 1
            has_content = False
            while j < len(pruned):
                hm2 = HEADING_RE.match(pruned[j])
                if hm2 and len(hm2.group(1)) <= level:
                    break
                if pruned[j].strip():
                    has_content = True
                j += 1
            if not has_content:
                i = j
                continue
        result.append(pruned[i])
        i += 1
    new_content = "\n".join(result) + "\n"
    current = path.read_text(encoding="utf-8")
    if new_content != current:
        path.write_text(new_content, encoding="utf-8")


def _kit_files(base: Path) -> list[Path]:
    """Arquivos de uma pasta do kit, ignorando caches de execução
    (__pycache__, .pytest_cache etc.) que não fazem parte da entrega."""
    skipped = {"__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache"}
    return [
        path
        for path in sorted(base.rglob("*"))
        if path.is_file() and not skipped & set(path.parts)
    ]


def _plan_core(kit_root: Path) -> list[str]:
    """Arquivos do núcleo: pastas inteiras + docs do destino + AGENTS.md."""
    files: list[str] = []
    for rel_dir in m.CORE_DIRS:
        base = kit_root / rel_dir
        for path in _kit_files(base):
            files.append(path.relative_to(kit_root).as_posix())
    files.extend(m.DOCS_FILES)
    files.extend(m.CORE_FILES)
    return sorted(set(files))


def _plan_standards(kit_root: Path, stacks: list[str]) -> list[str]:
    files = list(m.STANDARDS_ALWAYS)
    for stack in stacks:
        # Stacks de componente não acrescentam standards: os artefatos já
        # fazem parte do núcleo instalado.
        files.extend(m.STACK_FILES.get(stack, []))
    # READMEs de categoria apenas se a categoria terá arquivos.
    installed_dirs = {Path(f).parent.as_posix() for f in files}
    for readme, category in m.CATEGORY_READMES.items():
        if category in installed_dirs:
            files.append(readme)
    missing = [f for f in files if not (kit_root / f).is_file()]
    if missing:
        raise SystemExit(
            "kit incompleto: arquivos ausentes no kit: "
            + ", ".join(missing)
        )
    return sorted(set(files))


def _plan_assistants(kit_root: Path, assistants: list[str]) -> list[str]:
    files: list[str] = []
    for name in assistants:
        spec = m.ASSISTANTS[name]
        excluded = {Path(e) for e in spec["exclude"]}
        for rel in spec["paths"]:
            src = kit_root / rel
            if src.is_file():
                files.append(rel)
            elif src.is_dir():
                for path in _kit_files(src):
                    rel_path = path.relative_to(kit_root)
                    if any(
                        rel_path == ex or ex in rel_path.parents
                        for ex in excluded
                    ):
                        continue
                    files.append(rel_path.as_posix())
    return sorted(set(files))


def _plan_components(
    kit_root: Path, components: list[str], assistants: list[str]
) -> list[str]:
    """Arquivos de uma instalação exclusiva: núcleo mínimo + artefatos do
    componente + forwarders (todos os assistentes, ou só os escolhidos)."""
    files: list[str] = []
    for rel_dir in m.COMPONENT_CORE_DIRS:
        base = kit_root / rel_dir
        for path in _kit_files(base):
            files.append(path.relative_to(kit_root).as_posix())
    for rel in m.COMPONENT_EXTRA_FILES:
        if not (kit_root / rel).is_file():
            raise SystemExit(f"kit incompleto: arquivo ausente '{rel}'")
        files.append(rel)
    for name in components:
        spec = m.COMPONENTS[name]
        for rel in spec["paths"]:
            src = kit_root / rel
            if src.is_file():
                files.append(rel)
            elif src.is_dir():
                for path in _kit_files(src):
                    files.append(path.relative_to(kit_root).as_posix())
            else:
                raise SystemExit(
                    f"kit incompleto: componente '{name}' sem '{rel}'"
                )
        allowed = set(assistants) if assistants else set(spec["forwarders"])
        for assistant in sorted(allowed & set(spec["forwarders"])):
            for fwd in spec["forwarders"][assistant]:
                if not (kit_root / fwd).is_file():
                    raise SystemExit(
                        f"kit incompleto: forwarder ausente '{fwd}' "
                        f"(componente '{name}')"
                    )
                files.append(fwd)
    return files


def plan(
    kit_root: Path,
    assistants: list[str],
    stacks: list[str],
    components: list[str] | None = None,
) -> list[str]:
    components = components or []
    m.validate_selection(assistants, stacks, components)
    if components:
        files = _plan_components(kit_root, components, assistants)
        files.extend(m.DOCS_FILES)
        files.extend(m.CORE_FILES)
        return sorted(set(files))
    files = _plan_core(kit_root)
    files.extend(_plan_standards(kit_root, stacks))
    files.extend(_plan_assistants(kit_root, assistants))
    return sorted(set(files))


def install(
    kit_root: Path,
    target: Path,
    assistants: list[str],
    stacks: list[str],
    dry_run: bool = False,
    update: bool = False,
    components: list[str] | None = None,
) -> dict:
    """Instala (ou atualiza) o kit no destino. Retorna um relatório."""
    files = plan(kit_root, assistants, stacks, components)
    report = {"created": [], "preserved": [], "updated": []}

    previous: dict = {}
    manifest_path = target / MANIFEST_REL
    if manifest_path.is_file():
        previous = json.loads(manifest_path.read_text(encoding="utf-8"))

    for rel in files:
        src = kit_root / rel
        dst = target / rel
        if dst.exists():
            dst_hash = _sha256(dst)
            src_hash = _sha256(src)
            if dst_hash == src_hash:
                # Já instalado com o conteúdo atual do kit.
                continue
            if dst_hash == previous.get("files", {}).get(rel):
                # O arquivo ainda é o que o kit instalou. Se a origem do kit
                # não mudou, nada a fazer; caso contrário, reaplica a versão
                # nova do kit.
                if update and previous.get("sources", {}).get(rel) != src_hash:
                    report["updated"].append(rel)
                continue
            # Diverge do kit e do manifesto: conteúdo local, preserva.
            report["preserved"].append(rel)
            continue
        report["created"].append(rel)

    if dry_run:
        return report

    for rel in report["created"] + report["updated"]:
        src = kit_root / rel
        dst = target / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)

    # Arquivos do kit podem referenciar artefatos não instalados (ex.:
    # CHANGELOG, stacks não escolhidas); poda links órfãos e seções vazias
    # para não deixar links quebrados no destino.
    for rel in report["created"] + report["updated"]:
        if rel.endswith(".md"):
            _prune_markdown(target / rel)

    # Pastas de docs garantidas mesmo sem arquivos (inbox precisa existir).
    for rel_dir in ["docs/domains", "docs/input/inbox", "docs/plan/sdd-runs"]:
        (target / rel_dir).mkdir(parents=True, exist_ok=True)

    installed: dict = {}
    sources: dict = {}
    for rel in files:
        src = kit_root / rel
        dst = target / rel
        if src.is_file():
            sources[rel] = _sha256(src)
        if dst.is_file():
            installed[rel] = _sha256(dst)
    manifest = {
        "kitVersion": kit_version(kit_root),
        "assistants": assistants,
        "stacks": stacks,
        "components": list(components or []),
        "updatedAt": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "files": installed,
        "sources": sources,
    }
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    manifest_path.write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    return report