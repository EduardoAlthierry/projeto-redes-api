import requests

BASE = "http://127.0.0.1:8000"

def show(resp: requests.Response):
    try:
        print(resp.status_code, resp.json())
    except Exception:
        print(resp.status_code, resp.text)

def main():
    while True:
        print("""
1) Health
2) Listar clientes
3) Buscar cliente por ID
4) Cliente mais antigo
5) Inserir cliente
6) Atualizar campo por ID
7) Remover cliente por ID
0) Sair
""")
        op = input("Escolha: ").strip()

        if op == "1":
            show(requests.get(f"{BASE}/health"))

        elif op == "2":
            show(requests.get(f"{BASE}/clientes"))

        elif op == "3":
            cid = input("ID: ").strip()
            show(requests.get(f"{BASE}/clientes/{cid}"))

        elif op == "4":
            show(requests.get(f"{BASE}/clientes/mais-antigo"))

        elif op == "5":
            data = {
                "nome": input("Nome: "),
                "idade": int(input("Idade: ")),
                "tempo_cadastrado": int(input("Tempo cadastrado: ")),
                "username": input("Username: "),
                "senha": input("Senha: "),
            }
            show(requests.post(f"{BASE}/clientes", json=data))

        elif op == "6":
            cid = input("ID: ").strip()
            campo = input("Campo (nome/idade/tempo_cadastrado/username/senha): ").strip()
            valor_raw = input("Valor: ").strip()
            valor = int(valor_raw) if campo in ["idade", "tempo_cadastrado"] else valor_raw
            show(requests.patch(f"{BASE}/clientes/{cid}", json={"campo": campo, "valor": valor}))

        elif op == "7":
            cid = input("ID: ").strip()
            show(requests.delete(f"{BASE}/clientes/{cid}"))

        elif op == "0":
            break
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    main()
