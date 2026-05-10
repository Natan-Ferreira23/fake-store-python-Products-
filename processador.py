def extrair_precos(produtos:list) ->list:
    return list(map(lambda p: p['price'],produtos))
def filtrar_por_preco(produtos:list, valor_minimo:float)->list:
    return list(filter(lambda p: p['price']>=valor_minimo,produtos))