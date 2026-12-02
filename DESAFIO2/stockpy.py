"""StockPy - controle de estoque e vendas para uma loja de informática.

Os dados ficam em listas durante a execução do programa. Cada venda é guardada
no histórico, e os relatórios são calculados a partir desses registros.
"""

from decimal import Decimal, InvalidOperation


PERIODOS = ["Manhã", "Tarde", "Noite", "Madrugada"]
ZERO = Decimal("0")


# --------------------------- Leitura e apresentação ------------------------

def ler_texto(mensagem):
    """Lê um texto obrigatório e devolve o conteúdo sem espaços externos."""
    while True:
        texto = input(mensagem).strip()
        if texto:
            return texto
        print("Este campo não pode ficar vazio.")


def ler_inteiro(mensagem, minimo=None):
    """Lê um número inteiro, repetindo a pergunta quando a entrada é inválida."""
    while True:
        try:
            numero = int(input(mensagem))
        except ValueError:
            print("Valor inválido. Digite um número inteiro.")
            continue

        if minimo is not None and numero < minimo:
            print(f"Informe um número maior ou igual a {minimo}.")
            continue
        return numero


def ler_preco(mensagem):
    """Lê um preço positivo; aceita vírgula ou ponto como separador decimal."""
    while True:
        texto = input(mensagem).strip().replace(",", ".")
        try:
            preco = Decimal(texto)
        except InvalidOperation:
            print("Preço inválido. Exemplo: 89,90.")
            continue

        if preco.is_finite() and preco > ZERO:
            return preco
        print("O preço deve ser maior que zero.")


def formatar_moeda(valor):
    """Formata um valor com duas casas decimais no padrão brasileiro."""
    return "R$ " + format(valor, ".2f").replace(".", ",")


def confirmar(mensagem):
    """Retorna True para sim e False para não, solicitando resposta válida."""
    while True:
        resposta = input(mensagem + " (s/n): ").strip().casefold()
        if resposta in ("s", "sim"):
            return True
        if resposta in ("n", "não", "nao"):
            return False
        print("Responda com s ou n.")


def exibir_menu():
    """Apresenta as operações da versão final do StockPy."""
    print("\n========== STOCKPY | MENU PRINCIPAL ==========")
    print("1 - Cadastrar produto")
    print("2 - Listar produtos")
    print("3 - Consultar produto")
    print("4 - Registrar entrada no estoque")
    print("5 - Registrar venda")
    print("6 - Consultar produtos com estoque baixo")
    print("7 - Consultar resumo de vendas")
    print("8 - Alterar cadastro de produto")
    print("9 - Excluir produto")
    print("10 - Visualizar matriz de vendas")
    print("11 - Consultar análise estatística")
    print("12 - Consultar ranking de produtos")
    print("13 - Realizar busca recursiva")
    print("14 - Calcular valor do estoque por recursão")
    print("15 - Gerar relatório consolidado")
    print("0 - Encerrar aplicação")


# ------------------------------- Produtos ----------------------------------

def buscar_produto(lista_produtos, codigo):
    """Localiza um código sem diferenciar maiúsculas de minúsculas."""
    codigo_procurado = codigo.casefold()
    for produto in lista_produtos:
        if produto["codigo"].casefold() == codigo_procurado:
            return produto
    return None


def verificar_estoque(produto):
    """Devolve a situação do estoque de acordo com o limite cadastrado."""
    if produto["estoque"] == 0:
        return "Sem estoque"
    if produto["estoque"] <= produto["minimo"]:
        return "Estoque baixo"
    return "Estoque adequado"


def cadastrar_produto(lista_produtos):
    """Valida e inclui um novo produto na lista recebida."""
    codigo = ler_texto("Código do produto: ")
    if buscar_produto(lista_produtos, codigo) is not None:
        print("Já existe um produto com esse código.")
        return

    novo_produto = {
        "codigo": codigo,
        "nome": ler_texto("Nome do produto: "),
        "categoria": ler_texto("Categoria: "),
        "preco": ler_preco("Preço unitário: R$ "),
        "estoque": ler_inteiro("Quantidade inicial em estoque: ", 0),
        "minimo": ler_inteiro("Quantidade mínima desejada: ", 0),
        "unidades_vendidas": 0,
    }
    lista_produtos.append(novo_produto)
    print("Produto cadastrado com sucesso.")


def exibir_dados_produto(produto):
    """Mostra todos os dados cadastrais e comerciais de um produto."""
    print(f"Código: {produto['codigo']}")
    print(f"Nome: {produto['nome']}")
    print(f"Categoria: {produto['categoria']}")
    print(f"Preço unitário: {formatar_moeda(produto['preco'])}")
    print(f"Quantidade disponível: {produto['estoque']}")
    print(f"Quantidade mínima: {produto['minimo']}")
    print(f"Situação: {verificar_estoque(produto)}")
    print(f"Unidades vendidas: {produto['unidades_vendidas']}")


def listar_produtos(lista_produtos):
    """Exibe todos os produtos cadastrados."""
    if not lista_produtos:
        print("Ainda não há produtos cadastrados.")
        return

    print("\n--- PRODUTOS CADASTRADOS ---")
    for produto in lista_produtos:
        exibir_dados_produto(produto)
        print("-" * 40)


def consultar_produto(lista_produtos):
    """Busca um produto pelo código e apresenta seus dados."""
    codigo = ler_texto("Código do produto: ")
    produto = buscar_produto(lista_produtos, codigo)
    if produto is None:
        print("Produto não encontrado.")
        return

    print("\n--- CONSULTA DE PRODUTO ---")
    exibir_dados_produto(produto)


def registrar_entrada(lista_produtos):
    """Adiciona ao estoque uma quantidade positiva de um produto existente."""
    codigo = ler_texto("Código do produto: ")
    produto = buscar_produto(lista_produtos, codigo)
    if produto is None:
        print("Produto não encontrado.")
        return

    quantidade = ler_inteiro("Quantidade recebida: ", 1)
    saldo_anterior = produto["estoque"]
    produto["estoque"] += quantidade

    print("Entrada registrada.")
    print(f"Quantidade anterior: {saldo_anterior}")
    print(f"Quantidade adicionada: {quantidade}")
    print(f"Novo saldo: {produto['estoque']}")


def listar_estoque_baixo(lista_produtos):
    """Lista produtos cujo saldo está no limite mínimo ou abaixo dele."""
    em_alerta = [
        produto for produto in lista_produtos
        if produto["estoque"] <= produto["minimo"]
    ]
    if not em_alerta:
        print("Não existem produtos em situação de alerta.")
        return

    print("\n--- PRODUTOS COM ESTOQUE BAIXO ---")
    for produto in em_alerta:
        print(
            f"{produto['codigo']} - {produto['nome']} | "
            f"Atual: {produto['estoque']} | Mínimo: {produto['minimo']} | "
            f"{verificar_estoque(produto)}"
        )


def alterar_produto(lista_produtos):
    """Altera dados permitidos sem modificar código ou saldo atual."""
    codigo = ler_texto("Código do produto que deseja alterar: ")
    produto = buscar_produto(lista_produtos, codigo)
    if produto is None:
        print("Produto não encontrado.")
        return

    while True:
        print("\n--- ALTERAR PRODUTO ---")
        print("1 - Nome")
        print("2 - Categoria")
        print("3 - Preço unitário")
        print("4 - Estoque mínimo")
        print("0 - Finalizar alterações")
        opcao = ler_inteiro("Qual informação deseja alterar? ")

        match opcao:
            case 1:
                produto["nome"] = ler_texto("Novo nome: ")
                print("Nome atualizado.")
            case 2:
                produto["categoria"] = ler_texto("Nova categoria: ")
                print("Categoria atualizada.")
            case 3:
                produto["preco"] = ler_preco("Novo preço unitário: R$ ")
                print("Preço atualizado.")
            case 4:
                produto["minimo"] = ler_inteiro("Novo estoque mínimo: ", 0)
                print("Estoque mínimo atualizado.")
            case 0:
                break
            case _:
                print("Opção inválida.")

    print("O código não pode ser alterado; o estoque muda por entrada ou venda.")


def excluir_produto(lista_produtos, lista_vendas):
    """Exclui com confirmação somente produtos sem histórico de vendas."""
    codigo = ler_texto("Código do produto que deseja excluir: ")
    produto = buscar_produto(lista_produtos, codigo)
    if produto is None:
        print("Produto não encontrado.")
        return

    possui_historico = any(
        venda["codigo"].casefold() == produto["codigo"].casefold()
        for venda in lista_vendas
    )
    if possui_historico:
        print("O produto não pode ser excluído porque possui histórico de vendas.")
        return

    if confirmar(f"Confirma a exclusão de '{produto['nome']}'?"):
        lista_produtos.remove(produto)
        print("Produto excluído.")
    else:
        print("Exclusão cancelada.")


# -------------------------------- Vendas -----------------------------------

def escolher_periodo():
    """Mostra os quatro períodos e devolve o índice escolhido pelo usuário."""
    print("Período da venda:")
    for indice, periodo in enumerate(PERIODOS, start=1):
        print(f"{indice} - {periodo}")

    escolha = ler_inteiro("Escolha o período: ", 1)
    while escolha > len(PERIODOS):
        print("Opção de período inválida.")
        escolha = ler_inteiro("Escolha um período de 1 a 4: ", 1)
    return escolha - 1


def registrar_venda(lista_produtos, lista_vendas):
    """Registra uma venda unitária, atualiza o saldo e guarda o período."""
    codigo = ler_texto("Código do produto: ")
    produto = buscar_produto(lista_produtos, codigo)
    if produto is None:
        print("Produto não encontrado.")
        return

    quantidade = ler_inteiro("Quantidade a vender: ", 1)
    if quantidade > produto["estoque"]:
        print("Venda não realizada: quantidade maior que o estoque disponível.")
        return

    periodo = escolher_periodo()
    valor_total = produto["preco"] * quantidade
    venda = {
        "codigo": produto["codigo"],
        # A categoria fica registrada para manter o histórico de vendas correto.
        "categoria": produto["categoria"],
        "quantidade": quantidade,
        "preco_unitario": produto["preco"],
        "valor_total": valor_total,
        "periodo": periodo,
    }
    lista_vendas.append(venda)
    produto["estoque"] -= quantidade
    produto["unidades_vendidas"] += quantidade

    print("\n========== VENDA REALIZADA ==========")
    print(f"Produto: {produto['nome']}")
    print(f"Período: {PERIODOS[periodo]}")
    print(f"Quantidade: {quantidade}")
    print(f"Preço unitário: {formatar_moeda(venda['preco_unitario'])}")
    print(f"Valor total: {formatar_moeda(valor_total)}")
    print(f"Estoque restante: {produto['estoque']}")


def calcular_faturamento(lista_vendas):
    """Soma os valores de todas as operações registradas."""
    return sum((venda["valor_total"] for venda in lista_vendas), ZERO)


def calcular_unidades_vendidas(lista_vendas):
    """Soma a quantidade de unidades comercializadas."""
    return sum(venda["quantidade"] for venda in lista_vendas)


def calcular_ticket_medio(lista_vendas):
    """Retorna o valor médio por venda, ou None se ainda não houver vendas."""
    if not lista_vendas:
        return None
    return calcular_faturamento(lista_vendas) / len(lista_vendas)


def resumo_vendas(lista_produtos, lista_vendas):
    """Apresenta os indicadores gerais pedidos na primeira etapa."""
    alertas = sum(
        1 for produto in lista_produtos
        if produto["estoque"] <= produto["minimo"]
    )
    ticket = calcular_ticket_medio(lista_vendas)

    print("\n--- RESUMO DE VENDAS ---")
    print(f"Total de produtos: {len(lista_produtos)}")
    print(f"Total de vendas: {len(lista_vendas)}")
    print(f"Unidades vendidas: {calcular_unidades_vendidas(lista_vendas)}")
    print(f"Faturamento: {formatar_moeda(calcular_faturamento(lista_vendas))}")
    if ticket is None:
        print("Ticket médio: nenhuma venda foi realizada.")
    else:
        print(f"Ticket médio: {formatar_moeda(ticket)}")
    print(f"Produtos em alerta: {alertas}")


def unidades_vendidas_produto(lista_vendas, codigo):
    """Calcula quantas unidades de um código aparecem no histórico."""
    codigo_procurado = codigo.casefold()
    return sum(
        venda["quantidade"] for venda in lista_vendas
        if venda["codigo"].casefold() == codigo_procurado
    )


def faturamento_produto(lista_vendas, codigo):
    """Calcula o faturamento histórico de um produto."""
    codigo_procurado = codigo.casefold()
    return sum(
        (venda["valor_total"] for venda in lista_vendas
         if venda["codigo"].casefold() == codigo_procurado),
        ZERO,
    )


# -------------------------- Matriz e recursividade -------------------------

def construir_matriz_vendas(lista_produtos, lista_vendas):
    """Monta uma matriz produto x período a partir do histórico de vendas."""
    matriz = [[0] * len(PERIODOS) for _ in lista_produtos]
    linha_por_codigo = {
        produto["codigo"].casefold(): indice
        for indice, produto in enumerate(lista_produtos)
    }

    for venda in lista_vendas:
        codigo = venda["codigo"].casefold()
        indice_linha = linha_por_codigo.get(codigo)
        periodo = venda["periodo"]
        if indice_linha is not None and periodo is not None:
            if 0 <= periodo < len(PERIODOS):
                matriz[indice_linha][periodo] += venda["quantidade"]
    return matriz


def exibir_matriz_vendas(lista_produtos, lista_vendas):
    """Imprime unidades vendidas por produto e por período comercial."""
    if not lista_produtos:
        print("Cadastre produtos para visualizar a matriz de vendas.")
        return

    matriz = construir_matriz_vendas(lista_produtos, lista_vendas)
    totais_periodos = [0] * len(PERIODOS)

    print("\n--- MATRIZ DE VENDAS ---")
    print("Produto".ljust(25), end="")
    for periodo in PERIODOS:
        print(f"{periodo:>13}", end="")
    print(f"{'Total':>10}")

    for indice, produto in enumerate(lista_produtos):
        identificacao = f"{produto['nome'][:18]} ({produto['codigo']})"
        print(identificacao.ljust(25), end="")
        total_produto = 0
        for indice_periodo, quantidade in enumerate(matriz[indice]):
            print(f"{quantidade:>13}", end="")
            total_produto += quantidade
            totais_periodos[indice_periodo] += quantidade
        print(f"{total_produto:>10}")

    print("Total por período".ljust(25), end="")
    for total in totais_periodos:
        print(f"{total:>13}", end="")
    print()


def buscar_produto_recursivo(lista_produtos, codigo, indice_busca):
    """Busca um produto por recursão, sem usar laços nesta função."""
    if indice_busca >= len(lista_produtos):
        return None

    produto = lista_produtos[indice_busca]
    if produto["codigo"].casefold() == codigo.casefold():
        return produto
    return buscar_produto_recursivo(lista_produtos, codigo, indice_busca + 1)


def calcular_valor_estoque_recursivo(lista_produtos, indice):
    """Soma recursivamente preço atual vezes quantidade disponível."""
    if indice >= len(lista_produtos):
        return ZERO

    produto = lista_produtos[indice]
    valor_atual = produto["preco"] * produto["estoque"]
    return valor_atual + calcular_valor_estoque_recursivo(lista_produtos, indice + 1)


def realizar_busca_recursiva(lista_produtos):
    """Compara a pesquisa convencional com a implementação recursiva."""
    codigo = ler_texto("Código do produto: ")
    produto_direto = buscar_produto(lista_produtos, codigo)
    produto_recursivo = buscar_produto_recursivo(lista_produtos, codigo, 0)

    if produto_direto is None:
        print("Produto não encontrado pelas duas buscas.")
        return

    print(f"Busca convencional: {produto_direto['codigo']} - {produto_direto['nome']}")
    print(f"Busca recursiva: {produto_recursivo['codigo']} - {produto_recursivo['nome']}")
    if produto_direto is produto_recursivo:
        print("As duas buscas retornaram o mesmo produto.")


# ------------------------ Análises e relatórios ---------------------------

def gerar_ranking_produtos(lista_produtos, lista_vendas):
    """Mostra produtos vendidos em ordem de quantidade e nome."""
    ranking = []
    for produto in lista_produtos:
        quantidade = unidades_vendidas_produto(lista_vendas, produto["codigo"])
        if quantidade > 0:
            receita = faturamento_produto(lista_vendas, produto["codigo"])
            ranking.append((produto, quantidade, receita))

    ranking.sort(key=lambda item: (-item[1], item[0]["nome"].casefold()))
    if not ranking:
        print("Ainda não há produtos vendidos para montar o ranking.")
        return

    print("\n--- RANKING DE PRODUTOS MAIS VENDIDOS ---")
    for posicao, (produto, quantidade, receita) in enumerate(ranking, start=1):
        print(
            f"{posicao}. {produto['codigo']} - {produto['nome']} | "
            f"Categoria: {produto['categoria']} | Unidades: {quantidade} | "
            f"Faturamento: {formatar_moeda(receita)}"
        )


def analisar_vendas(lista_produtos, lista_vendas):
    """Exibe estatísticas de operações, produtos e estoque disponível."""
    faturamento = calcular_faturamento(lista_vendas)
    unidades = calcular_unidades_vendidas(lista_vendas)
    ticket = calcular_ticket_medio(lista_vendas)
    valor_estoque = calcular_valor_estoque_recursivo(lista_produtos, 0)

    print("\n--- ANÁLISE ESTATÍSTICA DE VENDAS ---")
    print(f"Faturamento total: {formatar_moeda(faturamento)}")
    print(f"Total de unidades vendidas: {unidades}")
    if ticket is None:
        print("Ticket médio: nenhuma venda foi realizada.")
    else:
        print(f"Ticket médio: {formatar_moeda(ticket)}")

    produtos_com_venda = [
        (produto, unidades_vendidas_produto(lista_vendas, produto["codigo"]))
        for produto in lista_produtos
    ]
    produtos_com_venda = [item for item in produtos_com_venda if item[1] > 0]
    produtos_com_venda.sort(key=lambda item: (-item[1], item[0]["nome"].casefold()))

    if produtos_com_venda:
        mais_vendido = produtos_com_venda[0]
        menos_vendido = min(
            produtos_com_venda,
            key=lambda item: (item[1], item[0]["nome"].casefold()),
        )
        print(f"Produto mais vendido: {mais_vendido[0]['nome']} ({mais_vendido[1]} unidades)")
        print(
            f"Produto menos vendido com vendas: {menos_vendido[0]['nome']} "
            f"({menos_vendido[1]} unidades)"
        )
    else:
        print("Produto mais vendido: ainda não há vendas.")
        print("Produto menos vendido com vendas: ainda não há vendas.")

    if lista_vendas:
        maior_venda = max(lista_vendas, key=lambda venda: venda["valor_total"])
        menor_venda = min(lista_vendas, key=lambda venda: venda["valor_total"])
        produto_maior = buscar_produto(lista_produtos, maior_venda["codigo"])
        produto_menor = buscar_produto(lista_produtos, menor_venda["codigo"])
        nome_maior = produto_maior["nome"] if produto_maior else maior_venda["codigo"]
        nome_menor = produto_menor["nome"] if produto_menor else menor_venda["codigo"]
        print(
            f"Maior venda: {formatar_moeda(maior_venda['valor_total'])} "
            f"({nome_maior}, {maior_venda['quantidade']} unidade(s))"
        )
        print(
            f"Menor venda: {formatar_moeda(menor_venda['valor_total'])} "
            f"({nome_menor}, {menor_venda['quantidade']} unidade(s))"
        )
    else:
        print("Maior venda: nenhuma venda registrada.")
        print("Menor venda: nenhuma venda registrada.")

    print(f"Valor estimado do estoque: {formatar_moeda(valor_estoque)}")


def gerar_relatorio_consolidado(lista_produtos, lista_vendas):
    """Combina os totais de estoque, vendas, categorias e períodos."""
    categorias_cadastradas = {
        produto["categoria"].casefold() for produto in lista_produtos
    }
    unidades_disponiveis = sum(produto["estoque"] for produto in lista_produtos)
    produtos_em_alerta = sum(
        1 for produto in lista_produtos
        if produto["estoque"] <= produto["minimo"]
    )
    valor_estoque = calcular_valor_estoque_recursivo(lista_produtos, 0)
    ticket = calcular_ticket_medio(lista_vendas)

    receita_por_produto = [
        (produto, faturamento_produto(lista_vendas, produto["codigo"]))
        for produto in lista_produtos
    ]
    produtos_vendidos = [
        (produto, unidades_vendidas_produto(lista_vendas, produto["codigo"]))
        for produto in lista_produtos
    ]
    produtos_vendidos = [item for item in produtos_vendidos if item[1] > 0]
    produtos_vendidos.sort(key=lambda item: (-item[1], item[0]["nome"].casefold()))
    receita_por_produto.sort(key=lambda item: (-item[1], item[0]["nome"].casefold()))

    # O registro da venda preserva a categoria usada naquele momento.
    faturamento_por_categoria = {}
    nome_categoria = {}
    for venda in lista_vendas:
        chave = venda["categoria"].casefold()
        if chave not in faturamento_por_categoria:
            faturamento_por_categoria[chave] = ZERO
            nome_categoria[chave] = venda["categoria"]
        faturamento_por_categoria[chave] += venda["valor_total"]

    matriz = construir_matriz_vendas(lista_produtos, lista_vendas)
    totais_periodos = [
        sum(linha[indice] for linha in matriz)
        for indice in range(len(PERIODOS))
    ]

    print("\n--- RELATÓRIO GERENCIAL CONSOLIDADO ---")
    print(f"Produtos cadastrados: {len(lista_produtos)}")
    print(f"Categorias existentes: {len(categorias_cadastradas)}")
    print(f"Unidades disponíveis: {unidades_disponiveis}")
    print(f"Unidades vendidas: {calcular_unidades_vendidas(lista_vendas)}")
    print(f"Operações de venda: {len(lista_vendas)}")
    print(f"Faturamento acumulado: {formatar_moeda(calcular_faturamento(lista_vendas))}")
    if ticket is None:
        print("Ticket médio: nenhuma venda foi realizada.")
    else:
        print(f"Ticket médio: {formatar_moeda(ticket)}")
    print(f"Valor estimado do estoque atual: {formatar_moeda(valor_estoque)}")

    if produtos_vendidos:
        print(f"Produto mais vendido: {produtos_vendidos[0][0]['nome']}")
    else:
        print("Produto mais vendido: sem vendas registradas.")

    if receita_por_produto and receita_por_produto[0][1] > ZERO:
        produto_lider = receita_por_produto[0]
        print(
            f"Produto com maior faturamento: {produto_lider[0]['nome']} "
            f"({formatar_moeda(produto_lider[1])})"
        )
    else:
        print("Produto com maior faturamento: sem vendas registradas.")

    if faturamento_por_categoria:
        categoria_lider = min(
            faturamento_por_categoria,
            key=lambda chave: (-faturamento_por_categoria[chave], nome_categoria[chave].casefold()),
        )
        print(
            f"Categoria com maior faturamento: {nome_categoria[categoria_lider]} "
            f"({formatar_moeda(faturamento_por_categoria[categoria_lider])})"
        )
    else:
        print("Categoria com maior faturamento: sem vendas registradas.")

    print(f"Produtos em situação de estoque baixo: {produtos_em_alerta}")
    maior_total_periodo = max(totais_periodos, default=0)
    if maior_total_periodo > 0:
        indice_periodo = max(
            range(len(PERIODOS)),
            key=lambda indice: (totais_periodos[indice], -indice),
        )
        print(
            f"Período com mais unidades vendidas: {PERIODOS[indice_periodo]} "
            f"({totais_periodos[indice_periodo]} unidades)"
        )
    elif calcular_unidades_vendidas(lista_vendas) > 0:
        print("Período com mais unidades vendidas: há vendas sem período registrado.")
    else:
        print("Período com mais unidades vendidas: sem vendas registradas.")


# ------------------------------- Aplicação ---------------------------------

def main():
    """Controla o ciclo do menu e mantém os dados durante a execução."""
    produtos = []
    vendas = []

    while True:
        exibir_menu()
        opcao = ler_inteiro("Informe a opção desejada: ")

        match opcao:
            case 1:
                cadastrar_produto(produtos)
            case 2:
                listar_produtos(produtos)
            case 3:
                consultar_produto(produtos)
            case 4:
                registrar_entrada(produtos)
            case 5:
                registrar_venda(produtos, vendas)
            case 6:
                listar_estoque_baixo(produtos)
            case 7:
                resumo_vendas(produtos, vendas)
            case 8:
                alterar_produto(produtos)
            case 9:
                excluir_produto(produtos, vendas)
            case 10:
                exibir_matriz_vendas(produtos, vendas)
            case 11:
                analisar_vendas(produtos, vendas)
            case 12:
                gerar_ranking_produtos(produtos, vendas)
            case 13:
                realizar_busca_recursiva(produtos)
            case 14:
                valor = calcular_valor_estoque_recursivo(produtos, 0)
                print(f"Valor calculado recursivamente: {formatar_moeda(valor)}")
            case 15:
                gerar_relatorio_consolidado(produtos, vendas)
            case 0:
                print("Aplicação encerrada.")
                break
            case _:
                print("Opção inválida. Escolha uma opção do menu.")


if __name__ == "__main__":
    main()
