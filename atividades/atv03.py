carro = {
    "marca": "Toyota",
    "modelo": "Corolla",
    "ano": 2020,
    "cor": "Prata"
}

if "preco" in carro:
    print("Preço:", carro["preco"])
else:
    print("Chave não encontrada")

if "ano" in carro:
    print("Ano do carro:", carro["ano"])