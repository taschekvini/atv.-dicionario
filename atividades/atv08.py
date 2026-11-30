inventario = {
    "Teclado": 15,
    "Mouse": 30,
    "Monitor": 8
}

# Adicionar novos produtos
inventario["Headset"] = 12
inventario["Webcam"] = 5

# Atualizar o estoque de um produto
inventario["Mouse"] += 10  # Agora tem 40

# Remover um item do estoque
inventario.pop("Webcam")

# Listar todos os produtos e quantidades
print("--- Inventário Atual ---")
for produto, quantidade in inventario.items():
    print(f"{produto}: {quantidade} unidades")