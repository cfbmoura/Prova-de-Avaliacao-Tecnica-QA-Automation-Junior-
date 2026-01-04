def calcular_faturamento(custo_por_minuto, duracoes_chamadas):
    if duracoes_chamadas == 0:
        print("Não há chamadas para faturar.");
        return 0;
    total_minutos = sum(duracoes_chamadas);
    faturamento_total = custo_por_minuto * total_minutos;
    return faturamento_total;

custo = 0.50;
duracoes = [10, 5, 3];

print(calcular_faturamento(custo, duracoes));