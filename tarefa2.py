def limpar_numeros_telefone(telefones):
    telefones_limpos = [];
    for telefone in telefones:
        somente_digitos = "".join(char for char in telefone if char.isdigit());
        telefones_limpos.append(somente_digitos);
    return telefones_limpos;

entrada = ["(11) 91234-5678", "+55 11 90000-1111"];
print(limpar_numeros_telefone(entrada));