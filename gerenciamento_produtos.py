import json
import os

ARQUIVO = "produtos.json"


def carregar_produtos():
    if not os.path.exists(ARQUIVO):
        return []
    with open(ARQUIVO, "r") as f:
        return json.load(f)


def salvar_produtos(produtos):
    with open(ARQUIVO, "w") as f:
        json.dump(produtos, f, indent=4)


def cadastrar_produto():
    produtos = carregar_produtos()

    print("\n--- CADASTRAR PRODUTO ---")
    nome = input("Nome do produto: ")
    preco = float(input("Preço: R$ "))
    quantidade = int(input("Quantidade: "))

    produto = {
        "nome": nome,
        "preco": preco,
        "quantidade": quantidade
    }

    produtos.append(produto)
    salvar_produtos(produtos)
    print("✔ Produto cadastrado com sucesso!")


def listar_produtos():
    produtos = carregar_produtos()

    print("\n--- LISTA DE PRODUTOS ---")
    if not produtos:
        print("Nenhum produto encontrado.")
        return

    for i, p in enumerate(produtos, 1):
        print(f"{i}) {p['nome']} - R${p['preco']:.2f} - Estoque: {p['quantidade']}")


def filtrar_por_preco():
    produtos = carregar_produtos()
    valor = float(input("Listar produtos com preço acima de: R$ "))

    filtrados = [p for p in produtos if p["preco"] > valor]

    print("\n--- PRODUTOS FILTRADOS ---")
    if not filtrados:
        print("Nenhum produto encontrado.")
        return

    for p in filtrados:
        print(f"{p['nome']} - R${p['preco']:.2f}")


def atualizar_estoque():
    produtos = carregar_produtos()
    listar_produtos()

    indice = int(input("\nEscolha o número do produto para atualizar: ")) - 1

    if indice < 0 or indice >= len(produtos):
        print("❌ Produto inválido.")
        return

    nova_quantidade = int(input("Nova quantidade em estoque: "))
    produtos[indice]["quantidade"] = nova_quantidade

    salvar_produtos(produtos)
    print("✔ Estoque atualizado!")


def remover_produto():
    produtos = carregar_produtos()
    listar_produtos()

    indice = int(input("\nEscolha o número do produto para remover: ")) - 1

    if indice < 0 or indice >= len(produtos):
        print("❌ Produto inválido.")
        return

    removido = produtos.pop(indice)
    salvar_produtos(produtos)
    print(f"✔ Produto '{removido['nome']}' removido.")


def gerar_relatorio():
    produtos = carregar_produtos()

    print("\n--- RELATÓRIO DE ESTOQUE ---")
    if not produtos:
        print("Nenhum produto para analisar.")
        return

    total_itens = sum(p["quantidade"] for p in produtos)
    total_valor = sum(p["preco"] * p["quantidade"] for p in produtos)
    mais_caro = max(produtos, key=lambda p: p["preco"])
    mais_barato = min(produtos, key=lambda p: p["preco"])

    print(f"Total de itens no estoque: {total_itens}")
    print(f"Valor total do estoque: R${total_valor:.2f}")
    print(f"Produto mais caro: {mais_caro['nome']} (R${mais_caro['preco']:.2f})")
    print(f"Produto mais barato: {mais_barato['nome']} (R${mais_barato['preco']:.2f})")


def menu():
    while True:
        print("""
===== SISTEMA DE PRODUTOS =====
1) Cadastrar produto
2) Listar produtos
3) Filtrar por preço
4) Atualizar estoque
5) Remover produto
6) Gerar relatório
7) Sair
""")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_produto()
        elif opcao == "2":
            listar_produtos()
        elif opcao == "3":
            filtrar_por_preco()
        elif opcao == "4":
            atualizar_estoque()
        elif opcao == "5":
            remover_produto()
        elif opcao == "6":
            gerar_relatorio()
        elif opcao == "7":
            print("Encerrando...")
            break
        else:
            print("Opção inválida.")


menu()
