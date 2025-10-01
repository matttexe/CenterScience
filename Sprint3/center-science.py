# =============================================================================
# Challenge FIAP + ClickBus
# Disciplina: Database Application & Data Science
# Objetivo: Criar um aplicativo com menu para gerenciar (CRUD) os dados de compras.
# Equipe: 
# 561314, MATHEUS OLIVEIRA ARAUJO
# 561960, PETRE MARTINS MAROSTICA
# 565659, LEONARDO CONTE QUARTIERI
# 563585, VICTOR SILVA FERNANDES
# =============================================================================

import os
import time

# --- PASSO 1: Estrutura de Dados ---

db_compras_clickbus = [
    {'nk_order_id': 'bc02d5245bec6', 'fk_contact': 'a7218ff4ee7d37', 'gmv_success': 89.09, 'date_purchase': '2018-12-26'},
    {'nk_order_id': '5432f12612dd5d', 'fk_contact': '37228485e0dc8', 'gmv_success': 155.97, 'date_purchase': '2018-12-05'},
    {'nk_order_id': 'fb3caed9b2f1b6', 'fk_contact': '3467ec001a242', 'gmv_success': 121.99, 'date_purchase': '2018-12-21'},
]

# --- PASSO 2: Funções do CRUD (Create, Read, Update, Delete) ---

def limpar_tela():
    """Função multiplataforma para limpar o console."""
    os.system('cls' if os.name == 'nt' else 'clear')

def validar_valor(valor_str):
    """Valida e converte o valor monetário."""
    try:
        valor = float(valor_str)
        if valor < 0:
            print("\nERRO: O valor não pode ser negativo.")
            return None
        return valor
    except ValueError:
        print("\nERRO: Valor inválido. Por favor, insira um número (ex: 150.99).")
        return None

def adicionar_compra():
    """CREATE: Adiciona um novo registro de compra ao nosso 'banco de dados'."""
    limpar_tela()
    print("--- Adicionar Nova Compra ---")
    try:
        # Usamos time.time() para garantir um ID único simples
        nova_compra = {
            'nk_order_id': f"manual_{int(time.time())}",
            'fk_contact': input("Digite o ID do Contato (fk_contact): "),
            'date_purchase': input("Digite a data da compra (AAAA-MM-DD): ")
        }
        
        gmv_input = input("Digite o valor da compra (gmv_success): ")
        gmv = validar_valor(gmv_input)

        if gmv is not None:
            nova_compra['gmv_success'] = gmv
            db_compras_clickbus.append(nova_compra)
            print("\nCompra adicionada com sucesso!")
        else:
            print("\nOperação cancelada devido a valor inválido.")

    except Exception as e:
        print(f"\nOcorreu um erro inesperado: {e}")
    finally:
        input("\nPressione Enter para voltar ao menu...")

def listar_compras():
    """READ: Exibe todos os registros de compra."""
    limpar_tela()
    print("--- Lista de Todas as Compras ---")
    if not db_compras_clickbus:
        print("Nenhum registro encontrado.")
    else:
        for compra in db_compras_clickbus:
            print(f"ID: {compra['nk_order_id']}, Contato: {compra['fk_contact']}, Data: {compra['date_purchase']}, Valor: R$ {compra['gmv_success']:.2f}")
    
    input("\nPressione Enter para voltar ao menu...")


def encontrar_compra_por_id(order_id):
    """Função auxiliar para encontrar um registro pelo ID."""
    for compra in db_compras_clickbus:
        if compra['nk_order_id'] == order_id:
            return compra
    return None

def atualizar_compra():
    """UPDATE: Modifica um registro existente."""
    limpar_tela()
    print("--- Atualizar Compra ---")
    order_id = input("Digite o ID da compra (nk_order_id) que deseja atualizar: ")
    compra = encontrar_compra_por_id(order_id)

    if compra:
        print(f"Atualizando dados para a compra {order_id}. Deixe em branco para não alterar.")
        
        try:
            novo_contato = input(f"Novo ID do Contato (atual: {compra['fk_contact']}): ")
            if novo_contato:
                compra['fk_contact'] = novo_contato

            nova_data = input(f"Nova Data (atual: {compra['date_purchase']}): ")
            if nova_data:
                compra['date_purchase'] = nova_data

            novo_gmv_str = input(f"Novo Valor (atual: {compra['gmv_success']}): ")
            if novo_gmv_str:
                novo_gmv = validar_valor(novo_gmv_str)
                if novo_gmv is not None:
                    compra['gmv_success'] = novo_gmv
                    print("\nCompra atualizada com sucesso!")
                else:
                    print("\nAtualização do valor falhou.")
            else:
                 print("\nCompra atualizada com sucesso (valor mantido)!")
        
        except Exception as e:
            print(f"\nOcorreu um erro durante a atualização: {e}")

    else:
        print("\nERRO: Compra não encontrada com o ID fornecido.")
    
    input("\nPressione Enter para voltar ao menu...")


def deletar_compra():
    """DELETE: Remove um registro do 'banco de dados'."""
    limpar_tela()
    print("--- Deletar Compra ---")
    order_id = input("Digite o ID da compra (nk_order_id) que deseja deletar: ")
    compra = encontrar_compra_por_id(order_id)

    if compra:
        try:
            # Confirmação do usuário
            confirmacao = input(f"Tem certeza que deseja deletar a compra {order_id}? (s/n): ").lower()
            if confirmacao == 's':
                db_compras_clickbus.remove(compra)
                print("\nCompra deletada com sucesso!")
            else:
                print("\nOperação cancelada.")
        except Exception as e:
            print(f"\nOcorreu um erro ao deletar: {e}")
    else:
        print("\nERRO: Compra não encontrada com o ID fornecido.")
        
    input("\nPressione Enter para voltar ao menu...")


# --- PASSO 3: Menu Principal ---

def main():
    """Função principal que executa o menu do sistema."""
    while True:
        limpar_tela()
        print("===== Menu de Gerenciamento ClickBus =====")
        print("1. Adicionar Nova Compra")
        print("2. Listar Todas as Compras")
        print("3. Atualizar Compra")
        print("4. Deletar Compra")
        print("5. Sair")
        print("==========================================")
        
        opcao = input("Escolha uma opção: ")
        
        if opcao == '1':
            adicionar_compra()
        elif opcao == '2':
            listar_compras()
        elif opcao == '3':
            atualizar_compra()
        elif opcao == '4':
            deletar_compra()
        elif opcao == '5':
            print("\nSaindo do sistema. Até logo!")
            break
        else:
            print("\nOpção inválida. Tente novamente.")
            time.sleep(2) # Pausa para o usuário ler a mensagem

if __name__ == "__main__":
    main()
