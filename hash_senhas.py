import hashlib
import os


def gerar_hash_com_salt(senha: str, salt: str | None = None) -> tuple[str, str]:
    if salt is None:
        salt = os.urandom(16).hex()
    combinacao = f"{salt}:{senha}".encode("utf-8")
    hash_gerado = hashlib.sha256(combinacao).hexdigest()
    return salt, hash_gerado


def verificar_senha(senha_digitada: str, salt: str, hash_armazenado: str) -> bool:
    _, hash_calculado = gerar_hash_com_salt(senha_digitada, salt)
    return hash_calculado == hash_armazenado


def verificar_integridade(mensagem_original: str, mensagem_recebida: str) -> bool:
    hash_original = hashlib.sha256(mensagem_original.encode("utf-8")).hexdigest()
    hash_recebido = hashlib.sha256(mensagem_recebida.encode("utf-8")).hexdigest()
    return hash_original == hash_recebido


def main():
    senha_cadastro = input("Cadastre uma senha de teste: ")
    salt, hash_salvo = gerar_hash_com_salt(senha_cadastro)

    print("\n--- Armazenamento Seguro ---")
    print("Salt gerado:", salt)
    print("Hash armazenado:", hash_salvo)

    tentativa = input("\nDigite a senha para validar o login: ")
    if verificar_senha(tentativa, salt, hash_salvo):
        print("Acesso permitido: o hash corresponde.")
    else:
        print("Acesso negado: o hash não corresponde.")

    msg_a = input("\nMensagem original para teste de integridade: ")
    msg_b = input("Mensagem após transmissão/leitura: ")
    if verificar_integridade(msg_a, msg_b):
        print("Integridade preservada: hashes idênticos.")
    else:
        print("Alerta de alteração: os hashes são diferentes.")


if __name__ == "__main__":
    main()
