tarefas = []
sair = False

while not sair:
    # [span_6](start_span)Requisito 3: Mostrar número de tarefas no menu[span_6](end_span)
    print(f"\n=== TASK MANAGER ({len(tarefas)} tarefas) ===")
    print("1-Criar 2-Listar 3-Deletar 4-Sair")
    
    opcao = input("Opção: ")

    if opcao == "1":
        nome = input("Nome: ")
        if nome.strip():
            tarefas.append(nome)
            print("✔ Criada!")

    elif opcao == "2":
        for i, t in enumerate(tarefas, 1):
            print(f"{i}. {t}")

    elif opcao == "3":
        # [span_7](start_span)Requisito 2: Adicionar confirmação antes de deletar[span_7](end_span)
        try:
            indice = input("Qual deletar? ")
            idx = int(indice) - 1
            if 0 <= idx < len(tarefas):
                confirma = input(f"Tem certeza que deseja deletar? (s/n): ")
                if confirma.lower() == 's':
                    tarefas.pop(idx)
                    print("✔ Deletada!")
        except ValueError:
            print("X Digite um número válido")

    elif opcao == "4":
        confirmacao = input("Tem certeza que deseja sair? (s/n): ")
        if confirmacao.lower() == "s":
            sair = True
            print("Até logo!")

