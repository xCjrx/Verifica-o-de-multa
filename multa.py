salario = float(input("Digite o valor do salário: R$ "))
dias_atraso = int(input("Digite o número de dias de atraso: "))
if dias_atraso > 5:
    multa_diaria = 0.02 * salario
    total_multa = multa_diaria * dias_atraso
    print(f"\nMulta aplicada: R$ {total_multa:.2f}")
else:
    print("\nNão há multa, o atraso é de até 5 dias.")
