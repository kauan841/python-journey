numeros = (15, 5)


def calcular(a, b):
    resultados = {
        "Soma": a + b,
        "Subtração": a - b,
        "Multiplicação": a * b
    }

    return resultados


resultado = calcular(*numeros)

for operacao, valor in resultado.items():
    print(f"{operacao}: {valor}")