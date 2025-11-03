def calcularMedia(a, b, c, d, e):
    return (a + b + c + d + e) / 5

def verificar_aprovacao(media):
    if media > 7:
        print("Aprovado!!" + " sua media foi " + str(media))
    elif media <= 7 and media >= 5: 
        print("vocês esta de recuperação" + " sua media foi " + str(media))
    else:
        print("esta reprovado" + " sua media foi " + str(media))


nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))
nota4 = float(input("Digite a quarta nota: "))
nota5 = float(input("Digite a quinta nota: "))

verificar_aprovacao(calcularMedia(nota1, nota2, nota3, nota4, nota5))
