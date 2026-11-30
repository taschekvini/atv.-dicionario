pessoas = [
    {"nome": "Ana", "idade": 25},
    {"nome": "Bruno", "idade": 30},
    {"nome": "Clara", "idade": 22}
]

# Nome da segunda pessoa (índice 1)
print("Segunda pessoa:", pessoas[1]["nome"])

# Todas as idades
print("Idades:", [p["idade"] for p in pessoas])

# Frase para cada pessoa
for pessoa in pessoas:
    print(f"{pessoa['nome']} tem {pessoa['idade']} anos.")