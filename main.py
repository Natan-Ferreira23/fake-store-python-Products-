import asyncio 
from api import buscar_produtos
from validacoes import produto_valido
from processador import extrair_precos, filtrar_por_preco
from relatorios import gerar_relatorio_financeiro, resumo_por_categoria

async def main():
    #buscar dados da API
    produtos = await buscar_produtos()
    lista_produtos=list(produtos)
    print(f"Produtos carregados: {len(lista_produtos)}")

    ##produtos validos
    produtos_validos = list(filter(produto_valido,lista_produtos))
    print(f"PRODUTOS VALIDOS: {len(produtos_validos)}")

    ##FILTRAR PRODUTOS POR PRECO
    produtos_caros = filtrar_por_preco(produtos,100)
    print(f"PRODUTOS acima de R$100: {len(produtos_caros)}")

    ##processar precos
    precos=extrair_precos(lista_produtos)
    print(f"Preços:{precos}")

    ##Relatorio financeiro
    total,maior,menor,medio = gerar_relatorio_financeiro(precos)
    print("\n --- Relatório Financeiro ---")
    print(f"Total R$: {total}")
    print(f"Maior R$: {maior}")
    print(f"Menor R$: {menor}")
    print(f"Medio R$: {medio}")

    ##Relatorio por categoria
    categorias = resumo_por_categoria(produtos_caros)
    print("\n --- Produtos por categoria --- ")
    for categoria,quantidade in categorias.items():
        print(f"{categoria} - {quantidade}")


if __name__=="__main__":
    asyncio.run(main())