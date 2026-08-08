from datetime import datetime
import csv
from collections import deque
from datetime import datetime
import csv
from collections import deque

# ================================
# SISTEMA MODULAR DE ESTOQUE
# ================================

# Dicionário principal do estoque
estoque = {
    "camisa": {"quantidade": 10, "categoria": "roupas", "preco": 49.90},
    "calça": {"quantidade": 5, "categoria": "roupas", "preco": 89.90},
    "tenis": {"quantidade": 0, "categoria": "calcados", "preco": 199.90},
    "bone": {"quantidade": 3, "categoria": "acessorios", "preco": 39.90}
}
# Histórico de vendas
vendas = {}

historico_vendas = []

ultimas_vendas = deque(maxlen=5)

# ================================
# FUNÇÕES DE ESTOQUE
# ================================

def verificar_estoque(produto):
    produto = produto.lower()

    if produto in estoque:
        print(f"Produto: {produto}")
        print(f"Quantidade em estoque: {estoque[produto]}")
    else:
        print("Produto não encontrado.")


def vender_produto(produto, quantidade):
    produto = produto.lower()

    if produto in estoque:

        if estoque[produto]["quantidade"] >= quantidade:

            estoque[produto]["quantidade"] -= quantidade

            # registra venda
            if produto in vendas:
                vendas[produto] += quantidade
            else:
                vendas[produto] = quantidade
            # registra histórico
            data_venda = datetime.now().strftime("%Y-%m-%d")
            categoria = estoque[produto]["categoria"]
            preco = estoque[produto]["preco"]
            valor_total = preco * quantidade

            historico_vendas.append({
            "data": data_venda,
            "produto": produto,
            "categoria": categoria,
            "quantidade": quantidade,
            "preco_unitario": preco,
            "valor_total": valor_total
                })

            ultimas_vendas.append({
                "data": data_venda,
                "produto": produto,
                "quantidade": quantidade
            })

            salvar_venda_csv(
                data_venda,
                produto,
                quantidade
            )

            print(f"Venda realizada com sucesso!")
            print(f"{quantidade} unidade(s) de '{produto}' vendida(s).")

        else:
            print("Estoque insuficiente.")

    else:
        print("Produto não encontrado.")


def repor_estoque(produto, quantidade=0):
    produto = produto.lower()

    if produto in estoque:
        estoque[produto] += quantidade
    else:
        estoque[produto] = quantidade

    print(f"Estoque atualizado para '{produto}'.")


# ================================
# FUNÇÕES DE MÉTRICAS
# ================================

def total_produtos():
        total = 0

        for produto in estoque:
            total += estoque[produto]["quantidade"]

        return total

def produtos_em_falta():
    faltando = []

    for produto, dados in estoque.items():
        if dados["quantidade"] == 0:
            faltando.append(produto)

    return faltando

def produto_maior_estoque():
    return max(estoque, key=lambda produto: estoque[produto]["quantidade"])


def media_estoque():
    return total_produtos() / len(estoque)


def produto_mais_vendido():
    if len(vendas) == 0:
        return "Nenhuma venda registrada"

    return max(vendas, key=vendas.get)

def salvar_venda_csv(data, produto, quantidade):

    with open("dados_vendas.csv", "a", newline="", encoding="utf-8") as arquivo:

        escritor = csv.writer(arquivo)

        escritor.writerow([
            data,
            produto,
            quantidade
        ])

# ================================
# RELATÓRIO GERAL
# ================================
def faturamento_total():

    total = 0

    for venda in historico_vendas:
        total += venda["valor_total"]

    return total

def quantidade_total_vendida():

    total = 0

    for venda in historico_vendas:
        total += venda["quantidade"]

    return total

def mostrar_historico():

    print("\n===== HISTÓRICO DE VENDAS =====")

    if len(historico_vendas) == 0:
        print("Nenhuma venda registrada.")

    else:
        for venda in historico_vendas:
            print(venda)

    print("===============================\n")

def ticket_medio():

    if len(historico_vendas) == 0:
        return 0

    return faturamento_total() / len(historico_vendas)

def mostrar_ultimas_vendas():

    print("\n===== ÚLTIMAS 5 VENDAS =====")

    if len(ultimas_vendas) == 0:
        print("Nenhuma venda recente registrada.")

    else:
        for venda in ultimas_vendas:
            print(
                f"Data: {venda['data']} | "
                f"Produto: {venda['produto']} | "
                f"Quantidade: {venda['quantidade']}"
            )

    print("============================\n")

def vendas_por_dia():

        resultado = {}

        for venda in historico_vendas:
            data = venda["data"]
            valor = venda["valor_total"]

            if data in resultado:
                resultado[data] += valor
            else:
                resultado[data] = valor

        return resultado

def gerar_grafico_faturamento():

    dados = vendas_por_dia()

    datas = list(dados.keys())
    valores = list(dados.values())

    plt.figure(figsize=(8, 5))

    plt.plot(datas, valores, marker="o")

    plt.title("Faturamento por Dia")
    plt.xlabel("Data")
    plt.ylabel("Faturamento (R$)")

    plt.grid(True)

    plt.savefig("grafico_faturamento_por_dia.png")

    plt.show()

def mostrar_relatorio():
    print("\n========== RELATÓRIO ==========")

    print(f"Total de itens no estoque: {total_produtos()}")

    print(f"Faturamento total: R$ {faturamento_total():.2f}")

    print(f"Quantidade total vendida: {quantidade_total_vendida()}")

    print(f"Ticket médio: R$ {ticket_medio():.2f}")

    print(f"Produtos em falta: {produtos_em_falta()}")

    print(f"Produto com maior estoque: {produto_maior_estoque()}")

    print(f"Média de estoque: {media_estoque():.2f}")

    print(f"Produto mais vendido: {produto_mais_vendido()}")

    print("Faturamento por dia:")

    for data, valor in vendas_por_dia().items():
        print(f"{data}: R$ {valor:.2f}")

    print("================================\n")


# ================================
# MENU PRINCIPAL
# ================================

while True:

    print("====== SISTEMA DE ESTOQUE ======")
    print("1 - Verificar estoque")
    print("2 - Vender produto")
    print("3 - Repor estoque")
    print("4 - Ver relatório")
    print("5 - Histórico de vendas")
    print("6 - Últimas vendas")
    print("7 - Gerar gráfico de faturamento")
    print("8 - Sair")

    opcao = input("Escolha uma opção: ")

    # VERIFICAR ESTOQUE
    if opcao == "1":

        produto = input("Digite o produto: ")
        verificar_estoque(produto)

    # VENDER PRODUTO
    elif opcao == "2":

        produto = input("Digite o produto: ")
        quantidade = int(input("Digite a quantidade: "))

        vender_produto(produto, quantidade)

    # REPOR ESTOQUE
    elif opcao == "3":

        produto = input("Digite o produto: ")
        quantidade = int(input("Digite a quantidade para reposição: "))

        repor_estoque(produto, quantidade)

    # MOSTRAR RELATÓRIO
    elif opcao == "4":

        mostrar_relatorio()

    # HISTÓRICO DE VENDAS
    elif opcao == "5":

        mostrar_historico()

    # ULTIMAS VENDAS
    elif opcao == "6":
        mostrar_ultimas_vendas()

    # GRAFICO FATURAMENTO
    elif opcao == "7":
        gerar_grafico_faturamento()

    # SAIR
    elif opcao == "8":

        print("Sistema encerrado.")
        break

    else:
        print("Opção inválida.")
