import unittest
from contextlib import redirect_stdout
from datetime import datetime
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory

from monitor import detectar_anomalias, ler_dados


class LeituraCSVTest(unittest.TestCase):
    def ler_csv(self, *linhas):
        with TemporaryDirectory() as pasta:
            caminho = Path(pasta) / "leituras.csv"
            caminho.write_text(
                "\n".join(("timestamp,temperatura", *linhas)) + "\n",
                encoding="utf-8",
            )
            with redirect_stdout(StringIO()) as mensagens:
                horarios, temperaturas = ler_dados(caminho)
        self.assertEqual(mensagens.getvalue().count("Linha ignorada"), 1)
        return horarios, temperaturas

    def test_temperatura_invalida_nao_desloca_o_horario_da_anomalia(self):
        horarios, temperaturas = self.ler_csv(
            "2026-12-01 00:00,37.0",
            "2026-12-01 00:05,invalida",
            "2026-12-01 00:10,40.0",
        )

        self.assertEqual(horarios, [datetime(2026, 12, 1, 0, 0), datetime(2026, 12, 1, 0, 10)])
        self.assertEqual(temperaturas, [37.0, 40.0])
        self.assertEqual(
            detectar_anomalias(horarios, temperaturas, lic=36.0, lsc=38.0),
            [(datetime(2026, 12, 1, 0, 10), 40.0)],
        )

    def test_linha_sem_coluna_de_temperatura_nao_interrompe_a_leitura(self):
        horarios, temperaturas = self.ler_csv(
            "2026-12-01 00:00",
            "2026-12-01 00:05,37.2",
        )

        self.assertEqual(horarios, [datetime(2026, 12, 1, 0, 5)])
        self.assertEqual(temperaturas, [37.2])


if __name__ == "__main__":
    unittest.main()
