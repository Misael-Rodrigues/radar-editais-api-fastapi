import requests

def buscar_editais(palavra_chave=None, orgao=None, modalidade=None):
    base_url = "https://pncp.gov.br/api/pncp/v1/consulta/v1/contratacoes"
    params = {
        "palavraChave": palavra_chave,
        "orgao": orgao,
        "modalidade": modalidade,
        "pagina": 1,
        "tamanhoPagina": 10
    }

    response = requests.get(base_url, params={k: v for k, v in params.items() if v})
    if response.status_code == 200:
        data = response.json()
        return data.get("content", [])
    else:
        return []
