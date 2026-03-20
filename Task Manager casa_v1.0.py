peças = []
while True:
    print("\n=== Gerenciamento de Estoque da Oficina ===")
    print("A - Adicionar peça de automovel")
    print("L - Listar peças em estoque")
    print("B - Buscar por peça em estoque")
    print("S - Sair")

    op = input("\nEscolha uma opção:")
    if op not in ["A", "L", "B", "S"]:
        print("❌ Opção inválida! Digite A, L, B ou S")
    if op == "A":
        nome = input("Nome da peça, modelo e ano do carro: ")
        if nome.strip():
            peças.append(nome)
            print(f"✅ Estoque de '{nome}' criado com sucesso!")
        else:
            print("❌ Nome da peça não pode ser vazio!")
    elif op == "L":
        if len(peças) == 0:
            print("Nenhuma peça registrado ainda")
        else:
            print("\n Peças no estoque:")
            for i, peça in enumerate(peças, 1):
                print(f"  {i}. {peça}")
    elif op == "B":
        palavra = input("Buscar por:")
        encontradas = [t for t in peças if palavra.lower() in t.lower()]
    elif op == "S":
        print("Obrigado, volte sempre!")
        break