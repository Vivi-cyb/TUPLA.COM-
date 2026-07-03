#Analise de vendas
#considere a tupla 

vendas=(1500,2300,1800,2900,3200,2100,1700)

maior_venda=max(vendas)  # Encontra a maior venda na tupla
menor_venda=min(vendas)  # Encontra a menor venda na tupla
print(f"Maior venda: {maior_venda}")
print(f"Menor venda: {menor_venda}")
print(f" Média da venda: {sum(vendas)/len(vendas):.2f}")

print(f"Vendas acima da media: {[venda for venda in vendas if venda > 2000]}")  # Imprime as vendas acima de 2000

 #quantidade de vendas acima da meia
print(f"Quantidade de vendas acima da media: {len([venda for venda in vendas if venda > 2000])}")  # Imprime a quantidade de vendas acima de 2000