estoque_db = {
    'produto_A': 10,
    'produto_B': 5,
}

def verificar_estoque(item_id: str, quantidade: int) -> bool:
    return estoque_db.get(item_id, 0) >= quantidade

def remover_do_estoque(item_id: str, quantidade: int):
    if verificar_estoque(item_id, quantidade):
        estoque_db[item_id] -= quantidade
        return True
    return False