import funcoes_cafeteria

nome_cafe = input("Digite o nome do café: ")
preco_cafe_base = float(input("Digite o preço base do cafe: "))
acrescimo_cafe = float(input("Digite o valor do acrescimo: "))
nome_acompanhamento = input("Digite o nome do acompanhamento: ")
preco_acompanhamento = float(input("Digite o valor do acompanhamento: "))
desc_acomp = float(input("Digite o valor do desconto(%): "))
taxa_servico = float(input("Digite o valor da taxa(%): "))


valores_finais = [funcoes_cafeteria.calcular_preco_cafe(preco_cafe_base, acrescimo_cafe), funcoes_cafeteria.calcular_acompanhamento(preco_acompanhamento, desc_acomp)]
resumo_item = [funcoes_cafeteria.resumo_item(nome_cafe, preco_cafe_base), funcoes_cafeteria.resumo_item(nome_acompanhamento, preco_acompanhamento)]
resumo_final = [funcoes_cafeteria.calcular_totais(valores_finais[0], valores_finais[1], taxa_servico)]

print(f"Segue os resumos: \n{resumo_item[0]}, \n{resumo_item[1]}\n\tSubtotal:\n{valores_finais[0]}\n{valores_finais[1]}\n{taxa_servico}\n\t{resumo_final}")