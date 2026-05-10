def resumo_por_categoria(produtos:list)->dict:
    categorias = {}
    for produto in produtos:
        categoria = produto['category']
        if categoria not in categorias:
            categorias[categoria]=0
        
        categorias[categoria]+=1

    return categorias

def gerar_relatorio_financeiro(precos:list)->tuple:
    total = sum(precos)
    maior = max(precos)
    menor = min(precos)
    media = total/len(precos)

    return total, maior,menor,media