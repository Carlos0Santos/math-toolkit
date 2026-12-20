def criar_conjunto(mensagem):

    entrada = input(mensagem)

    entrada = entrada.replace(",", " ")
    partes = entrada.split()

    conjunto = set()

    for item in partes:
        try:
            numero = int(item)
            conjunto.add(numero)

        except ValueError:
            print(f"Valor inválido ignorado: {item}")

    return conjunto


def executar_operacoes_conjuntos():

    # Solicitar elementos dos conjuntos
    a = criar_conjunto("Digite os elementos do conjunto A: ")
    b = criar_conjunto("Digite os elementos do conjunto B: ")

    # Mostrar conjuntos
    print("\nConjunto A:", a)
    print("Conjunto B:", b)

    # União
    uniao = a | b

    # Interseção
    intersecao = a & b

    # Diferença A - B
    dif_ab = a - b

    # Diferença B - A
    dif_ba = b - a

    # Produto cartesiano
    produto = set()

    for i in a:
        for j in b:
            produto.add((i, j))

    # Subconjuntos
    sub_ab = a.issubset(b)
    sub_ba = b.issubset(a)

    # Cardinalidade
    card_a = len(a)
    card_b = len(b)

    # Cardinalidade da união e interseção
    card_uniao = len(uniao)
    card_intersecao = len(intersecao)

    # Resultados
    print("\nUnião A ∪ B:", uniao)
    print("Interseção A ∩ B:", intersecao)
    print("Diferença A − B:", dif_ab)
    print("Diferença B − A:", dif_ba)
    print("Produto Cartesiano:", produto)
    print("A ⊆ B:", sub_ab)
    print("B ⊆ A:", sub_ba)
    print("Cardinalidade A:", card_a)
    print("Cardinalidade B:", card_b)
    print("Cardinalidade da união:", card_uniao)
    print("Cardinalidade da interseção:", card_intersecao)
