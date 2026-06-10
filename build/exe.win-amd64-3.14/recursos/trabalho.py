def calcular_nivel(pontos):
    if pontos < 5:
        return "Noob"
    elif pontos < 10:
        return "Intermediário"
    elif pontos < 20:
        return "Avançado"
    else:
        return "Mestre"