from scrapers.produto_scraper import extrair_dados 
from core.file_manager import salvar_json, salvar_csv, normalizar_dados
from core.coletar_links import coletar_links
import time  # 🔥 ADICIONE ISTO AQUI

def main():
    resultados = []

    print(" Coletando links do catálogo completo...")
    links = coletar_links()

    if not links:
        print(" Nenhum link encontrado")
        return

    print(f" {len(links)} links encontrados no total\n")

    for item in links:
        print(f"Acessando: [{item['grupo'].upper()} -> {item['cultura']}] {item['url']}")

        try:
            dados = extrair_dados(item["url"])

            if dados:
                dados["grupo"] = item["grupo"]
                dados["cultura"] = item["cultura"]
                dados["categoria"] = item["categoria"]
                
                resultados.append(dados)
                
            # 🔥 ADICIONE ESTA PAUSA DE 2 SEGUNDOS PARA NÃO SER BLOQUEADO
            time.sleep(2)

        except Exception as e:
            print(f"❌ Erro ao processar {item['url']}: {e}")

    if not resultados:
        print("❌ Nenhum dado coletado")
        return


    dados_tratados = normalizar_dados(resultados)


    salvar_json(resultados, "data/catalogo.json")
    salvar_csv(dados_tratados, "data/catalogo.csv")

    print("\n Catálogo completo salvo com sucesso!")
    print(" JSON: data/catalogo.json")
    print(" CSV: data/catalogo.csv")

if __name__ == "__main__":
    main()