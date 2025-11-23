import string
import random

def gerador_senha(tamanho):
    if tamanho < 4:
        print("A senha deve ter pelo menos 4 caracteres!")
    else:
        senha = [
            random.choice(string.ascii_letters),
            random.choice(string.digits),
            random.choice(string.punctuation)
        ]

        possibilidades = ''.join([string.ascii_letters, string.digits, string.punctuation])
        senha.extend(random.choices(possibilidades, k=tamanho-3))

        random.shuffle(senha)

        return ''.join(senha)

tamanho = int(input("Digite o tamanho da senha: "))
print(gerador_senha(tamanho))