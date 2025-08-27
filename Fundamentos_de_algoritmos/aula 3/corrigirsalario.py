salario = float(input("Digite seu salário mensal: "))
if salario > 1250:
    salarionovo = round(salario*1.1, 2)
    print("Seu salário agora é de R$", salarionovo)
else:
    salarionovo = round(salario*1.15, 2)
    print("Seu salário agora é de R$", salarionovo)