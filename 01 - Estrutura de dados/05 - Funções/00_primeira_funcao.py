def exibir_mensagem():
    print("Olá mundo!")


def exibir_mensagem_2(nome):
    print(f"Seja bem vindo {nome}!")


def exibir_mensagem_3(nome="Anônimo"):
    print(f"Seja bem vindo {nome}!")


exibir_mensagem() # Olá mundo!
exibir_mensagem_2(nome="Guilherme") # Seja bem vindo Guilherme!
exibir_mensagem_3()# Seja bem vindo Anônimo!
exibir_mensagem_3(nome="Chappie") # Seja bem vindo Chappie!
