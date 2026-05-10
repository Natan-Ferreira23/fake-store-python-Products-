import aiohttp
URL="https://fakestoreapi.com/products"

async def buscar_produtos() ->list:
    async with aiohttp.ClientSession() as session: 
        async with session.get(URL) as response:
            return await response.json()