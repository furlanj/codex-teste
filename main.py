def soma(a, b):
    return a + b

if __name__ == "__main__":
    # BUG: variável c não existe
    resultado = soma(2, c)
    print("Resultado:", resultado)
