# 1) Solicita ao usuário que digite seu nome
nome = input("Digite seu nome: ")

nome = input("Digite o seu nome: ")

if nome.isdigit():
    print("voce digitou seu nome errado")
    exit()

elif len(nome) == 0:
    print("voce nao digitou nada")
    exit() 

elif nome.isspace()
    print("voce digitou so espaço")
    exit()


# 2) Solicita o salário e converte para float
salario = float(input("Digite seu salário: "))

# 3) Solicita o bônus e converte para float
bonus = float(input("Digite o bônus recebido: "))

# 4) Calcula o valor do bônus final
kpi = 1000 + salario * bonus

# 5) Imprime o cálculo do KPI
print(f"O valor do seu KPI é: {kpi}")

# 6) Imprime a mensagem personalizada
print(f"Olá {nome}, seu salário é R$ {salario:.2f} e seu bônus final é R$ {kpi:.2f}")