salario = float(input("Quanto você ganha por hora?: "))
horas = int(input("Quantas horas você trabalha mensalmente?: "))
sal_bruto = salario * horas
imposto_de_renda = sal_bruto*0.11
inss = sal_bruto*0.08
sind = sal_bruto*0.05
sal_liquid = sal_bruto - (imposto_de_renda+inss+sind)
print(f"{"Salário bruto:":30s} R$ {sal_bruto:>8.2f}")
print(f"{"Imposto de Renda (11%):":30s} R$ {imposto_de_renda:>8.2f}")
print(f"{"INSS (8%):":30s} R$ {inss:>8.2f}")
print(f"{"Contribuição Sindical (5%):":30s} R$ {sind:>8.2f}")
print(f"{"Seu salário líquido é de ":30s} R$ {sal_liquid:>8.2f}")