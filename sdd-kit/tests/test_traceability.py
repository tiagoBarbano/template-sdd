"""Testes do verificador de marcadores de rastreabilidade.

Cobrem sdd/scripts/check_traceability.py: cobertura REQ/AC, marcadores
desconhecidos, --allow-missing, arquivos ignorados e RNF/RN informativos.
"""

from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

KIT_ROOT = Path(__file__).resolve().parents[2]
CHECK = KIT_ROOT / "sdd" / "scripts" / "check_traceability.py"

SPEC = """# Ofertas

> **Domínio:** vendas
> **Feature:** ofertas
> **Status:** aprovada
> **Perfil de uso:** to-be
> **Run SDD:** docs/plan/sdd-runs/2026-001.json
> **Fontes:** STORY-123

## 6. Requisitos Funcionais

- **REQ-001** — Criar oferta.
- **REQ-002** — Listar ofertas.

## 7. Requisitos Não Funcionais

- **RNF-001** — Responder em 300 ms.

## 14. Critérios de Aceite

- **AC-001** — Oferta criada com dados válidos (REQ-001).
- **AC-002** — Listagem paginada (REQ-002).
"""


def run_check(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(CHECK), *args],
        capture_output=True,
        text=True,
    )


class CheckTraceabilityTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name)
        self.spec = self.tmp / "specification.md"
        self.spec.write_text(SPEC, encoding="utf-8")
        self.code = self.tmp / "src"
        self.code.mkdir()

    def tearDown(self):
        self._tmp.cleanup()

    def write(self, name: str, content: str) -> None:
        path = self.code / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    def test_full_coverage_passes(self):
        self.write("oferta.py", "# SDD: REQ-001, AC-001\ndef criar():\n    pass\n")
        self.write("listagem.ts", "// SDD: REQ-002, AC-002\nexport const listar = () => [];\n")
        result = run_check(str(self.spec), str(self.code))
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("REQ-001", result.stdout)
        self.assertIn("ok:", result.stdout)

    def test_missing_marker_fails_and_allow_missing_passes(self):
        self.write("oferta.py", "# SDD: REQ-001, AC-001\ndef criar():\n    pass\n")
        result = run_check(str(self.spec), str(self.code))
        self.assertEqual(result.returncode, 1)
        self.assertIn("AC-002", result.stdout)
        relaxed = run_check("--allow-missing", str(self.spec), str(self.code))
        self.assertEqual(relaxed.returncode, 0, relaxed.stdout + relaxed.stderr)
        self.assertIn("aviso", relaxed.stdout)

    def test_unknown_marker_fails_even_with_allow_missing(self):
        self.write("extra.py", "# SDD: REQ-099\ncode\n")
        self.write("oferta.py", "# SDD: REQ-001, REQ-002, AC-001, AC-002\ncode\n")
        result = run_check("--allow-missing", str(self.spec), str(self.code))
        self.assertEqual(result.returncode, 1)
        self.assertIn("REQ-099", result.stdout)

    def test_skip_dirs_and_non_code_files(self):
        self.write("oferta.py", "# SDD: REQ-001, AC-001\n")
        self.write("listagem.ts", "// SDD: REQ-002, AC-002\n")
        node_modules = self.code / "node_modules" / "lib"
        node_modules.mkdir(parents=True)
        (node_modules / "junk.py").write_text("# SDD: REQ-050\n", encoding="utf-8")
        (self.code / "notas.md").write_text("# SDD: REQ-077\n", encoding="utf-8")
        result = run_check(str(self.spec), str(self.code))
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertNotIn("REQ-050", result.stdout)
        self.assertNotIn("REQ-077", result.stdout)

    def test_rnf_without_marker_is_informational(self):
        self.write("oferta.py", "# SDD: REQ-001, REQ-002, AC-001, AC-002\n")
        result = run_check(str(self.spec), str(self.code))
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("RNF-001", result.stdout)

    def test_missing_specification_fails(self):
        result = run_check(str(self.tmp / "nao-existe.md"), str(self.code))
        self.assertEqual(result.returncode, 1)
        self.assertIn("erro", result.stdout)


if __name__ == "__main__":
    unittest.main()
