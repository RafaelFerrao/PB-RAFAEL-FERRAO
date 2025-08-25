from hashlib import sha1

def hashify(text: str) -> str:
    output = sha1(text.encode('utf-8')).hexdigest()
    return output

if __name__ == "__main__":
    print("Seja bem vindo!")
    print("Digite 'sair' para encerrar o programa.")
    print("Digite o texto que deseja hashear:")
    while True:
        user_input = input(">>> ")
        if user_input.lower() == 'sair':
            print("Programa encerrado.")
            break
        else:
            hashed_output = hashify(user_input)
            print(f"Texto hasheado: {hashed_output}")