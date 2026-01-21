import pandas as pd
from pathlib import Path

DB_PATH = Path(__file__).parent / "clientes.csv"

COLUNAS = ["id", "nome", "idade", "tempo_cadastrado", "username", "senha"]


def read_db() -> pd.DataFrame:
    if not DB_PATH.exists():
        return pd.DataFrame(columns=COLUNAS)

    df = pd.read_csv(DB_PATH)

    for col in COLUNAS:
        if col not in df.columns:
            df[col] = None

    return df[COLUNAS]


def write_db(df: pd.DataFrame) -> None:
    df.to_csv(DB_PATH, index=False)


def next_id(df: pd.DataFrame) -> int:
    if df.empty:
        return 1
    return int(df["id"].max()) + 1
