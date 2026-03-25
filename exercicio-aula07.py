#implemente um programa que receba a idade a de um nadador e mostre a sua categoria usando as regras a seguir:

idade= int(input("informe a idade"))
if (idade >= 5) and (idade <= 7):
    print("infantil")
elif (idade >= 8) and (idade <= 10):
    print("juvenil")
elif (idade >= 11) and (idade <= 15):
    print("adolescente")
elif (idade >= 16) and (idade <= 30):
    print("adulto")
elif (idade> 30):
    print("senior")
else:
    print("menor de idade")
