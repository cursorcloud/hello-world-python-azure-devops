import os
import requests

def main():
    print("Hello, World!")
    print("Boa tarde !")
    print("Welcome back")
    print("\nArquivos no diretório atual:")
    for file in os.listdir('.'):
        print(file)

    print("\nTentando criar um Work Item no Azure DevOps...")
    create_azure_devops_work_item()

def create_azure_devops_work_item():
    # **IMPORTANTE**: Substitua esses valores pelos seus dados reais.
    # **CUIDADO**: Não exponha seu Personal Access Token (PAT) publicamente.
    # Considere usar variáveis de ambiente ou um sistema de gerenciamento de segredos.
    organization_url = "https://dev.azure.com/YOUR_ORGANIZATION_URL"  # Ex: https://dev.azure.com/yourorganization
    project_name = "YOUR_PROJECT_NAME"
    personal_access_token = "YOUR_PERSONAL_ACCESS_TOKEN" # Gerado no Azure DevOps

    # Tipo e título do Work Item
    work_item_type = "Bug" # Ou "Task", "User Story", etc.
    work_item_title = "Bug encontrado no script Hello World"
    work_item_description = "Este é um bug de teste criado via API em Python."

    api_version = "7.1" # Verifique a versão mais recente da API do Azure DevOps

    url = f"{organization_url}/{project_name}/_apis/wit/workitems/${work_item_type}?api-version={api_version}"

    headers = {
        "Content-Type": "application/json-patch+json",
        "Authorization": "Basic " + personal_access_token # O PAT precisa ser codificado em base64 se for Basic Auth.
                                                        # Para simplicidade, aqui assumimos que o PAT já está no formato correto para Basic.
                                                        # Em um ambiente real, você faria: base64.b64encode(f":{personal_access_token}".encode()).decode()
    }

    # Estrutura do body para criar o Work Item
    # https://learn.microsoft.com/en-us/rest/api/azure/devops/wit/work-items/create?view=azure-devops-rest-7.1&tabs=HTTP
    body = [
        {
            "op": "add",
            "path": "/fields/System.Title",
            "value": work_item_title
        },
        {
            "op": "add",
            "path": "/fields/System.Description",
            "value": work_item_description
        }
        # Adicione outros campos conforme necessário, por exemplo:
        # {
        #     "op": "add",
        #     "path": "/fields/System.AssignedTo",
        #     "value": "Nome do Usuário <email@exemplo.com>"
        # }
    ]

    try:
        response = requests.post(url, headers=headers, json=body)
        response.raise_for_status() # Lança um erro para status codes HTTP ruins (4xx ou 5xx)

        work_item = response.json()
        print(f"Work Item '{work_item['fields']['System.Title']}' criado com sucesso! ID: {work_item['id']}")
        print(f"URL do Work Item: {work_item['_links']['html']['href']}")

    except requests.exceptions.HTTPError as errh:
        print(f"Erro HTTP: {errh}")
        print(f"Resposta da API: {response.text}")
    except requests.exceptions.ConnectionError as errc:
        print(f"Erro de Conexão: {errc}")
    except requests.exceptions.Timeout as errt:
        print(f"Timeout: {errt}")
    except requests.exceptions.RequestException as err:
        print(f"Ocorreu um erro: {err}")




if __name__ == "__main__":
    main()
