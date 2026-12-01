def somar(a, b):
    return a + b

def subtrair(a, b):
    return a - b

def multipilicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        return None
    return a / b

print("==== CALCULADORA ====")
print("1 - somar")
print("2 - subtrair")
print("3 - multiplicar")
print("4 - dividir")

opcao = input("Escolha a operação: ") 
a = float(input("Digite o número: "))
b = float(input("Digite o segundo número:"))

if opcao == "1":
    print(f"Resultado: {somar(a, b)}")
elif opcao == "2":
        print(f"Resultado: {subtrair(a, b)}")
elif opcao == "3":
         print(f"Resultado: {multiplciar(a, b)}")
elif opcao == "4":
     resultado = dividir(a, b)
     if resultado is None:
          print("Erro: divisão por zero!")
    else:
        print(f"Resultado {resultado}") 
else:
print("Opção inválida!")