import contextlib
import importlib
import io
import unittest

from src import classConversion
from src.classConversion import Conversions


class ConversionsTest(unittest.TestCase):
    def test_exemplos_do_readme(self):
        self.assertEqual(Conversions.HEX_TWO_ASCII("414243"), "ABC")
        self.assertEqual(Conversions.FLOAT_BIG_ENDIAN_ABCD("41200000"), 10.0)
        self.assertEqual(Conversions.FLOAT_LITTLE_ENDIAN_DCBA("00002041"), 10.0)
        self.assertEqual(Conversions.INT16_BIG_ENDIAN_AB("FFFF"), -1)
        self.assertEqual(Conversions.INT32_BIG_ENDIAN_ABCD("0001 0000"), 65536)
        self.assertEqual(Conversions.STRING_TWO_HEX("Oi"), "4f69")
        self.assertEqual(Conversions.HEX_TWO_STRING("4f69"), "Oi")

    def test_float_de_um_registrador_aceita_espacos(self):
        self.assertEqual(Conversions.FLOAT_BIG_ENDIAN_ABCD("4120"), 10.0)
        self.assertEqual(Conversions.FLOAT_BIG_ENDIAN_ABCD("41 20"), 10.0)

    def test_int16_recusa_valor_maior_que_16_bits(self):
        self.assertEqual(
            Conversions.INT16_BIG_ENDIAN_AB("06e5 d31c"),
            "value does not fit in 16 bits",
        )

    def test_importar_o_modulo_nao_imprime_nada(self):
        saida = io.StringIO()
        with contextlib.redirect_stdout(saida):
            importlib.reload(classConversion)
        self.assertEqual(saida.getvalue(), "")


if __name__ == "__main__":
    unittest.main()
