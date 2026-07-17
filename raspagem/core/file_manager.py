import json
import csv
import os


def garantir_pasta(nome_arquivo):
    pasta = os.path.dirname(nome_arquivo)
    if pasta:
        os.makedirs(pasta, exist_ok=True)


def salvar_json(dados, nome_arquivo="data/dados.json"):
    if not dados:
        print("❌ Nenhum dado para salvar no JSON")
        return

    garantir_pasta(nome_arquivo)

    with open(nome_arquivo, "w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False, indent=2)

    print(f" JSON salvo em {nome_arquivo}")

def normalizar_dados(dados):
    dados_normalizados = []

    for d in dados:
        novo = {}

        # 🔥 AQUI ESTÃO OS CAMPOS NOVOS INSERIDOS
        novo["grupo"] = d.get("grupo", "")
        novo["cultura"] = d.get("cultura", "")

        # 🔹 campos padronizados
        novo["nome"] = d.get("nome", "")
        novo["categoria"] = d.get("categoria", "")
        novo["ciclo"] = d.get("ciclo_dias", "")
        novo["epoca"] = d.get("epoca_cultivo", "")
        novo["tipo_cultivo"] = d.get("tipo_cultivo", "")

        # 🔹 textos
        novo["pontos_fortes"] = d.get("pontos_fortes", "")
        novo["caracteristicas"] = d.get("caracteristicas", "")

        # 🔹 tolerâncias (lista → texto)
        tolerancias = d.get("tolerancias", [])
        if isinstance(tolerancias, list):
            novo["tolerancias"] = ", ".join(tolerancias)
        else:
            novo["tolerancias"] = tolerancias

        # 🔹 resistências (dict → colunas)
        resist = d.get("resistencias", {})

        novo["res_bl"] = resist.get("BL", "")
        novo["res_mi"] = resist.get("MI", "")
        novo["res_mj"] = resist.get("MJ", "")

        dados_normalizados.append(novo)

    return dados_normalizados

# 🔹 limpa texto (evita sujeira no Excel)
def limpar_texto(valor):
    if isinstance(valor, list):
        return " | ".join(str(v).strip() for v in valor)

    if isinstance(valor, dict):
        return " | ".join(f"{k}:{v}" for k, v in valor.items())

    return str(valor).strip()

# 🔹 salvar CSV ORGANIZADO
def salvar_csv(dados, nome_arquivo="data/dados.csv"):
    if not dados:
        print("❌ Nenhum dado para salvar no CSV")
        return

    os.makedirs("data", exist_ok=True)

    # 🔥 AQUI ESTÃO AS COLUNAS NOVAS PARA O EXCEL
    chaves = [
        "grupo",        
        "cultura",      
        "nome",
        "categoria",
        "ciclo",
        "epoca",
        "tipo_cultivo",
        "tolerancias",
        "pontos_fortes",
        "caracteristicas",
        "res_bl",
        "res_mi",
        "res_mj",
    ]

    with open(nome_arquivo, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=chaves)
        writer.writeheader()

        for d in dados:
            linha = {}

            for chave in chaves:
                valor = d.get(chave, "")

                # limpa valores estranhos
                if str(valor).lower() in ["nan", "none"]:
                    valor = ""

                linha[chave] = valor

            writer.writerow(linha)

    print(f" CSV salvo em {nome_arquivo}")