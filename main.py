import hashlib


def gerar_hash_sha256(texto: str) -> str:
    return hashlib.sha256(texto.encode("utf-8")).hexdigest()


def cifrar_cesar(texto: str, deslocamento: int) -> str:
    resultado = []
    for char in texto:
        if char.isalpha():
            base = ord("A") if char.isupper() else ord("a")
            nova_posicao = (ord(char) - base + deslocamento) % 26
            resultado.append(chr(base + nova_posicao))
        else:
            resultado.append(char)
    return "".join(resultado)


def decifrar_cesar(texto_cifrado: str, deslocamento: int) -> str:
    return cifrar_cesar(texto_cifrado, -deslocamento)


def main():
    mensagem = input("Digite a mensagem para proteger: ")
    deslocamento = int(input("Digite o deslocamento da Cifra de César (ex: 3): "))

    cifrada = cifrar_cesar(mensagem, deslocamento)
    decifrada = decifrar_cesar(cifrada, deslocamento)
    hash_msg = gerar_hash_sha256(mensagem)

    print("\n--- Resultados ---")
    print("Mensagem original:", mensagem)
    print("Mensagem cifrada (César):", cifrada)
    print("Mensagem decifrada:", decifrada)
    print("Hash SHA-256:", hash_msg)


if __name__ == "__main__":
    main()
