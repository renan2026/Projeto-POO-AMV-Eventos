# Testes automáticos do Amv Eventos. Para rodar, na pasta do projeto:
#     python src/teste_sistema.py

import unittest

from modelos import Motorista, Veiculo, MaterialCozinha, ItemEntrega, Evento
from banco_dados import BancoDados


class TesteSistema(unittest.TestCase):

    def setUp(self):
        # Roda antes de cada teste: cria objetos novos
        self.motorista = Motorista(1, "Carlos Silva", "123.456.789-00", "ABC12345")
        self.veiculo = Veiculo(1, "ABC-1234", "Kombi", 1200.0)
        self.panela = MaterialCozinha(1, "Panela Industrial", "Inox", "Panela 50L")

    def test_fluxo_completo_do_evento(self):
        item = ItemEntrega(1, 5, self.panela)
        item.adicionar(10)
        evento = Evento(1, "15/10/2026", "Cozinha Comunitária Centro", self.motorista, self.veiculo)
        evento.adicionar_item(item)
        evento.criar()
        evento.finalizar()
        self.assertEqual(evento.status, "Finalizado")
        self.assertEqual(evento.total_itens(), 15)

    def test_capacidade_negativa_e_recusada(self):
        with self.assertRaises(ValueError):
            Veiculo(2, "XYZ-0000", "Van", -10)

    def test_nao_remove_mais_do_que_tem(self):
        item = ItemEntrega(1, 5, self.panela)
        with self.assertRaises(ValueError):
            item.remover(6)

    def test_nao_finaliza_evento_pendente(self):
        evento = Evento(1, "15/10/2026", "Centro", self.motorista, self.veiculo)
        with self.assertRaises(ValueError):
            evento.finalizar()

    def test_nao_cancela_evento_finalizado(self):
        evento = Evento(1, "15/10/2026", "Centro", self.motorista, self.veiculo)
        evento.criar()
        evento.finalizar()
        with self.assertRaises(ValueError):
            evento.cancelar()

    def test_salvar_e_ler_do_banco(self):
        banco = BancoDados(":memory:")  # banco temporário, só na memória
        banco.salvar_motorista(self.motorista)
        banco.salvar_veiculo(self.veiculo)
        banco.salvar_material(self.panela)
        evento = Evento(None, "20/12/2026", "Bairro Norte", self.motorista, self.veiculo)
        banco.salvar_evento(evento)
        banco.salvar_item(evento, ItemEntrega(None, 3, self.panela))

        eventos = banco.listar_eventos()
        self.assertEqual(len(eventos), 1)
        self.assertEqual(eventos[0].destino, "Bairro Norte")
        self.assertEqual(eventos[0].motorista.nome, "Carlos Silva")
        self.assertEqual(eventos[0].total_itens(), 3)


if __name__ == "__main__":
    unittest.main(verbosity=2)
