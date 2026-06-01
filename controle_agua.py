from colorama import Fore, Style, init

# Inicializa o Colorama
init()

# Lista com os níveis do reservatório
niveis = [1, 2, 3, 4, 5]

# Função para exibir a situação
def verificar_nivel(nivel):

    if nivel == 1:
        print(Fore.RED + "Nível 1 - Muito baixo (crítico)")

    elif nivel == 2:
        print(Fore.YELLOW + "Nível 2 - Baixo")

    elif nivel == 3:
        print(Fore.GREEN + "Nível 3 - Médio")

    elif nivel == 4:
        print(Fore.CYAN + "Nível 4 - Alto")

    elif nivel == 5:
        print(Fore.BLUE + "Nível 5 - Muito alto (alerta)")

    print(Style.RESET_ALL)

print("=== CONTROLE DE NÍVEIS DE ÁGUA ===\n")

for nivel in niveis:
    verificar_nivel(nivel)