"""Camada 1: limpeza."""
import unicodedata
import pandas as pd

COLUNAS = ["pedido_id", "data", "categoria", "cliente_id", "cidade", "quantidade", "preco_unitario", "status"]

def normalizar(texto) -> str:
    base = unicodedata.normalize("NFKD", str(texto).strip().lower())
    return "".join(c for c in base if not unicodedata.combining(c))

def _numero(s: pd.Series) -> pd.Series:
    s = s.astype(str).str.strip()
    br = s.str.contains(",")  # 1.234,56 -> 1234.56
    s = s.mask(br, s.str.replace(".", "", regex=False).str.replace(",", ".", regex=False))
    return pd.to_numeric(s, errors="coerce")

def limpar(bruto: pd.DataFrame) -> pd.DataFrame:
    faltando = set(COLUNAS) - set(bruto.columns)
    if faltando:
        raise ValueError(f"Colunas ausentes: {sorted(faltando)}")
    df = bruto.copy()
    # Dois formatos explícitos: evita trocar dia por mês em silêncio
    iso = pd.to_datetime(df["data"], format="%Y-%m-%d", errors="coerce")
    df["data"] = iso.fillna(pd.to_datetime(df["data"], format="%d/%m/%Y", errors="coerce"))
    df["status"] = df["status"].map(normalizar).replace({"concluida": "concluido", "cancelada": "cancelado"})
    for coluna in ("quantidade", "preco_unitario"):
        df[coluna] = _numero(df[coluna])
    df = df.dropna(subset=COLUNAS).drop_duplicates()
    df["receita"] = df["quantidade"] * df["preco_unitario"]
    return df.reset_index(drop=True)

def salvar(df, caminho="sales_clean.csv"):
    df.to_csv(caminho, sep=";", decimal=",", index=False)

def carregar(caminho="sales_clean.csv"):
    return pd.read_csv(caminho, sep=";", decimal=",", parse_dates=["data"])

if __name__ == "__main__":
    bruto = pd.read_csv("sales.csv", sep=None, engine="python", dtype=str)
    limpo = limpar(bruto)
    salvar(limpo)
    print(f"{len(bruto)} linhas lidas, {len(limpo)} mantidas")
