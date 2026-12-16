"""Testes do instalador do kit SDD.

Rode a partir da raiz do repo:
    python3 -m unittest discover -s sdd-kit/tests -v
"""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

KIT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(KIT_ROOT / "sdd-kit"))

from sdd_kit import installer  # noqa: E402
from sdd_kit import cli  # noqa: E402


class PlanTest(unittest.TestCase):
    def test_core_always_present(self):
        files = installer.plan(KIT_ROOT, ["copilot"], [])
        for rel in [
            "AGENTS.md",
            "sdd/core/governance.md",
            "sdd/schemas/validate_run.py",
            "docs/README.md",
            "docs/workspace/workspace-context.md",
            "sdd/discovery-manager/README.md",
        ]:
            self.assertIn(rel, files)

    def test_discovery_manager_pacote_completo_no_nucleo(self):
        files = installer.plan(KIT_ROOT, [], [])
        pacote = [f for f in files if f.startswith("sdd/discovery-manager/")]
        self.assertIn("sdd/discovery-manager/README.md", pacote)
        self.assertIn(
            "sdd/discovery-manager/agents/product-discovery-manager.md", pacote
        )
        agentes = [f for f in pacote if f.startswith("sdd/discovery-manager/agents/")]
        self.assertEqual(len(agentes), 11)

    def test_copilot_excludes_ci(self):
        files = installer.plan(KIT_ROOT, ["copilot"], [])
        self.assertIn(".github/copilot-instructions.md", files)
        self.assertNotIn(".github/workflows/ci.yml", files)

    def test_codex_installs_agents_skills(self):
        files = installer.plan(KIT_ROOT, ["codex"], [])
        self.assertIn(".agents/skills/sdd-start/SKILL.md", files)
        self.assertEqual(sum(1 for f in files if f.startswith(".agents/")), 9)

    def test_stack_filters_standards(self):
        files = installer.plan(KIT_ROOT, [], ["java"])
        self.assertIn("sdd/standards/backend/java-coding-standards.md", files)
        self.assertIn("sdd/standards/backend/README.md", files)  # categoria usada
        self.assertNotIn("sdd/standards/backend/python-coding-standards.md", files)
        self.assertNotIn("sdd/standards/frontend/README.md", files)
        self.assertNotIn("sdd/standards/frontend/nextjs-typescript.md", files)

    def test_no_stack_installs_only_generic(self):
        files = installer.plan(KIT_ROOT, [], [])
        self.assertIn("sdd/standards/quality/definition-of-done.md", files)
        self.assertNotIn("sdd/standards/cache/hardness-rules.md", files)
        self.assertNotIn("sdd/standards/testing/README.md", files)

    def test_unknown_selection_rejected(self):
        with self.assertRaises(SystemExit):
            installer.plan(KIT_ROOT, ["vim"], [])
        with self.assertRaises(SystemExit):
            installer.plan(KIT_ROOT, [], ["cobol"])
        with self.assertRaises(SystemExit):
            installer.plan(KIT_ROOT, [], [], ["vim"])

    def test_component_stacks_are_accepted_in_full_kit(self):
        # Stacks de componente no kit completo: os artefatos já vêm do
        # núcleo; a seleção não acrescenta nem remove arquivos.
        files = installer.plan(KIT_ROOT, [], ["discovery-manager", "spec-reverse"])
        base = set(installer.plan(KIT_ROOT, [], []))
        self.assertEqual(set(files), base)
        self.assertIn("sdd/discovery-manager/README.md", files)
        self.assertIn("sdd/agents/sdd-spec-reverse.agent.md", files)

    def test_component_stack_combines_with_real_stack(self):
        files = installer.plan(KIT_ROOT, [], ["java", "discovery-manager"])
        self.assertIn("sdd/standards/backend/java-coding-standards.md", files)
        self.assertIn("sdd/discovery-manager/README.md", files)


class ComponentTest(unittest.TestCase):
    def test_discovery_component_installs_minimal_core_plus_component(self):
        files = installer.plan(KIT_ROOT, [], [], ["discovery-manager"])
        # Núcleo mínimo + estrutura de docs.
        for rel in [
            "AGENTS.md",
            "sdd/core/governance.md",
            "sdd/schemas/validate_run.py",
            "sdd/scripts/control.py",
            "sdd/docs/ai/instructions.md",
            "docs/workspace/workspace-context.md",
        ]:
            self.assertIn(rel, files)
        # Artefatos do componente.
        self.assertIn("sdd/discovery-manager/README.md", files)
        self.assertIn(
            "sdd/discovery-manager/agents/product-discovery-manager.md", files
        )
        self.assertIn("sdd/agents/sdd-discovery-manager.agent.md", files)
        # Forwarders de todos os assistentes quando --assistant não é dado.
        self.assertIn(".github/agents/sdd-discovery-manager.agent.md", files)
        self.assertIn(".opencode/agents/sdd-discovery-manager.md", files)
        # Nada além disso (exceto os standards de qualidade obrigatórios).
        standards = [f for f in files if f.startswith("sdd/standards/")]
        self.assertEqual(
            sorted(standards),
            [
                "sdd/standards/quality/code-review.md",
                "sdd/standards/quality/definition-of-done.md",
            ],
        )
        self.assertNotIn("sdd/agents/sdd-spec-reverse.agent.md", files)
        self.assertNotIn("CLAUDE.md", files)
        self.assertNotIn(".github/copilot-instructions.md", files)

    def test_plan_skips_pycache(self):
        for plan_args in (
            ([], [], []),
            ([], [], ["discovery-manager"]),
        ):
            files = installer.plan(KIT_ROOT, *plan_args)
            self.assertFalse(
                [f for f in files if "__pycache__" in f],
                f"__pycache__ vazando no plano: {plan_args}",
            )

    def test_spec_reverse_component_installs_agent_workflow_and_forwarders(self):
        files = installer.plan(KIT_ROOT, [], [], ["spec-reverse"])
        self.assertIn("sdd/agents/sdd-spec-reverse.agent.md", files)
        self.assertIn("sdd/workflows/sdd-spec-reverse.prompt.md", files)
        self.assertIn(".github/agents/sdd-spec-reverse.agent.md", files)
        self.assertIn(".github/prompts/sdd-spec-reverse.prompt.md", files)
        self.assertIn(".opencode/agents/sdd-spec-reverse.md", files)
        self.assertIn(".opencode/skills/sdd-spec-reverse/SKILL.md", files)
        self.assertIn(".agents/skills/sdd-spec-reverse/SKILL.md", files)
        self.assertNotIn("sdd/discovery-manager/README.md", files)

    def test_component_forwarders_filtered_by_assistant(self):
        files = installer.plan(KIT_ROOT, ["claude"], [], ["discovery-manager"])
        # claude não tem forwarder para o componente: nenhum adaptador entra.
        self.assertNotIn(".github/agents/sdd-discovery-manager.agent.md", files)
        self.assertNotIn(".opencode/agents/sdd-discovery-manager.md", files)
        self.assertIn("sdd/discovery-manager/README.md", files)

    def test_multiple_components_combine(self):
        files = installer.plan(KIT_ROOT, [], [], ["discovery-manager", "spec-reverse"])
        self.assertIn("sdd/discovery-manager/README.md", files)
        self.assertIn("sdd/agents/sdd-spec-reverse.agent.md", files)
        # Núcleo mínimo contado uma única vez.
        self.assertEqual(files.count("sdd/core/governance.md"), 1)


class InstallTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.target = Path(self.tmp.name)
        self.addCleanup(self.tmp.cleanup)

    def test_install_creates_files_and_manifest(self):
        report = installer.install(
            KIT_ROOT, self.target, ["copilot", "claude"], ["java"]
        )
        self.assertTrue(report["created"])
        self.assertFalse(report["preserved"])
        for rel in [
            "AGENTS.md",
            ".github/copilot-instructions.md",
            "CLAUDE.md",
            "sdd/core/governance.md",
            "sdd/standards/backend/java-coding-standards.md",
            "docs/plan/README.md",
            "sdd/discovery-manager/README.md",
            "sdd/discovery-manager/agents/story-refinement-agent.md",
        ]:
            self.assertTrue((self.target / rel).is_file(), rel)
        manifest = json.loads(
            (self.target / ".sdd" / "manifest.json").read_text(encoding="utf-8")
        )
        self.assertEqual(manifest["assistants"], ["copilot", "claude"])
        self.assertEqual(manifest["stacks"], ["java"])
        self.assertIn("sdd/core/governance.md", manifest["files"])

    def test_install_is_idempotent(self):
        installer.install(KIT_ROOT, self.target, [], [])
        report = installer.install(KIT_ROOT, self.target, [], [])
        self.assertEqual(report["created"], [])
        self.assertEqual(report["preserved"], [])

    def test_existing_local_content_is_preserved(self):
        (self.target / "AGENTS.md").parent.mkdir(parents=True, exist_ok=True)
        (self.target / "AGENTS.md").write_text("conteúdo do usuário", encoding="utf-8")
        report = installer.install(KIT_ROOT, self.target, [], [])
        self.assertIn("AGENTS.md", report["preserved"])
        self.assertEqual(
            (self.target / "AGENTS.md").read_text(encoding="utf-8"),
            "conteúdo do usuário",
        )

    def test_update_without_changes_is_noop(self):
        installer.install(KIT_ROOT, self.target, [], ["java"])
        report = installer.install(KIT_ROOT, self.target, [], ["java"], update=True)
        self.assertEqual(report["updated"], [])
        self.assertEqual(report["preserved"], [])
        self.assertEqual(report["created"], [])

    def test_update_refreshes_kit_files_and_preserves_edits(self):
        installer.install(KIT_ROOT, self.target, [], [])
        manifest_path = self.target / ".sdd" / "manifest.json"
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        # Simula versão antiga do kit: conteúdo modificado E manifesto
        # registrando esse conteúdo (como ficaria após um update anterior).
        gov = self.target / "sdd" / "core" / "governance.md"
        gov.write_text("versão antiga", encoding="utf-8")
        import hashlib

        gov_hash = hashlib.sha256(gov.read_bytes()).hexdigest()
        manifest["files"]["sdd/core/governance.md"] = gov_hash
        # Origem do kit também diverge: simula que o kit mudou de versão.
        manifest["sources"]["sdd/core/governance.md"] = "hash-do-kit-anterior"
        # E uma edição local do usuário em outro arquivo.
        agents = self.target / "AGENTS.md"
        agents.write_text("edição local", encoding="utf-8")
        manifest_path.write_text(
            json.dumps(manifest, ensure_ascii=False), encoding="utf-8"
        )

        report = installer.install(
            KIT_ROOT, self.target, [], [], update=True
        )
        self.assertIn("sdd/core/governance.md", report["updated"])
        self.assertIn("AGENTS.md", report["preserved"])
        self.assertNotIn("versão antiga", gov.read_text(encoding="utf-8"))
        self.assertEqual(agents.read_text(encoding="utf-8"), "edição local")

    def test_dry_run_writes_nothing(self):
        report = installer.install(
            KIT_ROOT, self.target, ["copilot"], [], dry_run=True
        )
        self.assertTrue(report["created"])
        self.assertEqual(list(self.target.iterdir()), [])

    def test_install_component_records_manifest(self):
        report = installer.install(
            KIT_ROOT, self.target, [], [], components=["discovery-manager"]
        )
        self.assertTrue(report["created"])
        self.assertTrue(
            (self.target / "sdd/discovery-manager/README.md").is_file()
        )
        standards = list((self.target / "sdd" / "standards").rglob("*.md"))
        self.assertEqual(
            sorted(p.name for p in standards),
            ["code-review.md", "definition-of-done.md"],
        )
        self.assertFalse((self.target / "CLAUDE.md").exists())
        manifest = json.loads(
            (self.target / ".sdd" / "manifest.json").read_text(encoding="utf-8")
        )
        self.assertEqual(manifest["components"], ["discovery-manager"])
        # Update sem flags reaproveita os componentes do manifesto.
        report = installer.install(
            KIT_ROOT, self.target, [], [], update=True,
            components=manifest["components"],
        )
        self.assertEqual(report["created"], [])
        self.assertEqual(report["updated"], [])

    def test_standards_readmes_have_no_orphan_links(self):
        installer.install(KIT_ROOT, self.target, [], ["java"])
        backend = (self.target / "sdd" / "standards" / "backend" / "README.md").read_text(
            encoding="utf-8"
        )
        self.assertIn("java-coding-standards.md", backend)
        self.assertNotIn("python-coding-standards.md", backend)
        self.assertNotIn("python-aiohttp-client.md", backend)  # messaging não instalado
        testing = (self.target / "sdd" / "standards" / "testing" / "README.md").read_text(
            encoding="utf-8"
        )
        self.assertIn("java-test-strategy.md", testing)
        self.assertNotIn("python-pytest.md", testing)
        top = (self.target / "sdd" / "standards" / "README.md").read_text(encoding="utf-8")
        self.assertIn("[ai/](./ai/)", top)
        self.assertNotIn("[frontend/](./frontend/)", top)
        self.assertNotIn("[cache/](./cache/)", top)


class WizardTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.target = Path(self.tmp.name)
        self.addCleanup(self.tmp.cleanup)

    def _run_wizard(self, answers: list[str]) -> int:
        with mock.patch("builtins.input", side_effect=answers):
            return cli.main(["--kit", str(KIT_ROOT), "wizard"])

    def test_wizard_installs_selected(self):
        code = self._run_wizard(
            [
                str(self.target),
                "",     # sem componente exclusivo -> kit completo
                "1",      # copilot
                "1,3",    # java + frontend
                "s",
            ]
        )
        self.assertEqual(code, 0)
        self.assertTrue((self.target / "AGENTS.md").is_file())
        self.assertTrue(
            (self.target / "sdd/standards/testing/playwright-e2e.md").is_file()
        )
        self.assertNotIn("python-pytest.md", [p.name for p in (self.target / "sdd/standards/testing").iterdir()])

    def test_wizard_component_installs_only_component(self):
        code = self._run_wizard(
            [
                str(self.target),
                "spec-reverse",  # componente exclusivo
                "s",
            ]
        )
        self.assertEqual(code, 0)
        self.assertTrue((self.target / "sdd/agents/sdd-spec-reverse.agent.md").is_file())
        self.assertTrue((self.target / "sdd/workflows/sdd-spec-reverse.prompt.md").is_file())
        self.assertFalse((self.target / "CLAUDE.md").exists())
        self.assertFalse(
            (self.target / "sdd/standards/backend").exists()
        )

    def test_wizard_component_invalid_rejected(self):
        with self.assertRaises(SystemExit):
            self._run_wizard([str(self.target), "cobol"])

    def test_wizard_cancel_writes_nothing(self):
        code = self._run_wizard([str(self.target), "", "1", "1", "n"])
        self.assertEqual(code, 1)
        self.assertEqual(list(self.target.iterdir()), [])

    def test_wizard_rejects_invalid_then_accepts(self):
        code = self._run_wizard(
            [
                str(self.target),
                "",     # sem componente exclusivo
                "xx",     # inválido -> repergunta
                "2",      # claude
                "5",      # cache
                "s",
            ]
        )
        self.assertEqual(code, 0)
        self.assertTrue((self.target / "CLAUDE.md").is_file())
        self.assertTrue(
            (self.target / "sdd/standards/cache/hardness-rules.md").is_file()
        )


if __name__ == "__main__":
    unittest.main()