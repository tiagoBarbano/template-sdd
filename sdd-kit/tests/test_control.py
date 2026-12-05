"""Testes do controle determinístico de runs (sdd/scripts/control.py).

Cobrem a máquina de estados, as regras de gate e a integração com o
contrato de sdd/schemas/validate_run.py.
"""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

KIT_ROOT = Path(__file__).resolve().parents[2]
CONTROL = KIT_ROOT / "sdd" / "scripts" / "control.py"
sys.path.insert(0, str(KIT_ROOT / "sdd" / "schemas"))

import validate_run as vr  # noqa: E402


def run_cli(*args: str, cwd: Path) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(CONTROL), *args],
        cwd=cwd,
        capture_output=True,
        text=True,
    )


class ControlTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name)
        self.runs = self.tmp / "docs" / "plan" / "sdd-runs"

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def new_run(self, feature: str = "checkout-pagination", **extra: str) -> subprocess.CompletedProcess:
        return run_cli("new", feature, "--project", "demo", *sum(([f"--{k}", v] for k, v in extra.items()), []), cwd=self.tmp)

    def assert_valid(self, path: Path) -> dict:
        data = json.loads(path.read_text(encoding="utf-8"))
        errors, _warnings = vr.validate(data, path)
        self.assertEqual(errors, [], f"run inválido: {errors}")
        return data

    # --- new ---------------------------------------------------------------

    def test_new_crea_run_valido(self) -> None:
        result = self.new_run()
        self.assertEqual(result.returncode, 0, result.stderr)
        path = self.runs / "checkout-pagination.json"
        self.assertTrue(path.is_file())
        data = self.assert_valid(path)
        self.assertEqual(data["workflow"], "full")
        self.assertEqual(data["stages"]["specification"]["status"], "in_progress")
        self.assertEqual(len(data["history"]), 1)

    def test_new_rejeita_duplicado(self) -> None:
        self.new_run()
        result = self.new_run()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("ja existe", result.stderr)

    def test_new_lightweight_exige_aprovador(self) -> None:
        result = self.new_run(workflow="lightweight")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("--approver", result.stderr)

    def test_new_lightweight_com_aprovador(self) -> None:
        result = self.new_run(
            feature="fix-typo",
            workflow="lightweight",
            approver="Ana",
            evidence="spec aprovada em PR #1",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        data = self.assert_valid(self.runs / "fix-typo.json")
        self.assertEqual(data["stages"]["specification"]["status"], "approved")

    # --- set / gate ----------------------------------------------------------

    def test_start_implementation_sem_gates_e_recusado(self) -> None:
        self.new_run()
        result = run_cli("start", "checkout-pagination", "implementation", cwd=self.tmp)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("gates", result.stderr)

    def test_set_par_invalido_e_recusado(self) -> None:
        self.new_run()
        # Specification aprovada nao pode voltar para awaiting_approval
        # (nao esta na tabela de transicoes do grupo documental).
        must_gate = run_cli(
            "gate", "checkout-pagination", "specification",
            "--approver", "Ana", "--evidence", "PR #1", cwd=self.tmp,
        )
        self.assertEqual(must_gate.returncode, 0, must_gate.stderr)
        result = run_cli(
            "set", "checkout-pagination", "specification", "awaiting_approval", cwd=self.tmp,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("nao permitida", result.stderr)

    def test_gate_exige_aprovador_e_evidencia(self) -> None:
        self.new_run()
        result = run_cli("gate", "checkout-pagination", "specification", cwd=self.tmp)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("--approver", result.stderr)

    def test_fluxo_completo_ate_implantacao(self) -> None:
        self.new_run()
        run_id = "checkout-pagination"

        def must(*args: str) -> None:
            result = run_cli(*args, cwd=self.tmp)
            self.assertEqual(result.returncode, 0, f"{args}: {result.stderr}")

        # Gates documentais.
        must("gate", run_id, "specification", "--approver", "Ana", "--evidence", "PR #1 aprovado")
        must("start", run_id, "analysis")
        must("set", run_id, "analysis", "awaiting_approval", "--evidence", "analise completa")
        must("gate", run_id, "analysis", "--approver", "Ana", "--evidence", "analise aprovada")
        must("start", run_id, "implementationPlan")
        must("gate", run_id, "implementationPlan", "--approver", "Bruno", "--evidence", "plano no PR #2")
        must("start", run_id, "planValidation")
        must("gate", run_id, "planValidation", "--approver", "Bruno", "--evidence", "plano validado")

        # Trabalho.
        must("start", run_id, "implementation")
        must("set", run_id, "implementation", "completed", "--evidence", "código no PR #2")
        must("start", run_id, "testing")
        must("set", run_id, "testing", "completed", "--evidence", "testes verdes no CI")
        must("start", run_id, "traceability")
        must("set", run_id, "traceability", "completed", "--evidence", "matriz atualizada")

        # Revisão e implantação.
        must("start", run_id, "codeReview")
        must("gate", run_id, "codeReview", "--approver", "Carla", "--evidence", "PR #3 aprovado")
        must("set", run_id, "deployment", "ready", "--evidence", "janela de deploy")
        must("start", run_id, "deployment")
        must(
            "gate", run_id, "deployment",
            "--approver", "Daniela", "--evidence", "release 1.0.0 em produção",
            "--environment", "prod", "--version", "1.0.0",
        )

        data = self.assert_valid(self.runs / f"{run_id}.json")
        self.assertEqual(data["stages"]["deployment"]["status"], "deployed")
        self.assertEqual(data["history"][-1]["stage"], "deployment")

    def test_not_applicable_fora_do_perfil_leve_e_recusado(self) -> None:
        self.new_run()
        # Precisaria de analysis not_started, mas o gate anterior ainda não é
        # terminal; mesmo assim a recusa deve ser pelo par/perfil, não só gate.
        result = run_cli(
            "set", "checkout-pagination", "analysis", "not_applicable",
            "--reason", "sem impacto", "--evidence", "análise de impacto", cwd=self.tmp,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("not_applicable", result.stderr)

    def test_blocked_exige_motivo(self) -> None:
        self.new_run()
        result = run_cli("set", "checkout-pagination", "specification", "blocked", cwd=self.tmp)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("--reason", result.stderr)

    # --- request (fluxo de aprovacao humana) --------------------------------

    def test_request_marca_awaiting_approval_imprime_criterio(self) -> None:
        self.new_run()
        result = run_cli("request", "checkout-pagination", "specification", cwd=self.tmp)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("PEDIDO DE APROVACAO", result.stdout)
        self.assertIn("aprovacao humana funcional", result.stdout)
        self.assertIn("control.py gate checkout-pagination specification", result.stdout)
        data = self.assert_valid(self.runs / "checkout-pagination.json")
        self.assertEqual(data["stages"]["specification"]["status"], "awaiting_approval")

    def test_request_pos_awaiting_aprova_via_gate(self) -> None:
        self.new_run()
        run_cli("request", "checkout-pagination", "specification", cwd=self.tmp)
        result = run_cli(
            "gate", "checkout-pagination", "specification",
            "--approver", "Ana", "--evidence", "PR #1", cwd=self.tmp,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        data = self.assert_valid(self.runs / "checkout-pagination.json")
        self.assertEqual(data["stages"]["specification"]["status"], "approved")
        self.assertEqual(data["stages"]["specification"]["approver"], "Ana")

    def test_request_em_etapa_de_trabalho_nao_altera_estado(self) -> None:
        self.new_run()
        # Avanca ate a implementation ficar em andamento.
        for args in (
            ("gate", "checkout-pagination", "specification", "--approver", "Ana", "--evidence", "PR #1"),
            ("start", "checkout-pagination", "analysis"),
            ("gate", "checkout-pagination", "analysis", "--approver", "Ana", "--evidence", "analise"),
            ("start", "checkout-pagination", "implementationPlan"),
            ("gate", "checkout-pagination", "implementationPlan", "--approver", "Bruno", "--evidence", "plano"),
            ("start", "checkout-pagination", "planValidation"),
            ("gate", "checkout-pagination", "planValidation", "--approver", "Bruno", "--evidence", "validado"),
            ("start", "checkout-pagination", "implementation"),
        ):
            result = run_cli(*args, cwd=self.tmp)
            self.assertEqual(result.returncode, 0, f"{args}: {result.stderr}")
        before = (self.runs / "checkout-pagination.json").read_text(encoding="utf-8")
        result = run_cli("request", "checkout-pagination", "implementation", cwd=self.tmp)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("estado atual da etapa: 'in_progress'", result.stdout)
        after = (self.runs / "checkout-pagination.json").read_text(encoding="utf-8")
        self.assertEqual(before, after, "request em etapa de trabalho nao deve alterar o run")

    # --- status ---------------------------------------------------------------

    # --- artifact (vinculacao de artefatos) ---------------------------------

    def test_artifact_vincula_especificacao_sem_alterar_estados(self) -> None:
        self.new_run()
        before = self.assert_valid(self.runs / "checkout-pagination.json")
        result = run_cli(
            "artifact", "checkout-pagination", "specification",
            "docs/domains/checkout/specification.md", cwd=self.tmp,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        data = self.assert_valid(self.runs / "checkout-pagination.json")
        self.assertEqual(
            data["artifacts"]["specification"],
            "docs/domains/checkout/specification.md",
        )
        # Artefato e vinculo, nao estado: nada mais muda.
        self.assertEqual(data["stages"], before["stages"])
        self.assertEqual(data["history"], before["history"])

    def test_artifact_rejeita_chave_desconhecida(self) -> None:
        self.new_run()
        result = run_cli(
            "artifact", "checkout-pagination", "qcRelatorio", "docs/x.md", cwd=self.tmp,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("chave desconhecida", result.stderr)

    def test_artifact_rejeita_valor_fora_de_md(self) -> None:
        self.new_run()
        result = run_cli(
            "artifact", "checkout-pagination", "specification", "docs/x.txt", cwd=self.tmp,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(".md", result.stderr)

    def test_artifact_pullrequest_exige_url(self) -> None:
        self.new_run()
        ruim = run_cli(
            "artifact", "checkout-pagination", "pullRequest", "PR-123", cwd=self.tmp,
        )
        self.assertNotEqual(ruim.returncode, 0)
        self.assertIn("http", ruim.stderr)
        bom = run_cli(
            "artifact", "checkout-pagination", "pullRequest",
            "https://github.com/org/repo/pull/123", cwd=self.tmp,
        )
        self.assertEqual(bom.returncode, 0, bom.stderr)
        data = self.assert_valid(self.runs / "checkout-pagination.json")
        self.assertEqual(
            data["artifacts"]["pullRequest"],
            "https://github.com/org/repo/pull/123",
        )

    # --- rota lightweight completa -------------------------------------------

    def test_fluxo_lightweight_completo(self) -> None:
        # Correcao localizada: specification preexistente ja aprovada e
        # importada no `new`; etapas dispensaveis saem por not_applicable
        # com motivo + evidencia; obrigatorias (implementacao, testes,
        # revisao independente e PR) permanecem.
        result = run_cli(
            "new", "fix-carrinho", "--project", "demo",
            "--workflow", "lightweight",
            "--approver", "Ana", "--evidence", "spec aprovada no PR #10",
            cwd=self.tmp,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        run_id = "fix-carrinho"
        data = self.assert_valid(self.runs / f"{run_id}.json")
        self.assertEqual(data["workflow"], "lightweight")
        self.assertEqual(data["stages"]["specification"]["status"], "approved")

        def must(*args: str) -> None:
            res = run_cli(*args, cwd=self.tmp)
            self.assertEqual(res.returncode, 0, f"{args}: {res.stderr}")

        # Vincula a specification aprovada existente ao run.
        must("artifact", run_id, "specification", "docs/domains/carrinho/specification.md")

        # Etapas dispensaveis: not_applicable exige motivo + evidencia.
        must("set", run_id, "analysis", "not_applicable",
             "--reason", "correcao mecanica sem impacto arquitetural",
             "--evidence", "diff isolado em um componente")
        must("set", run_id, "implementationPlan", "not_applicable",
             "--reason", "correcao localizada sem plano dedicado",
             "--evidence", "correcao de um arquivo")
        must("set", run_id, "planValidation", "not_applicable",
             "--reason", "sem plano a validar",
             "--evidence", "etapa dispensada no perfil lightweight")

        # Obrigatorias.
        must("start", run_id, "implementation")
        must("set", run_id, "implementation", "completed", "--evidence", "correcao no PR #11")
        must("start", run_id, "testing")
        must("set", run_id, "testing", "completed", "--evidence", "teste de regressao verde no CI")
        must("set", run_id, "traceability", "not_applicable",
             "--reason", "sem requisito novo a rastrear",
             "--evidence", "spec preexistente coberta por teste de regressao")
        must("start", run_id, "codeReview")
        must("gate", run_id, "codeReview", "--approver", "Carla", "--evidence", "PR #11 aprovado")
        must("set", run_id, "deployment", "ready", "--evidence", "janela de deploy")
        must("start", run_id, "deployment")
        must("gate", run_id, "deployment",
             "--approver", "Daniela", "--evidence", "hotfix 1.0.1 em producao",
             "--environment", "prod", "--version", "1.0.1")

        data = self.assert_valid(self.runs / f"{run_id}.json")
        self.assertEqual(data["stages"]["analysis"]["status"], "not_applicable")
        self.assertEqual(data["stages"]["traceability"]["status"], "not_applicable")
        self.assertEqual(data["stages"]["codeReview"]["status"], "approved")
        self.assertEqual(data["stages"]["deployment"]["status"], "deployed")
        self.assertEqual(data["artifacts"]["specification"], "docs/domains/carrinho/specification.md")

    def test_status_mostra_derivacoes(self) -> None:
        self.new_run()
        result = run_cli("status", "checkout-pagination", cwd=self.tmp)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("in_progress", result.stdout)
        self.assertIn("specification", result.stdout)


if __name__ == "__main__":
    unittest.main()
