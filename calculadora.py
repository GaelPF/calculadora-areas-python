# Calculadora de Área

import math

while True:

    menu = """
    ==============================
    CALCULADORA DE ÁREA 📐
    ==============================
    1) Quadrado 🟥
    2) Retângulo █
    3) Triângulo 🔺
    4) Círculo 🔴

    Escolha uma opção: """
    forma = int(input(menu))

    if forma == 1:
        print("\nCerto, a forma escolhida foi o Quadrado 🟥!")

        entrada_lado = input("Digite o valor de um dos lados em cm: ")
        lado = float(entrada_lado.replace(',', '.'))

        area = lado ** 2

        print(f"""
        =========================================
    A área do Quadrado é: {area:.2f}cm² 🟥
        =========================================
    """)

    elif forma == 2:    
        print("\nCerto, a forma escolhida foi o Retângulo █!")

        entrada_b = input("Digite o valor da Base (b) em cm: ")
        base = float(entrada_b.replace(',', '.'))

        entrada_h = input("Digite o valor da Altura (h) em cm: ")
        altura = float(entrada_h.replace(',', '.'))

        area = base * altura

        print(f"""
    =========================================
    A área do Retângulo é: {area:.2f}cm² █
    =========================================
    """)

    elif forma == 3:
        print("\nCerto, a forma escolhida foi o Triângulo 🔺!")
        
        entrada_b = input("Digite o valor da Base (b) em cm: ")
        base = float(entrada_b.replace(',', '.'))

        entrada_h = input("Digite o valor da Altura (h) em cm: ")
        altura = float(entrada_h.replace(',', '.'))

        area = (base * altura) / 2

        print(f"""
    =========================================
    A área do Triângulo é: {area:.2f}cm² 🔺
    =========================================
    """)

    elif forma == 4:
        print("\nCerto, a forma escolhida foi o Círculo 🔴!")

        entrada_d = input("Digite o valor do Diâmetro (d) em cm: ")
        diametro = float(entrada_d.replace(',', '.'))

        raio = diametro / 2

        area = math.pi * (raio ** 2)

        print(f"""
    =========================================
    A área do Círculo é: {area:.2f}cm² 🔴
    =========================================
    """)

    else:
        print("\nEntrada incorreta, por favor digite 1, 2, 3 ou 4!")
      
