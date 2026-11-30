"""Testes automáticos (unittest, sem dependências). Execute: python -m unittest -v"""
import unittest
from unittest import mock

import main
import regras as R


def ids(lista):
    return [r["id"] for r in lista]


class TestConsulta(unittest.TestCase):
    def test_t01_consulta_valida_retorna_rotas_cadastradas(self):
        res = R.consultar_rotas("boa-viagem", "recife-antigo")
        self.assertTrue(res["ok"])
        self.assertEqual(ids(res["rotas"]), ["r01", "r02", "r03", "r04", "r05"])

    def test_rf02_origem_vazia(self):
        self.assertEqual(R.validar_consulta("", "recife-antigo")["campo"], "origem")

    def test_rf02_origem_desconhecida(self):
        self.assertFalse(R.validar_consulta("marte", "recife-antigo")["ok"])

    def test_rf02_destino_vazio(self):
        self.assertEqual(R.validar_consulta("derby", "")["campo"], "destino")

    def test_rf02_destino_desconhecido(self):
        self.assertEqual(R.validar_consulta("derby", "marte")["campo"], "destino")

    def test_rf02_origem_igual_destino(self):
        self.assertFalse(R.validar_consulta("derby", "derby")["ok"])

    def test_t02_dados_de_cada_rota_validos(self):
        for r in R.ROTAS:
            self.assertIsInstance(r["custo_centavos"], int)
            self.assertGreaterEqual(r["custo_centavos"], 0)
            self.assertIsInstance(r["tempo_min"], int)
            self.assertGreater(r["tempo_min"], 0)
            self.assertIn(r["lotacao"], R.LOTACOES)

    def test_rn01_rotas_usam_locais_cadastrados(self):
        for r in R.ROTAS:
            self.assertIsNotNone(R.nome_do_local(r["origem"]))
            self.assertIsNotNone(R.nome_do_local(r["destino"]))

    def test_t03_trajeto_sem_rota(self):
        res = R.consultar_rotas("centro", "boa-viagem")
        self.assertTrue(res["ok"])
        self.assertEqual(res["rotas"], [])
        self.assertTrue(res["mensagem"].startswith("Não há rota"))

    def test_rn02_nao_devolve_rotas_de_outro_trajeto(self):
        for r in R.consultar_rotas("recife-antigo", "boa-viagem")["rotas"]:
            self.assertEqual((r["origem"], r["destino"]), ("recife-antigo", "boa-viagem"))

    def test_consulta_devolve_copias(self):
        res = R.consultar_rotas("boa-viagem", "recife-antigo")
        res["rotas"][0]["custo_centavos"] = 1
        self.assertEqual(R.consultar_rotas("boa-viagem", "recife-antigo")["rotas"][0]["custo_centavos"], 450)


class TestOrdenacao(unittest.TestCase):
    def setUp(self):
        self.lista = R.consultar_rotas("boa-viagem", "recife-antigo")["rotas"]

    def test_t04_ca07_menor_custo(self):
        o = R.ordenar_rotas(self.lista, "custo")
        self.assertEqual([r["custo_centavos"] for r in o], [300, 450, 450, 520, 2200])

    def test_t05_ca08_menor_tempo(self):
        self.assertEqual(ids(R.ordenar_rotas(self.lista, "tempo")), ["r04", "r01", "r05", "r03", "r02"])

    def test_ca09_empate_de_custo_mantem_todas(self):
        o = R.ordenar_rotas(self.lista, "custo")
        self.assertEqual(len(o), len(self.lista))
        self.assertEqual(ids(o)[1:3], ["r01", "r02"])

    def test_ca09_empate_de_tempo_mantem_todas(self):
        o = R.ordenar_rotas(self.lista, "tempo")
        self.assertEqual(len(o), 5)
        self.assertEqual(ids(o)[1:3], ["r01", "r05"])

    def test_rn08_nao_altera_dados_nem_lista_original(self):
        volta = R.consultar_rotas("recife-antigo", "boa-viagem")["rotas"]
        antes = [dict(r) for r in volta]
        o = R.ordenar_rotas(volta, "custo")
        self.assertEqual(volta, antes)
        self.assertCountEqual([tuple(sorted(r.items())) for r in o], [tuple(sorted(r.items())) for r in antes])

    def test_ordem_padrao_mantem_ordem_cadastrada(self):
        self.assertEqual(ids(R.ordenar_rotas(self.lista, "padrao")), ids(self.lista))


class TestEscolhaEFormatos(unittest.TestCase):
    def test_rf05_escolher_existente(self):
        lista = R.consultar_rotas("boa-viagem", "recife-antigo")["rotas"]
        e = R.escolher_rota(lista, "r04")
        self.assertTrue(e["ok"])
        self.assertEqual(e["rota"]["id"], "r04")

    def test_rf05_escolher_inexistente(self):
        lista = R.consultar_rotas("boa-viagem", "recife-antigo")["rotas"]
        self.assertFalse(R.escolher_rota(lista, "r06")["ok"])

    def test_formatar_moeda(self):
        self.assertEqual(R.formatar_moeda(0), "R$ 0,00")
        self.assertEqual(R.formatar_moeda(450), "R$ 4,50")
        self.assertEqual(R.formatar_moeda(1805), "R$ 18,05")
        self.assertEqual(R.formatar_moeda(123456), "R$ 1.234,56")

    def test_formatar_tempo(self):
        self.assertEqual(R.formatar_tempo(45), "45 min")
        self.assertEqual(R.formatar_tempo(60), "1 h")
        self.assertEqual(R.formatar_tempo(95), "1 h 35 min")

    def test_resolver_local_por_numero_e_nome(self):
        self.assertEqual(R.resolver_local("1"), "boa-viagem")
        self.assertEqual(R.resolver_local("recife antigo"), "recife-antigo")
        self.assertEqual(R.resolver_local("  RECIFE   ANTIGO "), "recife-antigo")
        self.assertEqual(R.resolver_local("Centro (Santo Antônio)"), "centro")
        self.assertIsNone(R.resolver_local("0"))
        self.assertIsNone(R.resolver_local("9"))
        self.assertIsNone(R.resolver_local("marte"))
        self.assertIsNone(R.resolver_local(""))


class TestTerminal(unittest.TestCase):
    """Fluxo completo do programa de terminal com entradas simuladas."""

    def rodar(self, entradas):
        saida = []
        it = iter(entradas)
        main.executar(entrada=lambda prompt="": next(it), saida=saida.append)
        return "\n".join(saida)

    def test_fluxo_completo(self):
        texto = self.rodar(["1", "1", "2", "2", "3", "4", "3", "0", "0"])
        self.assertIn("5 alternativa(s)", texto)
        self.assertIn("menor custo", texto)
        self.assertIn("menor tempo", texto)
        self.assertIn("Alternativa escolhida:", texto)
        self.assertIn("sem compra, reserva ou pagamento", texto)
        self.assertIn("Até logo!", texto)

    def test_entrada_invalida_pede_de_novo(self):
        texto = self.rodar(["1", "marte", "1", "recife antigo", "0", "0"])
        self.assertIn("Opção não reconhecida", texto)

    def test_ausencia_de_rota(self):
        texto = self.rodar(["1", "3", "1", "0"])
        self.assertIn("Não há rota cadastrada", texto)

    def test_origem_igual_destino(self):
        texto = self.rodar(["1", "1", "1", "0"])
        self.assertIn("devem ser diferentes", texto)


if __name__ == "__main__":
    unittest.main()
