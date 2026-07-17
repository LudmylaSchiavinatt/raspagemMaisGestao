import re

def extrair_conteudo_principal(soup):
    conteudo = soup.find("div", class_="conteudo-produto")
    return conteudo if conteudo else soup

def extrair_texto_total(conteudo):
    return conteudo.get_text(" ", strip=True).lower()

# 🔥 nome pelo URL (100% confiável)
def extrair_nome(conteudo, url):
    nome = url.split("/")[-1]
    return nome.replace("-", " ").title()

def extrair_pontos_fortes(conteudo):
    secoes = conteudo.find_all("div", class_="destaque")
    for secao in secoes:
        titulo = secao.find("h3")
        if titulo and "pontos" in titulo.get_text().lower():
            itens = secao.find_all("li")
            return " ".join(i.get_text(strip=True) for i in itens)
    return ""

def extrair_caracteristicas(conteudo):
    bloco = conteudo.find("div", class_="caracteristicas")
    if not bloco:
        return ""
    itens = bloco.find_all("li")
    return " ".join(i.get_text(strip=True) for i in itens)

def extrair_epoca(conteudo):
    bloco = conteudo.find("div", class_="epoca-cultivo")
    if not bloco:
        return ""
    p = bloco.find("p")
    return p.get_text(strip=True) if p else ""

def extrair_tipo_cultivo(conteudo):
    bloco = conteudo.find("div", class_="tipo-cultivo")
    if not bloco:
        return ""
    p = bloco.find("p")
    return p.get_text(strip=True) if p else ""

def extrair_ciclo(texto):
    match = re.search(r'ciclo[^0-9]*(\d+)\s*(?:a|-)\s*(\d+)', texto)
    if match:
        return (int(match.group(1)) + int(match.group(2))) // 2
    match = re.search(r'ciclo[^0-9]*(\d+)', texto)
    if match:
        return int(match.group(1))
    return None

# 🔥 As funções novas genéricas que adicionamos:
def extrair_resistencias(conteudo):
    resistencias = {}
    bloco = conteudo.find("div", class_="resistencias")
    if not bloco:
        return resistencias

    boxes = bloco.find_all("div", class_="boxResistencia")
    for box in boxes:
        texto = box.get_text(" ", strip=True)
        if not texto:
            continue

        partes = texto.split(" ", 1)
        if len(partes) > 0:
            sigla = partes[0].strip().upper()
            valor = partes[1].strip() if len(partes) > 1 else "presente"
            resistencias[sigla] = valor
    return resistencias

def extrair_tolerancias(texto):
    tolerancias = []
    palavras_chave = [
        "calor", "frio", "pendoamento", "tip burn", "chuva", 
        "rachadura", "transporte", "doenças de solo", "umidade",
        "queimadura por sol", "talo oco"
    ]

    for palavra in palavras_chave:
        if palavra in texto.lower():
            tolerancias.append(palavra)
    return tolerancias