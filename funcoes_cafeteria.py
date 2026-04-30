
def calcular_preco_cafe(preco_base, acrescimo):
    preco_final = preco_base + acrescimo
    return preco_final

def calcular_acompanhamento(preco, desconto):
    percent = preco * (desconto/ 100)
    preco_final_desc = preco - percent
    return preco_final_desc 

def resumo_item(nome, valor):
    return nome, valor

def calcular_totais(valor1, valor2, taxa_servico):
    subtotal = valor1 + valor2
    valor_taxa = subtotal / taxa_servico
    total_final = subtotal + valor_taxa
    return subtotal, valor_taxa, total_final

