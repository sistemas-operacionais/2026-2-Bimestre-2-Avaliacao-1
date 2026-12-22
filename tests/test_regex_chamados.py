import unittest

from src.regex_chamados import extrair_chamados


class TestExtrairChamados(unittest.TestCase):
    def test_codigos_validos(self):
        self.assertEqual(extrair_chamados("Chamado CH-2048 aberto"), ["CH-2048"])
        self.assertEqual(extrair_chamados("(CH-0007)"), ["CH-0007"])

    def test_rejeita_correspondencias_parciais(self):
        self.assertEqual(extrair_chamados("XCH-2048"), [])
        self.assertEqual(extrair_chamados("CH-20480"), [])
        self.assertEqual(extrair_chamados("CH-20A8"), [])

    def test_varios_codigos(self):
        self.assertEqual(
            extrair_chamados("CH-1234 e CH-5678."),
            ["CH-1234", "CH-5678"],
        )

    def test_limites_com_letras_unicode(self):
        self.assertEqual(extrair_chamados("ÁCH-2048"), [])
        self.assertEqual(extrair_chamados("CH-2048é"), [])

    def test_pontuacao_e_underscore(self):
        self.assertEqual(extrair_chamados("_CH-2048_."), ["CH-2048"])

    def test_texto_vazio(self):
        self.assertEqual(extrair_chamados(""), [])

    def test_rejeita_tipo_incorreto(self):
        with self.assertRaises(TypeError):
            extrair_chamados(None)


if __name__ == "__main__":
    unittest.main()
