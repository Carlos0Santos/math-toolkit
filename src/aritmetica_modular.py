
def ler_inteiro(mensagem):
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Digite apenas números inteiros.")


def calcular_inverso(a, n):
    t = 0
    novo_t = 1
    r = n
    novo_r = a % n

    while novo_r != 0:
        quociente = r // novo_r

        t, novo_t = novo_t, t - quociente * novo_t
        r, novo_r = novo_r, r - quociente * novo_r

    if r != 1:
        return None

    return t % n


def executar_aritmetica_modular():

    print("\n=== ARITMÉTICA MODULAR EM Zn ===")

    while True:
        n = ler_inteiro("Digite o valor de n: ")

        if n > 0:
            break

        print("O valor de n deve ser maior que zero.")

    print("\n=== TABELA DA ADIÇÃO MODULAR ===\n")

    tabela = []

    for i in range(n):
        linha = []

        for j in range(n):
            print(f"Calculando {i}+{j} MOD {n}")
            linha.append((i + j) % n)

        tabela.append(linha)

    for linha in tabela:
        print(linha)

    print()

    print("\n=== TABELA DA MULTIPLICAÇÃO MODULAR ===\n")

    tabela = []

    for i in range(n):
        linha = []

        for j in range(n):
            print(f"Calculando {i}*{j} MOD {n}")
            linha.append((i * j) % n)

        tabela.append(linha)

    for linha in tabela:
        print(linha)

    print()

    print("\n=== VERIFICAÇÃO DE CONGRUÊNCIA ===")

    a = ler_inteiro("Digite o valor de a: ")
    b = ler_inteiro("Digite o valor de b: ")

    resto_a = a % n
    resto_b = b % n

    print(f"\n{a} % {n} = {resto_a}")
    print(f"{b} % {n} = {resto_b}")

    if resto_a == resto_b:
        print(f"\n{a} ≡ {b} (mod {n})")
        print("Os números são congruentes.")
    else:
        print(f"\n{a} ≠ {b} (mod {n})")
        print("Os números NÃO são congruentes.")

    # -----------------------------
    # INVERSO MULTIPLICATIVO EM Zn
    # -----------------------------

    print("\n=== INVERSO MULTIPLICATIVO EM Zn ===")

    numero = ler_inteiro("Digite o número para calcular o inverso: ")

    inverso = calcular_inverso(numero, n)

    if inverso is not None:
        print(f"Inverso de {numero} em Z{n}: {inverso}")
        print(
            f"Verificação: ({numero} * {inverso}) % {n} = "
            f"{(numero * inverso) % n}"
        )
    else:
        print(f"Não existe inverso multiplicativo de {numero} em Z{n}.")
