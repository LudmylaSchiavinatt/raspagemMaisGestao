from core.http_client import get_soup
import time

BASE = "https://www.sakata.com.br"


CATALOGO = {
    "brassicas": ["brocolis", "couve-chinesa", "couve-flor", "couve-manteiga", "repolho"],
    "bulbos-e-raizes": ["beterraba", "cebola", "cenoura"],
    "folhosas": ["alface", "chicoria", "almeirao", "cebolinha", "coentro", "espinafre", "rabanete", "rucula", "salsa"],
    "solanaceas": ["berinjela", "pimentao", "tomate"],
    "cucurbitaceas": ["abobora", "abobrinha", "pepino", "melancia", "melao"],
    "outros": ["ervilha", "feijao-vagem", "quiabo"]
}

def coletar_links():
    todos_os_links = []

    for grupo, culturas in CATALOGO.items():
        for cultura in culturas:
       
            url_cultura = f"{BASE}/hortalicas/{grupo}/{cultura}"
            soup = get_soup(url_cultura)
            
            if not soup:
                print(f"❌ Página não encontrada ou erro: {cultura}")
                continue

            container = soup.find("div", class_="container-hortalicas")
            if not container:
                continue

            categorias = container.find_all("h2")

            for categoria in categorias:
                nome_categoria = categoria.get_text(strip=True).lower().replace(" ", "-")
                bloco = categoria.find_next("div", class_="cols-base")
                
                if not bloco:
                    continue

                produtos = bloco.find_all("a")

                for p in produtos:
                    href = p.get("href")
                    if href:
                     
                        todos_os_links.append({
                            "grupo": grupo.title().replace("-", " "),
                            "cultura": cultura.title().replace("-", " "),
                            "categoria": nome_categoria,
                            "url": BASE + "/" + href.lstrip("/")
                        })
            
        
            time.sleep(1)

    return todos_os_links