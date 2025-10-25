from . import gerenciador_estoque

def processar_pedido(item_id: str, quantidade: int) -> str:
    if gerenciador_estoque.verificar_estoque(item_id, quantidade):
        gerenciador_estoque.remover_do_estoque(item_id, quantidade)
        return "Pedido Aprovado"
    else:
        return "Estoque Insuficiente"