alunos = {
    "Carlos": [8.0, 7.5, 9.0],
    "Fernanda": [6.0, 5.5, 7.0],
    "Juliana": [9.5, 8.5, 10.0],
    "Rafael": [7.0, 6.5, 7.0]
}

print("Aprovados (média acima de 7):")
for nome, notas in alunos.items():
    media = sum(notas) / len(notas)
    if media > 7:
        print(f"- {nome}: média {media:.2f}")