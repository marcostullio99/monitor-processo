import os
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory


class TesteLeiturasInsuficientes(unittest.TestCase):
    def verificar_mensagem(self, linhas, total):
        script = Path(__file__).resolve().with_name("monitor.py")
        with TemporaryDirectory() as pasta:
            destino = Path(pasta) / "dados_biorreator.csv"
            conteudo = "timestamp,temperatura\n" + linhas
            destino.write_text(conteudo, encoding="utf-8")

            resultado = subprocess.run(
                [sys.executable, "-B", str(script)],
                cwd=pasta,
                env={**os.environ, "MPLBACKEND": "Agg", "PYTHONIOENCODING": "utf-8"},
                capture_output=True,
                encoding="utf-8",
                timeout=45,
            )

            self.assertEqual(resultado.returncode, 1)
            self.assertIn("pelo menos duas leituras válidas", resultado.stderr)
            self.assertIn(f"O total de leituras válidas no CSV foi {total}.", resultado.stderr)
            self.assertNotIn("Traceback", resultado.stderr)
            self.assertFalse((Path(pasta) / "grafico_monitor.png").exists())
            self.assertEqual(destino.read_text(encoding="utf-8"), conteudo)

    def test_csv_sem_leituras(self):
        self.verificar_mensagem("", 0)

    def test_csv_com_uma_leitura(self):
        self.verificar_mensagem("2026-01-01 08:00,37.0\n", 1)

    def test_csv_com_leituras_excluidas_pelo_filtro_de_extremos(self):
        self.verificar_mensagem("2026-01-01 08:00,33.0\n2026-01-01 08:05,41.0\n", 2)
