# Ficha de Identificação
# Aluno: Samuel Mendes da Costa Filho
# Matrícula: 20241115109
# Curso: Engenharia de Software (5° semestre) - Centro Universitário Ateneu
# LinkedIn: www.linkedin.com/in/samuel-cardoso-026487149
# GitHub: https://github.com/ScriptDev/Cantina.git

def exibir_estoque(lista_produtos):
    print("\n--- ESTOQUE ATUAL ---")
    for p in lista_produtos:
        print(f"Produto: {p['nome']} | Preço: R$ {p['preco']:.2f} | Estoque: {p['quantidade']}")
    print("----------------------\n")

def buscar_produto(lista_produtos, nome_busca):
    for p in lista_produtos:
        if p['nome'].lower() == nome_busca.lower():
            return p
    return None

produtos = []

print("CADASTRO DE PRODUTOS")
while len(produtos) < 5:
    print(f"Cadastrando produto {len(produtos) + 1} de 5")
    nome = input("Nome do produto: ")
    preco = float(input("Preço: "))
    quantidade = int(input("Quantidade em estoque: "))
    
    produto = {
        "nome": nome,
        "preco": preco,
        "quantidade": quantidade
    }
    produtos.append(produto)

exibir_estoque(produtos)

compra_nome = input("Informe o nome do produto que deseja comprar: ")
produto_encontrado = buscar_produto(produtos, compra_nome)

if produto_encontrado:
    quantidade_compra = int(input(f"Quantas unidades de {produto_encontrado['nome']}? "))
    
    if quantidade_compra <= produto_encontrado['quantidade']:
        valor_total = produto_encontrado['preco'] * quantidade_compra
        
        if valor_total >= 50.0:
            desconto = valor_total * 0.10
            valor_final = valor_total - desconto
            print(f"Valor original: R$ {valor_total:.2f}")
            print(f"Desconto aplicado (10%): R$ {desconto:.2f}")
        else:
            valor_final = valor_total
            
        produto_encontrado['quantidade'] -= quantidade_compra
        
        print(f"Total a pagar: R$ {valor_final:.2f}")
        print("Venda realizada com sucesso!")
        
        exibir_estoque(produtos)
    else:
        print("Erro: Estoque insuficiente.")
else:
    print("Erro: Produto não encontrado.")