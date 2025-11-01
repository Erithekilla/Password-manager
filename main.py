def ver():
    with open("password.txt", "r") as f:
        for line in f:
            print(line.rstrip())

def add():
    user = input("Digite o nome/email: ")
    pwd = input("Digite sua senha: ")
    with open("password.txt", "a") as f:
        f.write(user + " | " + pwd + "\n")

while True:
    sunlight = input("O que quer fazer, ver suas senhas ou adicionar? (ver, add) q para sair: ").lower()

    if sunlight == "q":
        break

    if sunlight == "ver":
        ver()
    elif sunlight == "add":
        add()
    else:
        print("Inválido, tente novamente (q para sair).")
        continue