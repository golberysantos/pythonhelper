import pandas as pd
import pytest
from data_prep import limpar, salvar, carregar

def linha(**mudancas):
    base = {"pedido_id": "1", "data": "2025-03-05", "categoria": "Moda", "cliente_id": "a",
            "cidade": "Manaus", "quantidade": "2", "preco_unitario": "10.50", "status": "concluido"}
    return {**base, **mudancas}

def test_padroniza_status_antes_de_remover_duplicata():
    df = limpar(pd.DataFrame([linha(status="Concluído "), linha()]))
    assert len(df) == 1
    assert df.loc[0, "receita"] == 21.0

def test_data_brasileira_nao_inverte_dia_e_mes():
    df = limpar(pd.DataFrame([linha(data="05/03/2025")]))
    assert df.loc[0, "data"] == pd.Timestamp(2025, 3, 5)

def test_descarta_data_invalida():
    assert limpar(pd.DataFrame([linha(data="2025-02-30")])).empty

def test_falha_quando_falta_coluna():
    with pytest.raises(ValueError, match="status"):
        limpar(pd.DataFrame([linha()]).drop(columns="status"))

def test_base_real_sobrevive_a_ida_e_volta(tmp_path):
    df = limpar(pd.read_csv("sales.csv", dtype=str))
    salvar(df, tmp_path / "limpo.csv")
    volta = carregar(tmp_path / "limpo.csv")
    assert len(volta) == 500
    assert volta["receita"].sum() == pytest.approx(df["receita"].sum())
