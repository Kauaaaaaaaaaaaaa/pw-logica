def novo_sal(sal1):
    return sal1 * 0.15


sal1 = float(input("Digite o seu sálario atual: "))

print(f"\nSálario novo com aumento de 15% é {novo_sal(sal1) + sal1:.2f}")