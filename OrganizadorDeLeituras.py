import os
import sys
import platform

# Inicialização da lista de livros
livros = []
continuar_ex = True

menu = '''
        ===========================================================================================
                                    GERENCIAMENTO DE LIVROS
        MENU:

        [1] ADICIONAR LIVRO
        [2] ATUALIZAR LIVRO
        [3] DELETAR LIVRO
        [4] BUSCAR LIVRO
        [5] LISTAR LIVROS
        [6] LISTAR LIVROS LIDOS
        [7] LISTAR LIVROS LENDO
        [8] LISTAR LIVROS ABANDONADOS
        [9] LISTAR LIVROS POR AUTOR
        [10] RANKING DE LIVROS POR NOTAS
        [S] SAIR

        ===========================================================================================
'''

def limpar_tela():
    """Limpa o console de forma compatível com Windows e Linux/Mac."""
    sistema = platform.system()
    if sistema == 'Windows':
        os.system('cls')
    else:
        os.system('clear')

def salvar_acervo():
    """
    Função placeholder para evitar erro, já que ela era chamada no código original
    mas não foi fornecida na definição.
    """
    pass

def mostrar_menu(): 
    """Exibe o menu principal e gerencia a navegação."""
    global continuar_ex
    limpar_tela()
    print(menu)
    menu_choice = input("Escolha a opção: ")
    
    if menu_choice == "1":
        adicionar_livro()
        voltar_menu()
    elif menu_choice == "2":
        atualizar_livro()
        voltar_menu()
    elif menu_choice == "3":
        usuario_titulo = input("Digite o título do livro que deseja deletar: ")
        deletar_livros(usuario_titulo)
        voltar_menu()
    elif menu_choice == "4":
        livro_procurado = input("Digite o título do livro que deseja buscar: ")
        buscar_livro(livro_procurado)
        voltar_menu()
    elif menu_choice == "5":
        print("-" * 20)
        listar_livros()
        voltar_menu()
    elif menu_choice == "6":
        print("-" * 20)
        listar_livros_lidos()
        voltar_menu()
    elif menu_choice == "7":
        print("-" * 20)
        listar_livros_lendo()
        voltar_menu()
    elif menu_choice == "8":
        print("-" * 20)
        listar_livros_abandonados()
        voltar_menu()
    elif menu_choice == "9":
        autor_procurado = input("Digite o nome do autor do livro que deseja buscar: ")
        buscar_livros_por_autor(autor_procurado)
        voltar_menu()
    elif menu_choice == "10":
        rank_livros_por_nota()
        voltar_menu()
    elif menu_choice.lower() == "s":
        print("Saindo...")
        continuar_ex = False
    else:
        print("Opção inválida. Escolha novamente.")
        input("Pressione Enter para continuar...")
        mostrar_menu()

def coletar_dados_usuario():    
    """Coleta os dados do usuário para adicionar livros."""
    titulo = input("Digite o título do livro: ")
    autor = input("Digite o autor do livro: ")
    
    try:
        status = int(input("Digite o status da leitura:\n"
                           "[1] Lido\n"
                           "[2] Lendo\n"
                           "[3] Abandonado\n"
                           "Opção: "))
    except ValueError:
        status = 0 

    while status != 1 and status != 2 and status != 3:
        print("Opção inválida. Digite 1, 2 ou 3.")
        try:
            status = int(input("Digite o status da leitura:\n"
                               "[1] Lido\n"
                               "[2] Lendo\n"
                               "[3] Abandonado\n"
                               "Opção: "))
        except ValueError:
            status = 0
            continue

    if status == 1:
        statusNome = "Lido"
        try:
            nota = float(input("Digite a nota do livro (de 1 a 10): "))
        except ValueError:
            nota = 0.0
            
        while nota < 1 or nota > 10:
            print("Nota inválida. Digite um valor entre 1 e 10.")
            try:
                nota = float(input("Digite a nota do livro (de 1 a 10): "))
            except ValueError:
                pass
                
        data_inicio = input("Digite a data de inicio da leitura (DIA/MES/ANO): ")
        data_fim = input("Digite a data de fim da leitura (DIA/MES/ANO): ")

        livros_lidos = coletar_livros_lidos(titulo, autor, statusNome, nota, data_inicio, data_fim)
        livros.append(livros_lidos)

    elif status == 2:
        statusNome = "Lendo"
        data_inicio = input("Digite a data de início da leitura (DIA/MES/ANO): ")
        livros_lendo = coletar_livros_lendo(titulo, autor, statusNome, data_inicio)
        livros.append(livros_lendo)

    elif status == 3:
        statusNome = "Abandonado"
        data_abandono = input("Digite a data de abandono do livro (DIA/MES/ANO): ")
        livros_abandonados = coletar_livros_abandonados(titulo, autor, statusNome, data_abandono)
        livros.append(livros_abandonados)

def coletar_livros_lidos(titulo, autor, statusNome, nota, data_inicio, data_fim):
    return {
        "titulo": titulo,
        "autor": autor,
        "status": statusNome,
        "nota": nota,
        "data_inicio": data_inicio,
        "data_fim": data_fim
    }

def coletar_livros_lendo(titulo, autor, statusNome, data_inicio):
    return {
        "titulo": titulo,
        "autor": autor,
        "status": statusNome,
        "data_inicio": data_inicio
    }

def coletar_livros_abandonados(titulo, autor, status, data_abandono):
    return {
        "titulo": titulo,
        "autor": autor,
        "status": status,
        "data de abandono": data_abandono
    }

def adicionar_livro(): 
    while True:
        coletar_dados_usuario()
        continuar = input("\nDeseja adicionar mais livro? (S/N): ").upper()
        if len(continuar) > 0: continuar = continuar[0]
        
        while continuar not in "SN":
            print("Opção inválida. Digite S ou N.")
            continuar = input("\nDeseja adicionar mais livro? (S/N): ").upper()
            if len(continuar) > 0: continuar = continuar[0]
            
        if continuar == "N":
            break

def atualizar_livro(): 
    titulo_procurado = input("Digite o título do livro que deseja atualizar: ")

    for i, livro in enumerate(livros):
        if livro['titulo'] == titulo_procurado:
            print("-" * 20)
            print(f"Livro encontrado: {livro['titulo']}")
            print("-" * 20)

            novo_titulo = input("Digite o novo título (deixe em branco para manter o atual): ")
            novo_autor = input("Digite o novo autor (deixe em branco para manter o atual): ")
            try:
                novo_status_input = input("Digite o novo status (1 para Lido, 2 para Lendo, 3 para Abandonado, 0 para manter o atual): ")
                novo_status = int(novo_status_input) if novo_status_input else 0
            except ValueError:
                novo_status = 0

            if novo_titulo:
                livro['titulo'] = novo_titulo
            if novo_autor:
                livro['autor'] = novo_autor
            
            if novo_status != 0:
                if novo_status == 1:
                    livro['status'] = 'Lido'
                    livro['nota'] = float(input("Digite a nota do livro (1 a 10): "))
                    if 'data_inicio' not in livro:
                        livro['data_inicio'] = input("Digite a data de início da leitura (DIA/MES/ANO): ")
                    livro['data_fim'] = input("Digite a data de fim da leitura (DIA/MES/ANO): ")
                    livro.pop('data_abandono', None)
                    
                elif novo_status == 2:
                    livro['status'] = 'Lendo'
                    if 'data_inicio' not in livro:
                        livro['data_inicio'] = input("Digite a data de início da leitura (DIA/MES/ANO): ")
                    livro.pop('nota', None)
                    livro.pop('data_fim', None)
                    livro.pop('data_abandono', None)
                    
                elif novo_status == 3:
                    livro['status'] = 'Abandonado'
                    livro['data_abandono'] = input("Digite a data de abandono (DIA/MES/ANO): ")
                    livro.pop('nota', None)
                    livro.pop('data_inicio', None)
                    livro.pop('data_fim', None)

            print("-" * 20)
            print("Livro atualizado com sucesso!")
            print('-' * 20)
            for k, v in livro.items():
                print(f"{k:14}: {v}")
            return

    print("Livro não encontrado.")

def buscar_livro(livro_procurado): 
    for livro in livros:
        # Procura em qualquer valor (título ou autor)
        if livro_procurado.lower() in str(livro.get('titulo', '')).lower():
            print("-" * 20)
            print("Livro encontrado:")
            print("-" * 20)
            for k, v in livro.items():
                print(f"{k:14}: {v}")
            return
    print("Livro não encontrado.")

def deletar_livros(usuario_titulo): 
    while True:
        livro_encontrado = False
        for i, livro in enumerate(livros):
            if livro['titulo'] == usuario_titulo:
                livro_encontrado = True
                print("-" * 20)
                print("Livro a ser deletado:")
                for k, v in livro.items():
                    print(f"{k:14}: {v}")
                print("-" * 20)
                
                confirmacao = input("Tem certeza que deseja deletar este livro? (S/N): ").upper()
                if confirmacao == 'S':
                    del livros[i]
                    salvar_acervo() # Nota: Esta função estava faltando no código original
                    print("Livro deletado com sucesso!")
                    return # Retorna após deletar para evitar erro de índice
                else:
                    print("Operação cancelada.")
                    return
        
        if not livro_encontrado:
            print("Livro não encontrado.")
            usuario_titulo = input("Digite o título do livro que deseja deletar (ou 'sair' para cancelar): ")
            if usuario_titulo.lower() == 'sair':
                break

def listar_livros(): 
    print("LISTA DE TODOS LIVROS:")
    print("-" * 20)
    for livro in livros:
        for k, v in livro.items():
            print(f"{k:14}: {v}")
        print("-" * 20)
    print("Você tem ", len(livros), "livros armazenados")
    print("-" * 20)

def listar_livros_lidos():
    print("LISTA DE LIVROS LIDOS:")
    print("-" * 20)
    lidos_count = 0
    for livro in livros:
        if livro["status"] == "Lido":
            lidos_count += 1
            for k, v in livro.items():
                print(f"{k:14}: {v}")
            print("-" * 20)
    print(f"Total de livros lidos: {lidos_count}")
    print("-" * 20)

def listar_livros_lendo():
    print("LISTA DE LIVROS LENDO:")
    print("-" * 20)
    lendo_count = 0
    for livro in livros:
        if livro["status"] == "Lendo":
            lendo_count += 1
            for k, v in livro.items():
                print(f"{k:14}: {v}")
            print("-" * 20)
    print(f"Total de livros lendo: {lendo_count}")
    print("-" * 20)

def listar_livros_abandonados():
    print("LISTA DE LIVROS ABANDONADOS:")
    print("-" * 20)
    abandonados_count = 0
    for livro in livros:
        if livro["status"] == "Abandonado":
            abandonados_count += 1
            for k, v in livro.items():
                print(f"{k:14}: {v}")
            print("-" * 20)
    print(f"Total de livros abandonados: {abandonados_count}")
    print("-" * 20)

def buscar_livros_por_autor(autor_procurado): 
    livros_encontrados = []
    for livro in livros:
        if autor_procurado.lower() in str(livro.get('autor', '')).lower():
            livros_encontrados.append(livro)

    if livros_encontrados:
        print("-" * 20)
        print(f"Livros de {autor_procurado} encontrados:")
        print("-" * 20)
        for livro in livros_encontrados:
            for k, v in livro.items():
                print(f"{k:14}: {v}")
            print("-" * 20)
        print(f"Total de livros desse autor no acervo: {len(livros_encontrados)}")
        print("-" * 20)
    else:
        print("-" * 20)
        print(f"Nenhum livro de {autor_procurado} encontrado.")

def rank_livros_por_nota():   
    livros_com_nota = [livro for livro in livros if 'nota' in livro]
    livros_rankeados = sorted(livros_com_nota, key=lambda x: x['nota'], reverse=True)

    print("-" * 20)
    print("Livros rankeados por nota (do maior para o menor):")
    print("-" * 20)
    for i, livro in enumerate(livros_rankeados):
        print(f"{i+1}°) Título: {livro['titulo']}, Nota: {livro['nota']}")
    print("-" * 20)

def voltar_menu(): 
    global continuar_ex
    if not continuar_ex: return
    
    continuar = input("Desejar voltar ao menu? (S/N): ").lower()
    if len(continuar) > 0: continuar = continuar[0]
    
    while continuar not in "sn":
        print("Opção inválida. Digite S ou N.")
        continuar = input("Desejar voltar ao menu? (S/N): ").lower()
        if len(continuar) > 0: continuar = continuar[0]
        
    if continuar == "s":
        mostrar_menu()
    elif continuar == "n":
        print("Saindo...")
        continuar_ex = False

# --- Bloco de Execução ---

# Dados de Exemplo
exemplos = [
    {'titulo': 'Jogos Vorazes', 'autor': 'S Collins', 'status': 'Lido', 'nota': 9.0 , 'data_inicio': '10/09/2023', 'data_fim': '21/09/2023'},
    {'titulo': 'Em Chamas', 'autor': 'S Collins', 'status': 'Lido', 'nota' : 9.5, 'data_inicio': '27/09/2023', 'data_fim': '01/10/2023'},
    {'titulo': 'A Esperança', 'autor': 'S Collins', 'status': 'Lido', 'nota': 9.0 , 'data_inicio': '05/10/2023', 'data_fim': '15/10/2023'},
    {'titulo': 'A Esperança pt2', 'autor': 'S Collins', 'status': 'Lido', 'nota' : 8.5, 'data_inicio': '17/10/2023', 'data_fim': '21/10/2023'},
    {'titulo': 'Recursão', 'autor': 'Blake Crouch', 'status': 'Lendo', 'data_inicio': '20/07/2024'},
    {'titulo': 'Upgrade', 'autor': 'Blake Crouch', 'status': 'Lendo', 'data_inicio': '25/07/2024'},
    {'titulo': 'Verity', 'autor': 'Colleen Hoover', 'status': 'Abandonado', 'data_abandono' : '25/07/2024'},
    {'titulo': 'É assim que acaba', 'autor': 'Colleen Hoover', 'status': 'Abandonado', 'data_abandono' : '20/07/2024'}
]

livros.extend(exemplos)

if __name__ == "__main__":
    try:
        mostrar_menu()
    except KeyboardInterrupt:
        print("\nPrograma interrompido pelo usuário.")