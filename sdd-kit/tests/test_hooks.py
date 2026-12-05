"""Testes do hook pre-commit (sdd/scripts/hooks/pre-commit).

Montam repositórios git temporários reais para verificar o enforcement
local sem depender de CI remoto (recomendação B do controle de runs).
"""

from __future__ import annotations

import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

KIT_ROOT = Path(__file__).resolve().parents[2]
HOOK_SRC = KIT_ROOT / "sdd" / "scripts" / "hooks" / "pre-commit"
SDD_KIT = KIT_ROOT / "sdd-kit" / "sdd_kit"


def git(*args: str, cwd: Path) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True)


class PreCommitHookTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.repo = Path(self._tmp.name)
        git("init", "-q", cwd=self.repo)
        git("config", "user.email", "teste@kit-sdd", cwd=self.repo)
        git("config", "user.name", "Teste do Kit", cwd=self.repo)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def install_kit(self) -> None:
        result = subprocess.run(
            [
                "python3", str(SDD_KIT), "init", str(self.repo),
                "--assistant", "copilot", "--stack", "java", "--yes",
            ],
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        hook = self.repo / ".git" / "hooks" / "pre-commit"
        shutil.copy2(HOOK_SRC, hook)
        hook.chmod(0o755)
        git("add", "-A", cwd=self.repo)
        commit = git("commit", "-qm", "instala kit", cwd=self.repo)
        self.assertEqual(commit.returncode, 0, commit.stderr)

    def run_hook(self) -> subprocess.CompletedProcess:
        return subprocess.run(
            [str(self.repo / ".git" / "hooks" / "pre-commit")],
            cwd=self.repo,
            capture_output=True,
            text=True,
        )

    def test_repo_sem_kit_e_ignorado(self) -> None:
        hook = self.repo / ".git" / "hooks" / "pre-commit"
        shutil.copy2(HOOK_SRC, hook)
        hook.chmod(0o755)
        result = self.run_hook()
        self.assertEqual(result.returncode, 0)
        self.assertIn("não instalado", result.stdout)

    def test_bloqueia_run_invalido(self) -> None:
        self.install_kit()
        run = self.repo / "docs" / "plan" / "sdd-runs" / "quebrado.json"
        run.parent.mkdir(parents=True, exist_ok=True)
        run.write_text("{ invalido", encoding="utf-8")
        git("add", str(run), cwd=self.repo)
        result = self.run_hook()
        self.assertEqual(result.returncode, 1)
        self.assertIn("quebrado.json", result.stdout + result.stderr)

    def test_aprova_run_valido(self) -> None:
        self.install_kit()
        created = subprocess.run(
            ["python3", "sdd/scripts/control.py", "new", "pedido-hook", "--project", "demo"],
            cwd=self.repo,
            capture_output=True,
            text=True,
        )
        self.assertEqual(created.returncode, 0, created.stderr)
        git("add", "docs/plan/sdd-runs/pedido-hook.json", cwd=self.repo)
        result = self.run_hook()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_bloqueia_regressao_de_consistencia(self) -> None:
        self.install_kit()
        agente = self.repo / "sdd" / "agents" / "sdd-quebrado.agent.md"
        agente.write_text("sem frontmatter de agente\n", encoding="utf-8")
        git("add", str(agente), cwd=self.repo)
        result = self.run_hook()
        self.assertEqual(result.returncode, 1)


if __name__ == "__main__":
    unittest.main()
