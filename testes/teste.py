nome = "Fábio"
salário = 1578
percentual_bônus = 50
bônus = salário * percentual_bônus/100
salário_total = salário + bônus
print(f"Funcionário: {nome}")
print(f"Salário: R${salário:.2f}")
print(f"Bônus: R${bônus:.2f}")
print(f"Salário Total: R${salário_total:.2f}")
