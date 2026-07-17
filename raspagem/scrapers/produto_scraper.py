from core.http_client import get_soup
from parsers.extratores import *

def extrair_dados(url):
    soup = get_soup(url)

    if not soup:
        return None

    conteudo = extrair_conteudo_principal(soup)
    texto = extrair_texto_total(conteudo)

    return {
        "nome": extrair_nome(conteudo, url),  # 🔥 corrigido
        "pontos_fortes": extrair_pontos_fortes(conteudo),
        "caracteristicas": extrair_caracteristicas(conteudo),
        "epoca_cultivo": extrair_epoca(conteudo),
        "tipo_cultivo": extrair_tipo_cultivo(conteudo),
        "ciclo_dias": extrair_ciclo(texto),
        "resistencias": extrair_resistencias(conteudo),
        "tolerancias": extrair_tolerancias(texto),
        "url": url,
    }