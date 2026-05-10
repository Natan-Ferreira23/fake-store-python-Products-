def produto_valido(produto:dict)->bool:

    if not isinstance(produto,dict):
        return False
    
    if "title" not in produto or "price" not in produto or "category" not in produto:
        return False
    
    if not isinstance(produto['price'],(int,float)):
        return False
    
    if produto['price'] <= 0:
        return False
    
    return True
