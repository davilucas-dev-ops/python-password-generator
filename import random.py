import random
import string


def gerar_senhas(tamanho=12):
    caracteres = string.ascii_letters + string.digits + "!@#$%&*"
    senha = "". join(random.choice(caracteres) for _ in range(tamanho))
    return senha
print("=== GERADOR DE SENHA SEGURAS ===")
tamanho_usuario = int(input("quantos caracteres você quer na senha? (Ex: 12): "))


nova_senha = gerar_senhas(tamanho_usuario)
print(f"\nSua senha  gerada é:  {nova_senha}")