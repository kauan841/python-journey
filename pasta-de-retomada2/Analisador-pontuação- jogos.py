jogadores = {
    "Carlos": 850,
    "Lucas": 450,
    "Marina": 1200,
    "Pedro": 300
}

def classificar_pontuacao(pontuacao):
    return "Excelente" if pontuacao >= 1000 else "Em desenvolvimento"   

for nome, pontuacao in jogadores.items():
    classificacao = classificar_pontuacao(pontuacao)
    print(f"Jogador: {nome} | Pontuação: {pontuacao} | Classificação: {classificacao}")