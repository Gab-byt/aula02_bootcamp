import math
import date

# #### Inteiros (`int`)

# 1. Escreva um programa que soma dois números inteiros inseridos pelo usuário.
valor1 = int(input("Digite um número inteiro:"))
valor2 = int(input("Digite um número inteiro:"))

print(valor1 + valor2)

# 2. Crie um programa que receba um número do usuário e calcule o resto da divisão desse número por 5.
valorRecebido = int(input("Digite um número:"))
print(valorRecebido % 5)

# 3. Desenvolva um programa que multiplique dois números fornecidos pelo usuário e mostre o resultado.
valor1 = int(input("Digite um número recebido:"))
valor2 = int(input("Digite outro valor:"))

print(valor1 * valor2)

# 4. Faça um programa que peça dois números inteiros e imprima a divisão inteira do primeiro pelo segundo.
numero1 = int(input("Digite um número recebido:"))
numero2 = int(input("Digite um outro número:"))

print(numero1 // numero2)

# 5. Escreva um programa que calcule o quadrado de um número fornecido pelo usuário.
numero1 = int(input("Digite um número recebido:"))
print(numero1 ** 2)

# #### Números de Ponto Flutuante (`float`)

# 6. Escreva um programa que receba dois números flutuantes e realize sua adição.
valor1 = float(input("Digite o primeiro número: "))
valor2 = float(input("Digite o segundo número:"))

print(valor1 + valor2)

# 7. Crie um programa que calcule a média de dois números flutuantes fornecidos pelo usuário.
valor1 = float(input("Digite o primeiro número: "))
valor2 = float(input("Digite o segundo número: "))

print((valor1 + valor2) / 2)

# 8. Desenvolva um programa que calcule a potência de um número (base e expoente fornecidos pelo usuário).
valor1 = float(input("Digite o primeiro número: "))
valor2 = float(input("Digite o segundo número: "))

print(valor1 ** valor2)

# 9. Faça um programa que converta a temperatura de Celsius para Fahrenheit.
celsius = float(input("Digite o primeiro número: "))
fahrenheit = 9 * celsius / 5 + 32
print(fahrenheit)
 
# 10. Escreva um programa que calcule a área de um círculo, recebendo o raio como entrada.

raio = float(input("Digite a área do círculo: "))
print(math.pi * raio * raio)

# #### Strings (`str`)

# 11. Escreva um programa que receba uma string do usuário e a converta para maiúsculas.
usuario1 = str(input("Digite um frase: "))
print(usuario1.upper())

# 12. Crie um programa que receba o nome completo do usuário e imprima o nome com todas as letras minúsculas.
usuario1 = str(input("Digite um o seu nome completo: "))
print(usuario1.lower())

# 13. Desenvolva um programa que peça ao usuário para inserir uma frase e, em seguida, imprima esta frase sem espaços em branco no início e no final.
usuario1 = str(input("Digite uma frase: "))
print(usuario1.strip())

# 14. Faça um programa que peça ao usuário para digitar uma data no formato "dd/mm/aaaa" e, em seguida, imprima o dia, o mês e o ano separadamente.
usuario1 = str(input("Digite uma data no formato (dd/mm/aaaa): "))
partes = (usuario1.split("/"))

print(partes[0])
print(partes[1])
print(partes[2])
# 15. Escreva um programa que concatene duas strings fornecidas pelo usuário.
usuario1 = str(input("Digite alguma coisa: "))
usuario2 = str(input("Digite outra coisa: "))

print(usuario1 + " " + usuario2) 
# #### Booleanos (`bool`)

# 16. Escreva um programa que avalie duas expressões booleanas inseridas pelo usuário e retorne o resultado da operação AND entre elas.
resposta1 = input("Avalie essa expressão: (True/false): ")
valor1 = resposta1 == "True"

resposta2 = input("Avalie a outra expressão: (True/false): ")
valor2 = resposta2 == "True"

print(resposta1 and resposta2)

# 17. Crie um programa que receba dois valores booleanos do usuário e retorne o resultado da operação OR.
resposta1 = input("avalie essa expressão: (True/false)")
valor1 = resposta1 == "True"

resposta2 = input("Avalie essa outra expressão: (True/false)")
valor2 = resposta2 == "True"

print(valor1 or valor2)

# 18. Desenvolva um programa que peça ao usuário para inserir um valor booleano e, em seguida, inverta esse valor.
resposta1 = input("insira um valor booleano (True/false) ")
valor1 = resposta1 == "True"

print(not valor1)

# 19. Faça um programa que compare se dois números fornecidos pelo usuário são iguais.
numero1 = float(input("Compare esse primeiro valor: "))

numero2 = float(input("Compare esse segundo valor: "))

print(numero1 == numero2)

# 20. Escreva um programa que verifique se dois números fornecidos pelo usuário são diferentes.
numero1 = float(input("Compare esse primeiro valor: "))

numero2 = float(input("Compare esse segundo valor: "))

print(numero1 != numero2)

# #### try-except e if

# 21: Conversor de Temperatura
# 22: Verificador de Palíndromo
# 23: Calculadora Simples
# 24: Classificador de Números
# 25: Conversão de Tipo com Validação    