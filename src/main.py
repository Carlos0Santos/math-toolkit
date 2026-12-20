
from conjuntos import executar_operacoes_conjuntos
from teoria_numeros import executar_operacoes_numeros
from aritmetica_modular import executar_aritmetica_modular


def main():

    while True:

        print("\n===== MATH TOOLKIT =====")
        print("1 - Operações com conjuntos")
        print("2 - MDC, MMC, DIV e MOD")
        print("3 - Aritmética Modular e Inverso Multiplicativo")
        print("4 - Sair")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            executar_operacoes_conjuntos()

        elif opcao == "2":
            executar_operacoes_numeros()

        elif opcao == "3":
            executar_aritmetica_modular()

        elif opcao == "4":
            print("==== Encerrando o Math Toolkit ====")
            break

        else:
            print("Opção inválida. Digite uma opção de 1 a 4.")


if __name__ == "__main__":
    main()
