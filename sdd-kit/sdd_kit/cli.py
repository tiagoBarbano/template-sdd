"""Linha de comando do instalador do kit SDD."""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

from . import manifest as m
from .installer import install, kit_version, plan

KIT_ROOT_DEFAULT = Path(__file__).resolve().parents[2]


def _kit_root(args: argparse.Namespace) -> Path:
    root = Path(args.kit or os.environ.get("SDD_KIT") or KIT_ROOT_DEFAULT)
    if not (root / "sdd" / "VERSION").is_file():
        raise SystemExit(f"kit não encontrado em '{root}' (use --kit)")
    return root


def _split(value: str) -> list[str]:
    return [item.strip() for item in value.split(",") if item.strip()]


def _ask_multi(label: str, options: list[str]) -> list[str]:
    print(f"{label}:")
    for i, name in enumerate(options, 1):
        label_text = m.ASSISTANTS.get(name, {}).get("label", name)
        print(f"  {i}. {name} ({label_text})")
    raw = input("Escolha (números separados por vírgula, vazio = nenhum): ").strip()
    if not raw:
        return []
    selected: list[str] = []
    for part in raw.split(","):
        part = part.strip()
        if part.isdigit() and 1 <= int(part) <= len(options):
            selected.append(options[int(part) - 1])
        elif part in options:
            selected.append(part)
        else:
            raise SystemExit(f"opção inválida: '{part}'")
    return selected


def _resolve_selection(args: argparse.Namespace) -> tuple[list[str], list[str]]:
    assistants = _split(args.assistant) if args.assistant else []
    stacks = _split(args.stack) if args.stack else []
    if getattr(args, "component", None):
        return assistants, stacks
    if not assistants and not args.yes and sys.stdin.isatty():
        assistants = _ask_multi("Assistentes", m.assistant_names())
    if not stacks and not args.yes and sys.stdin.isatty():
        stacks = _ask_multi("Stacks", m.stack_names())
    return assistants, stacks


def _target(args: argparse.Namespace) -> Path:
    return Path(args.target or Path.cwd()).resolve()


def _ask_wizard_multi(label: str, options: list[str], descriptions: dict) -> list[str]:
    """Pergunta multipla com descrições e repergunta em caso de erro."""
    print(f"\n{label}")
    for i, name in enumerate(options, 1):
        print(f"  {i}. {name} — {descriptions.get(name, '')}")
    print("  (números separados por vírgula; 'todos' para tudo; vazio para nenhum)")
    while True:
        raw = input("Sua escolha: ").strip().lower()
        if raw in ("", "nenhum"):
            return []
        if raw in ("todos", "all", "todas"):
            return list(options)
        selected: list[str] = []
        ok = True
        for part in raw.split(","):
            part = part.strip()
            if part.isdigit() and 1 <= int(part) <= len(options):
                selected.append(options[int(part) - 1])
            elif part in options:
                selected.append(part)
            else:
                print(f"  opção inválida: '{part}'")
                ok = False
                break
        if ok and selected:
            return selected
        print("  escolha ao menos uma opção válida.")


def cmd_wizard(args: argparse.Namespace) -> int:
    """Fluxo guiado para quem não quer decorar flags."""
    kit_root = _kit_root(args)
    print("=" * 60)
    print("  SDD — Assistente de instalação do kit")
    print("=" * 60)

    default_target = Path.cwd()
    raw_target = input(f"\nPasta de destino [{default_target}]: ").strip()
    target = Path(raw_target).resolve() if raw_target else default_target
    if target.exists() and not target.is_dir():
        raise SystemExit(f"'{target}' existe e não é uma pasta.")

    components: list[str] = []
    comp_raw = input(
        "\nInstalação exclusiva por componente? "
        f"({', '.join(m.component_names())}; vazio = kit completo): "
    ).strip().lower()
    if comp_raw and comp_raw != "kit":
        for part in comp_raw.split(","):
            part = part.strip()
            if part not in m.COMPONENTS:
                raise SystemExit(
                    f"componente inválido: '{part}' "
                    f"(opções: {', '.join(m.component_names())})"
                )
            components.append(part)

    assistants: list[str] = []
    stacks: list[str] = []
    if not components:
        assistants = _ask_wizard_multi(
            "Quais assistentes de IA você usa?",
            m.assistant_names(),
            {k: v["label"] for k, v in m.ASSISTANTS.items()},
        )
        stacks = _ask_wizard_multi(
            "Quais stacks do projeto?",
            m.stack_names(),
            m.STACK_LABELS,
        )

    files = plan(kit_root, assistants, stacks, components)
    print("\n" + "-" * 60)
    print("Resumo da instalação")
    print("-" * 60)
    print(f"  Kit:        SDD v{kit_version(kit_root)}")
    print(f"  Destino:    {target}")
    if components:
        print(f"  Componentes: {', '.join(components)}")
    else:
        print(f"  Assistentes: {', '.join(assistants) or '(nenhum)'}")
        print(f"  Stacks:     {', '.join(stacks) or '(nenhum)'}")
    print(f"  Arquivos:   {len(files)}")
    if not components and not assistants:
        print("  Atenção: sem assistente, só o núcleo compartilhado será instalado.")
    answer = input("\nConfirmar instalação? [s/N]: ").strip().lower()
    if answer not in ("s", "sim", "y", "yes"):
        print("Instalação cancelada.")
        return 1

    report = install(kit_root, target, assistants, stacks, components=components)
    print(f"\nInstalado o kit SDD v{kit_version(kit_root)} em '{target}'")
    print(f"  criados:    {len(report['created'])}")
    if report["updated"]:
        print(f"  atualizados: {len(report['updated'])}")
    if report["preserved"]:
        print(f"  preservados (conteúdo local existente): {len(report['preserved'])}")
        for rel in report["preserved"]:
            print(f"    - {rel}")
    print("\nPróximos passos: leia AGENTS.md e preencha docs/workspace/workspace-context.md.")
    return 0


def cmd_init(args: argparse.Namespace) -> int:
    kit_root = _kit_root(args)
    target = _target(args)
    components = _split(args.component) if args.component else []
    assistants, stacks = _resolve_selection(args)
    if not components and not assistants and not args.yes:
        print(
            "Nenhum assistente selecionado; apenas o núcleo compartilhado "
            "será instalado. (Use Ctrl-C para cancelar.)",
            file=sys.stderr,
        )
        if not sys.stdin.isatty():
            raise SystemExit(
                "nenhum assistente selecionado e stdin não interativo; "
                "nada instalado (use --yes para instalar só o núcleo)"
            )
        answer = input("Continuar com a instalação só do núcleo? [s/N]: ").strip().lower()
        if answer not in ("s", "sim", "y", "yes"):
            print("Instalação cancelada.")
            return 1
    report = install(
        kit_root, target, assistants, stacks,
        dry_run=args.dry_run, components=components,
    )
    verb = "Instalaria" if args.dry_run else "Instalado"
    print(f"{verb} o kit SDD v{kit_version(kit_root)} em '{target}'")
    if components:
        print(f"  componentes: {', '.join(components)}")
    print(f"  criados:    {len(report['created'])}")
    if report["updated"]:
        print(f"  atualizados: {len(report['updated'])}")
    if report["preserved"]:
        print(f"  preservados (conteúdo local existente): {len(report['preserved'])}")
        for rel in report["preserved"]:
            print(f"    - {rel}")
    return 0


def cmd_update(args: argparse.Namespace) -> int:
    kit_root = _kit_root(args)
    target = _target(args)
    components = _split(args.component) if args.component else []
    assistants, stacks = _resolve_selection(args)
    if not assistants and not stacks and not components:
        manifest = target / ".sdd" / "manifest.json"
        if manifest.is_file():
            import json

            data = json.loads(manifest.read_text(encoding="utf-8"))
            assistants = assistants or data.get("assistants", [])
            stacks = stacks or data.get("stacks", [])
            components = components or data.get("components", [])
        else:
            raise SystemExit(
                f"sem manifesto em '{target}/.sdd/manifest.json'; rode 'sdd init' primeiro"
            )
    report = install(
        kit_root, target, assistants, stacks,
        dry_run=args.dry_run, update=True, components=components,
    )
    verb = "Atualizaria" if args.dry_run else "Atualizado"
    print(f"{verb} o kit SDD v{kit_version(kit_root)} em '{target}'")
    print(f"  atualizados: {len(report['updated'])}")
    print(f"  criados:     {len(report['created'])}")
    if report["preserved"]:
        print(f"  preservados (edições locais): {len(report['preserved'])}")
        for rel in report["preserved"]:
            print(f"    - {rel}")
    return 0


def cmd_list(args: argparse.Namespace) -> int:
    print("Assistentes:")
    for name in m.assistant_names():
        print(f"  {name:<10} {m.ASSISTANTS[name]['label']}")
    print("\nStacks:")
    for name in m.stack_names():
        if name in m.STACK_FILES:
            print(f"  {name:<20} {len(m.STACK_FILES[name])} standards")
        else:
            print(f"  {name:<20} {m.STACK_COMPONENTS[name]}")
    print("\nComponentes (instalação exclusiva via --component):")
    for name in m.component_names():
        print(f"  {name:<20} {m.COMPONENTS[name]['label']}")
    return 0


def cmd_validate(args: argparse.Namespace) -> int:
    kit_root = _kit_root(args)
    target = _target(args)
    checker = kit_root / "sdd" / "scripts" / "check_consistency.py"
    result = subprocess.run(
        [
            sys.executable,
            str(checker),
            "--root",
            str(target),
            "--skip-release-checks",
        ],
        cwd=target,
    )
    if result.returncode == 0:
        print("Validação concluída sem violações.")
    return result.returncode


def cmd_run(args: argparse.Namespace) -> int:
    """Delega para sdd/scripts/control.py (logica unica do kit)."""
    kit_root = _kit_root(args)
    control = kit_root / "sdd" / "scripts" / "control.py"
    if not control.is_file():
        raise SystemExit(f"'{control}' não encontrado no kit")
    result = subprocess.run([sys.executable, str(control), *args.run_args])
    return result.returncode


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="sdd",
        description="Instala e mantém o kit SDD (Specification-Driven Development).",
    )
    parser.add_argument("--kit", help="caminho do repo do kit SDD (padrão: instalação atual)")
    sub = parser.add_subparsers(dest="command", required=True)

    p_wizard = sub.add_parser(
        "wizard", help="assistente guiado de instalação (sem decorar flags)"
    )
    p_wizard.set_defaults(func=cmd_wizard)

    p_init = sub.add_parser("init", help="instala o kit em uma pasta")
    p_init.add_argument("target", nargs="?", default=None, help="pasta destino (padrão: cwd)")
    p_init.add_argument("--assistant", "-a", help="assistentes separados por vírgula")
    p_init.add_argument("--stack", "-s", help="stacks separadas por vírgula")
    p_init.add_argument(
        "--component", "-c",
        help=(
            "instalação exclusiva: " + ", ".join(m.component_names()) +
            " (núcleo mínimo + componente + forwarders; ignora --stack)"
        ),
    )
    p_init.add_argument("--dry-run", action="store_true", help="mostra o plano sem gravar")
    p_init.add_argument("--yes", "-y", action="store_true", help="sem perguntas interativas")
    p_init.set_defaults(func=cmd_init)

    p_update = sub.add_parser("update", help="reaplica a versão do kit no destino")
    p_update.add_argument("target", nargs="?", default=None)
    p_update.add_argument("--assistant", "-a")
    p_update.add_argument("--stack", "-s")
    p_update.add_argument("--component", "-c")
    p_update.add_argument("--dry-run", action="store_true")
    p_update.add_argument("--yes", "-y", action="store_true")
    p_update.set_defaults(func=cmd_update)

    p_list = sub.add_parser("list", help="lista assistentes e stacks disponíveis")
    p_list.set_defaults(func=cmd_list)

    p_validate = sub.add_parser("validate", help="roda o verificador de consistência no destino")
    p_validate.add_argument("target", nargs="?", default=None)
    p_validate.set_defaults(func=cmd_validate)

    p_run = sub.add_parser(
        "run",
        help="controla registros de execução (new, start, set, request, gate, artifact, status)",
        description=(
            "Delega para sdd/scripts/control.py do kit. Em projetos instalados, "
            "o mesmo controle está disponível em sdd/scripts/control.py sem precisar do CLI."
        ),
    )
    p_run.add_argument("run_args", nargs=argparse.REMAINDER, help=argparse.SUPPRESS)
    p_run.set_defaults(func=cmd_run)

    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())