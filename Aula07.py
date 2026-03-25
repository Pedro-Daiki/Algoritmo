#Exemplo 01

# comando= "sair"
# match comando:
#     case"novo":
#         print("Novo documento")
#     case"salvar":
#         print("Documento salvo")
#     case "editar":
#         print("Editar documento")
#     case _: #default, como se fosse o else do if
#         print("opção inválida")

#Exemplo 02

# dia= "segunda"

# match dia:
#     case "segunda" | "Terça" | "Quarta" | "Quinta" | "Sexta":
#         print("tem aula")
#     case "sabado" | "Domingo":
#         print("sem aula")
#     case _:
#         print("Informe um dia valido")

numero= 7
match numero:
    case n if n < 100:
        print("Numero negativo")
    case n if n %  7 == 0:
        print(f"{n} é um numero par positivo")
    case n:
        print(f"{n} é um numero impar positivo")