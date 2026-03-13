# Lista que guarda os produtos
produtos: list[dict[str, object]] = []


def adicionar_produto(descricao: str, quantidade: int, valor: float) -> None:
    existe: bool = False

    for item in produtos:
        if item["descricao"] == descricao:
            existe = True
            break

    if existe:       print("Esse produto já está cadastrado.")
    else:
        produto: dict[str, object] = {
            "descricao": descricao,
            "quantidade": quantidade,
            "valor": valor
        }

        produtos.append(produto)
        print("Produto cadastrado no inventário.")


def consultar_estoque(descricao: str) -> dict[str, object] | None:
    for item in produtos:
        if item["descricao"] == descricao:
            print("Produto encontrado.")
            return item

    print("Nenhum produto com essa descrição.")
    return None


def atualizar_preco(descricao: str, novo_valor: float) -> bool:
    for item in produtos:
        if item["descricao"] == descricao:
            item["valor"] = novo_valor
            print("Preço do produto atualizado.")
            return True

    print("Produto não localizado.")
    return False


# Testando o sistema
adicionar_produto("Cadeira", 15, 120.0)
adicionar_produto("Mesa", 8, 350.0)

print(consultar_estoque("Cadeira"))

atualizar_preco("Cadeira", 150.0)

print(consultar_estoque("Cadeira"))