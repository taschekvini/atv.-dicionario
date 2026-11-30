contatos = {
    "Lucas": "47 99999-1111",
    "Mariana": "47 98888-2222"
}

# Adicionar um novo contato
contatos["Pedro"] = "47 97777-3333"

# Remover um contato existente
del contatos["Mariana"]

# Atualizar o número de telefone de um contato
contatos["Lucas"] = "47 99999-0000"

# Verificar se um nome está presente
busca = "Lucas"
if busca in contatos:
    print(f"{busca} está na agenda: {contatos[busca]}")
else:
    print(f"{busca} não foi encontrado na agenda.")