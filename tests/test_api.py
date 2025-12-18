"""Script para testar as rotas da API FastAPI XPE."""
import requests
from typing import Any

BASE_URL = "http://localhost:8000/api/v1"

# Cores para output
class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    END = '\033[0m'


def print_success(message: str):
    """Imprime mensagem de sucesso."""
    print(f"{Colors.GREEN}✓ {message}{Colors.END}")


def print_error(message: str):
    """Imprime mensagem de erro."""
    print(f"{Colors.RED}✗ {message}{Colors.END}")


def print_info(message: str):
    """Imprime mensagem informativa."""
    print(f"{Colors.BLUE}ℹ {message}{Colors.END}")


def print_section(title: str):
    """Imprime título de seção."""
    print(f"\n{Colors.YELLOW}{'=' * 60}")
    print(f"  {title}")
    print(f"{'=' * 60}{Colors.END}")


def test_endpoint(method: str, endpoint: str, data: dict[str, Any] | None = None, 
                  expected_status: int = 200) -> dict[str, Any] | None:
    """Testa um endpoint da API."""
    url = f"{BASE_URL}{endpoint}"
    
    try:
        if method == "GET":
            response = requests.get(url)
        elif method == "POST":
            response = requests.post(url, json=data)
        elif method == "PUT":
            response = requests.put(url, json=data)
        elif method == "DELETE":
            response = requests.delete(url)
        else:
            print_error(f"Método {method} não suportado")
            return None
        
        if response.status_code == expected_status:
            print_success(f"{method} {endpoint} - Status: {response.status_code}")
            return response.json() if response.text else None
        else:
            print_error(f"{method} {endpoint} - Status: {response.status_code} (esperado: {expected_status})")
            if response.text:
                print(f"   Resposta: {response.text[:200]}")
            return None
            
    except Exception as e:
        print_error(f"{method} {endpoint} - Erro: {str(e)}")
        return None


def test_clientes():
    """Testa todos os endpoints de clientes."""
    print_section("TESTES DE CLIENTES")
    
    # 1. Contagem inicial
    print_info("1. Testando contagem de clientes...")
    test_endpoint("GET", "/clientes/count")
    
    # 2. Criar cliente
    print_info("2. Criando novo cliente...")
    cliente_data = {
        "nome": "João Silva",
        "email": "joao.silva@example.com",
        "telefone": "(11) 99999-9999",
        "cpf": "123.456.789-00",
        "endereco": "Rua Exemplo, 123"
    }
    cliente = test_endpoint("POST", "/clientes", cliente_data, 201)
    cliente_id = cliente["id"] if cliente else None
    
    # 3. Listar clientes (paginado)
    print_info("3. Listando clientes com paginação...")
    test_endpoint("GET", "/clientes?skip=0&limit=10")
    
    # 4. Listar todos os clientes
    print_info("4. Listando todos os clientes...")
    test_endpoint("GET", "/clientes/all")
    
    # 5. Buscar cliente por ID
    if cliente_id:
        print_info(f"5. Buscando cliente por ID ({cliente_id})...")
        test_endpoint("GET", f"/clientes/{cliente_id}")
    
    # 6. Buscar cliente por nome
    print_info("6. Buscando cliente por nome...")
    test_endpoint("GET", "/clientes/search/name?nome=João")
    
    # 7. Atualizar cliente
    if cliente_id:
        print_info(f"7. Atualizando cliente {cliente_id}...")
        update_data = {
            "telefone": "(11) 98888-8888"
        }
        test_endpoint("PUT", f"/clientes/{cliente_id}", update_data)
    
    # 8. Contagem final
    print_info("8. Verificando contagem final...")
    test_endpoint("GET", "/clientes/count")
    
    # 9. Deletar cliente
    if cliente_id:
        print_info(f"9. Deletando cliente {cliente_id}...")
        test_endpoint("DELETE", f"/clientes/{cliente_id}", expected_status=204)


def test_produtos():
    """Testa todos os endpoints de produtos."""
    print_section("TESTES DE PRODUTOS")
    
    # 1. Contagem inicial
    print_info("1. Testando contagem de produtos...")
    test_endpoint("GET", "/produtos/count")
    
    # 2. Criar produto
    print_info("2. Criando novo produto...")
    produto_data = {
        "nome": "Notebook Dell",
        "descricao": "Notebook Dell Inspiron 15",
        "preco": 3500.00,
        "estoque": 10,
        "sku": "DELL-INSP-15-001"
    }
    produto = test_endpoint("POST", "/produtos", produto_data, 201)
    produto_id = produto["id"] if produto else None
    
    # 3. Listar produtos (paginado)
    print_info("3. Listando produtos com paginação...")
    test_endpoint("GET", "/produtos?skip=0&limit=10")
    
    # 4. Listar todos os produtos
    print_info("4. Listando todos os produtos...")
    test_endpoint("GET", "/produtos/all")
    
    # 5. Buscar produto por ID
    if produto_id:
        print_info(f"5. Buscando produto por ID ({produto_id})...")
        test_endpoint("GET", f"/produtos/{produto_id}")
    
    # 6. Buscar produto por nome
    print_info("6. Buscando produto por nome...")
    test_endpoint("GET", "/produtos/search/name?nome=Dell")
    
    # 7. Atualizar produto
    if produto_id:
        print_info(f"7. Atualizando produto {produto_id}...")
        update_data = {
            "preco": 3200.00,
            "estoque": 8
        }
        test_endpoint("PUT", f"/produtos/{produto_id}", update_data)
    
    # 8. Contagem final
    print_info("8. Verificando contagem final...")
    test_endpoint("GET", "/produtos/count")
    
    # 9. Deletar produto
    if produto_id:
        print_info(f"9. Deletando produto {produto_id}...")
        test_endpoint("DELETE", f"/produtos/{produto_id}", expected_status=204)


def test_pedidos():
    """Testa todos os endpoints de pedidos."""
    print_section("TESTES DE PEDIDOS")
    
    # Setup: criar cliente e produto para o pedido
    print_info("Setup: Criando cliente e produto para os testes...")
    
    cliente_data = {
        "nome": "Maria Santos",
        "email": "maria.santos@example.com",
        "telefone": "(11) 97777-7777",
        "cpf": "987.654.321-00",
        "endereco": "Av. Teste, 456"
    }
    cliente = test_endpoint("POST", "/clientes", cliente_data, 201)
    cliente_id = cliente["id"] if cliente else None
    
    produto_data = {
        "nome": "Mouse Logitech",
        "descricao": "Mouse sem fio",
        "preco": 150.00,
        "estoque": 50,
        "sku": "LOGI-MOUSE-001"
    }
    produto = test_endpoint("POST", "/produtos", produto_data, 201)
    produto_id = produto["id"] if produto else None
    
    if not cliente_id or not produto_id:
        print_error("Não foi possível criar cliente ou produto para teste de pedidos")
        return
    
    # 1. Contagem inicial
    print_info("1. Testando contagem de pedidos...")
    test_endpoint("GET", "/pedidos/count")
    
    # 2. Criar pedido
    print_info("2. Criando novo pedido...")
    pedido_data = {
        "cliente_id": cliente_id,
        "produto_id": produto_id,
        "quantidade": 2
    }
    pedido = test_endpoint("POST", "/pedidos", pedido_data, 201)
    pedido_id = pedido["id"] if pedido else None
    
    # 3. Listar pedidos (paginado)
    print_info("3. Listando pedidos com paginação...")
    test_endpoint("GET", "/pedidos?skip=0&limit=10")
    
    # 4. Listar todos os pedidos
    print_info("4. Listando todos os pedidos...")
    test_endpoint("GET", "/pedidos/all")
    
    # 5. Buscar pedido por ID
    if pedido_id:
        print_info(f"5. Buscando pedido por ID ({pedido_id})...")
        test_endpoint("GET", f"/pedidos/{pedido_id}")
    
    # 6. Buscar pedidos por cliente
    print_info(f"6. Buscando pedidos do cliente {cliente_id}...")
    test_endpoint("GET", f"/pedidos/search/cliente/{cliente_id}")
    
    # 7. Buscar pedidos por status
    print_info("7. Buscando pedidos por status (pendente)...")
    test_endpoint("GET", "/pedidos/search/status/pendente")
    
    # 8. Atualizar pedido
    if pedido_id:
        print_info(f"8. Atualizando pedido {pedido_id}...")
        update_data = {
            "status": "confirmado"
        }
        test_endpoint("PUT", f"/pedidos/{pedido_id}", update_data)
    
    # 9. Contagem final
    print_info("9. Verificando contagem final...")
    test_endpoint("GET", "/pedidos/count")
    
    # Cleanup: deletar pedido, produto e cliente
    print_info("Cleanup: Removendo dados de teste...")
    if pedido_id:
        test_endpoint("DELETE", f"/pedidos/{pedido_id}", expected_status=204)
    if produto_id:
        test_endpoint("DELETE", f"/produtos/{produto_id}", expected_status=204)
    if cliente_id:
        test_endpoint("DELETE", f"/clientes/{cliente_id}", expected_status=204)


def main():
    """Executa todos os testes."""
    print(f"\n{Colors.YELLOW}╔{'═' * 58}╗")
    print(f"║  🚀 TESTADOR DE API - FASTAPI XPE                       ║")
    print(f"║  Base URL: {BASE_URL:<42} ║")
    print(f"╚{'═' * 58}╝{Colors.END}\n")
    
    try:
        # Verificar se a API está rodando
        response = requests.get(f"{BASE_URL.replace('/api/v1', '')}/health")
        if response.status_code == 200:
            print_success("API está rodando e acessível!\n")
        else:
            print_error("API retornou status inesperado")
            return
    except requests.exceptions.ConnectionError:
        print_error("Não foi possível conectar à API. Certifique-se de que ela está rodando.")
        print_info("Execute: uv run fastapi dev app/main.py")
        return
    
    # Executar testes
    test_clientes()
    test_produtos()
    test_pedidos()
    
    print_section("TESTES CONCLUÍDOS")
    print_success("Todos os testes foram executados!\n")


if __name__ == "__main__":
    main()
