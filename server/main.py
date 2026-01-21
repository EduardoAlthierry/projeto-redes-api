from fastapi import FastAPI, HTTPException
from db import read_db, write_db, next_id
from models import ClienteCreate, ClienteUpdateField

app = FastAPI(title="API Clientes - Projeto Redes")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/clientes")
def listar_clientes():
    df = read_db()
    return df.to_dict(orient="records")


@app.get("/clientes/{cliente_id}")
def obter_cliente(cliente_id: int):
    df = read_db()
    cliente = df[df["id"] == cliente_id]

    if cliente.empty:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")

    return cliente.iloc[0].to_dict()


@app.get("/clientes/mais-antigo")
def cliente_mais_antigo():
    df = read_db()

    if df.empty:
        raise HTTPException(status_code=404, detail="Nenhum cliente cadastrado")

    cliente = df.sort_values("tempo_cadastrado", ascending=False).iloc[0]
    return cliente.to_dict()


@app.post("/clientes", status_code=201)
def inserir_cliente(cliente: ClienteCreate):
    df = read_db()

    novo = {
        "id": next_id(df),
        "nome": cliente.nome,
        "idade": cliente.idade,
        "tempo_cadastrado": cliente.tempo_cadastrado,
        "username": cliente.username,
        "senha": cliente.senha,
    }

    df = df._append(novo, ignore_index=True)
    write_db(df)

    return novo


@app.patch("/clientes/{cliente_id}")
def atualizar_cliente(cliente_id: int, patch: ClienteUpdateField):
    df = read_db()
    idx = df.index[df["id"] == cliente_id]

    if len(idx) == 0:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")

    if patch.campo in ["idade", "tempo_cadastrado"] and not isinstance(patch.valor, int):
        raise HTTPException(status_code=400, detail="Valor inválido para campo numérico")

    df.loc[idx[0], patch.campo] = patch.valor
    write_db(df)

    return {"mensagem": "Cliente atualizado"}


@app.delete("/clientes/{cliente_id}")
def remover_cliente(cliente_id: int):
    df = read_db()
    novo_df = df[df["id"] != cliente_id]

    if len(novo_df) == len(df):
        raise HTTPException(status_code=404, detail="Cliente não encontrado")

    write_db(novo_df)
    return {"mensagem": "Cliente removido"}
