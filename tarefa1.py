def filtrar_chamadas_criticas(chamadas):
    ids_criticos = [];
    for chamada in chamadas:
        if (chamada["status"] == "ERRO" or (chamada["status"] == "CONCLUIDA" and chamada["duracao"] < 5)):
            ids_criticos.append(chamada["id"]);
    return ids_criticos;

chamadas = [
    {"id": 101, "status": "CONCLUIDA", "duracao": 120},
    {"id": 102, "status": "ERRO", "duracao": 0},
    {"id": 103, "status": "CONCLUIDA", "duracao": 3}
]

print(filtrar_chamadas_criticas(chamadas));