
def executar_operacoes_numeros():

    print("\n=== MDC, MMC, DIV e MOD ===")

    # Entrada
    while True:
        try:
            a = int(input("Digite o primeiro número: "))
            b = int(input("Digite o segundo número: "))

            if b == 0:
                print("O segundo número não pode ser zero.")
                continue

            break

        except ValueError:
            print("Digite apenas números inteiros.")

    # Guardar originais
    x = a
    y = b

    # DIV e MOD
    quociente = a // b
    resto = a % b

    print("\n=== DIVISÃO INTEIRA ===")
    print(f"{a} ÷ {b}")
    print(f"DIV = {quociente}")
    print(f"MOD = {resto}")

    print("\n=== PASSO A PASSO DO MDC ===")

    passo = 1

    while b != 0:

        print(f"\n--- PASSO {passo} ---")
        print("Valores atuais:")
        print(f"a = {a}")
        print(f"b = {b}")

        print("\nAplicando:")
        print(f"r = {a} % {b}")

        r = a % b

        print(f"r = {r}")

        print("\nDivisão Euclidiana:")
        print(f"{a} = {b} x ({a // b}) + {r}")

        print("\nAtualizando valores:")

        a = b
        b = r

        print(f"Novo a = {a}")
        print(f"Novo b = {b}")

        passo += 1

    # MDC
    mdc = abs(a)

    print("\n=== MDC ENCONTRADO ===")
    print(f"MDC = {mdc}")

    print("\n=== PASSO A PASSO DO MMC ===")
    print("Fórmula:")
    print(f"MMC = ({x} x {y}) // MDC")

    print("\nSubstituindo valores:")
    print(f"MMC = ({x} x {y}) // {mdc}")

    multiplicacao = abs(x * y)

    print(f"MMC = {multiplicacao} // {mdc}")

    mmc = multiplicacao // mdc if mdc != 0 else 0

    print(f"MMC = {mmc}")

    print("\n=== RESULTADOS FINAIS ===")
    print(f"DIV = {quociente}")
    print(f"MOD = {resto}")
    print(f"MDC = {mdc}")
    print(f"MMC = {mmc}")
