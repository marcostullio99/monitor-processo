import os
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory


REPOSITORIO = Path(__file__).resolve().parent
ARQUIVO_DADOS = "dados_biorreator.csv"


class ReproducaoMonitorTest(unittest.TestCase):
    def setUp(self):
        temporario = TemporaryDirectory()
        self.addCleanup(temporario.cleanup)
        self.pasta = Path(temporario.name)

    def executar_monitor(self):
        resultado = subprocess.run(
            [sys.executable, "-X", "utf8", str(REPOSITORIO / "monitor.py")],
            cwd=self.pasta,
            env={**os.environ, "MPLBACKEND": "Agg", "PYTHONIOENCODING": "utf-8"},
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            encoding="utf-8",
            timeout=45,
        )

        self.assertEqual(resultado.returncode, 0, resultado.stdout)
        linhas = resultado.stdout.splitlines()
        self.assertIn("Leituras analisadas: 288", linhas)
        self.assertIn("Anomalias encontradas: 4", linhas)
        with (self.pasta / "grafico_monitor.png").open("rb") as grafico:
            self.assertEqual(grafico.read(8), b"\x89PNG\r\n\x1a\n")
        return resultado.stdout

    def test_gera_o_csv_simulado_quando_a_pasta_esta_vazia(self):
        saida = self.executar_monitor()

        self.assertIn("Gerando dados simulados", saida)
        self.assertTrue((self.pasta / ARQUIVO_DADOS).is_file())

    def test_reproduz_o_grafico_com_o_csv_versionado(self):
        amostra = (REPOSITORIO / ARQUIVO_DADOS).read_bytes()
        csv = self.pasta / ARQUIVO_DADOS
        csv.write_bytes(amostra)

        saida = self.executar_monitor()

        self.assertNotIn("Gerando dados simulados", saida)
        self.assertEqual(csv.read_bytes(), amostra)
