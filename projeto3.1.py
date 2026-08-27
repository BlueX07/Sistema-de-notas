aprovados = 0
recuperacao = 0
reprovados = 0

quantidade_alunos = int(input("Digite a quantidade de alunos: "))

for i in range(quantidade_alunos):
    print("Aluno", i + 1)
    
    nota1 = float(input("Digite a primeira nota: "))
    nota2 = float(input("Digite a segunda nota: "))
    nota3 = float(input("Digite a terceira nota: "))

    media = (nota1 + nota2 + nota3) / 3
    
    if media >= 7:
        print("Aprovado")
        aprovados += 1
    elif media >= 5:
        print("Recuperação")
        recuperacao += 1
    else:
        print("Reprovado")
        reprovados += 1

print("---Resultado Final---")
print("Aprovados: ", aprovados)
print("Em recuperação: ", recuperacao)
print("Reprovados: ", reprovados)