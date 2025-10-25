import pytest
from . import processador_pedidos, gerenciador_estoque

def setup_function():
    gerenciador_estoque.estoque_db = {'produto_A': 10, 'produto_B': 5}

def test_processar_pedido_com_sucesso():
    resultado = processador_pedidos.processar_pedido('produto_A', 7)

    assert resultado == "Pedido Aprovado"
    assert gerenciador_estoque.estoque_db['produto_A'] == 3

def test_processar_pedido_com_falha_de_estoque():
    resultado = processador_pedidos.processar_pedido('produto_B', 10)

    assert resultado == "Estoque Insuficiente"
    assert gerenciador_estoque.estoque_db['produto_B'] == 5