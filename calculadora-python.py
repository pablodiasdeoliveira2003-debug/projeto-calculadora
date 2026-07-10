def soma(a, b):
    return a + b


def subtracao(a, b):
    return a - b


def multiplicacao(a, b):
    return a * b


def divisao(a, b):
    if b == 0:
        return "Erro: Divisão por zero não é permitida."
    return a / b


def ler_numero(mensagem):
    """Pede um número até a pessoa digitar um valor válido."""
    while True:
        try:
            return float(input(mensagem))
        except ValueError:
            print("Valor inválido. Digite um número (ex: 10 ou 3.5).")


def formatar_resultado(resultado):
    """Mostra número inteiro sem casas decimais, e número quebrado com decimais."""
    if isinstance(resultado, str):
        return resultado  # mensagem de erro (ex: divisão por zero)
    if resultado == int(resultado):
        return int(resultado)
    return resultado


def main():
    while True:
        a = ler_numero("Digite o primeiro número: ")
        b = ler_numero("Digite o segundo número: ")

        print("1. Soma")
        print("2. Subtração")
        print("3. Multiplicação")
        print("4. Divisão")

        escolha = input("Digite sua escolha (1/2/3/4): ")

        if escolha == '1':
            print("Resultado:", formatar_resultado(soma(a, b)))
        elif escolha == '2':
            print("Resultado:", formatar_resultado(subtracao(a, b)))
        elif escolha == '3':
            print("Resultado:", formatar_resultado(multiplicacao(a, b)))
        elif escolha == '4':
            print("Resultado:", formatar_resultado(divisao(a, b)))
        else:
            print("Escolha inválida, por favor digite uma opção válida.")

        de_novo = input("\nDeseja fazer outro cálculo? (s/n): ").strip().lower()
        if de_novo != 's':
            print("Até mais!")
            break


if __name__ == "__main__":
    main()