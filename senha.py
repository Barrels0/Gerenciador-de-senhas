import random
import string 
from bnc_dados import inicializar_banco
from connect import obter_conexao, limpar_tela

inicializar_banco()

while True:
    print("Seja muito bem vindo ao criador de senhas!")  
    try:
        escolha = int(input("""
    O que você deseja fazer?
    1- Criar e salvar senha
    2- Visualizar minhas senhas
    3- Buscar senha por aplicativo
    0- Sair
    -> """))
    except ValueError:
        print("Opção inválida. Digite apenas números.")
        continue

    if escolha == 0:
         print("Saindo do sistema...")
         break
    
    elif escolha not in [1, 2, 3]:
            print("Opção inválida.")
            continue
    
    elif escolha == 1:
            sitee = input("Digite o site dessa senha: ").strip()

            if not sitee:
                continue
            usuario = input("Qual o usuario/email que você colocou no cadastro: ").strip()
            if not usuario:
                continue
            try:
                qtd_carac = int(input("Quantos caracteres você deseja que sua senha tenha? ")) 
            except ValueError:
                print("Por favor, digite um número inteiro!")
                continue
                
            if qtd_carac < 8:
                 print("Quantidade invalida, a quantidade de caracteres deve ser pelo menos 8!")
                 continue
                 
            caracteres = string.ascii_uppercase + string.digits + string.punctuation
            senha_gerada = "".join(random.choices(caracteres, k=qtd_carac))
            print(f"A sua senha é: {senha_gerada}")
                  
            conexao = obter_conexao()
            cursor = conexao.cursor()

            cursor.execute("INSERT INTO aplicativos (nome,usuario,senha) VALUES (%s,%s,%s)",(sitee,usuario,senha_gerada))

            conexao.commit()

            cursor.close()
            conexao.close()
            print("Senha salva com sucesso!")
            
            try:
                voltar = int(input("\nDeseja voltar para o menu principal? (1-Sim | 2-Não): "))
            except ValueError:
                voltar = 1
                
            if voltar == 1:
                 print("Voltando...")
                 limpar_tela()
                 continue
            else:
                 print("Fechando sistema...")
                 break  
    
    elif escolha == 2:
        conexao = obter_conexao()
        cursor = conexao.cursor()
        cursor.execute("SELECT nome, usuario, senha FROM aplicativos")
        result = cursor.fetchall()
        
        if not result:
            print("\nNenhuma senha salva ainda.")
        else:
            for senhas in result:
                nome, usuario, senha = senhas
                print(f"SITE: {nome}\nUSUARIO: {usuario}\nSENHA: {senha}\n-------------------")
                
        cursor.close()
        conexao.close()
        
        try:
            voltar = int(input("\nDeseja voltar para o menu principal? (1-Sim | 2-Não): "))
        except ValueError:
            voltar = 1
            
        if voltar == 1:
            print("Voltando...")
            limpar_tela()
            continue
        else:
            print("Fechando sistema...")
            break 
            
    elif escolha == 3:
         busca = input("Digite o nome do aplicativo que você deseja a senha: ").strip()
         
         conexao = obter_conexao()
         cursor = conexao.cursor()
         cursor.execute("SELECT nome,usuario,senha FROM aplicativos WHERE nome LIKE %s",(f"%{busca}%",))
         result = cursor.fetchall()
         
         if not result:
             print(f"\nNenhuma senha encontrada para o aplicativo contendo '{busca}'.")
         else:
             print(f"\n--- Resultados da busca por '{busca}' ---")
             for senhas in result:
                nome, usuario, senha = senhas
                print(f"SITE/APP: {nome}\nUSUARIO: {usuario}\nSENHA: {senha}\n-------------------")
                
         cursor.close()
         conexao.close()
         
         try:
             voltar = int(input("\nDeseja voltar para o menu principal? (1-Sim | 2-Não): "))
         except ValueError:
             voltar = 1
             
         if voltar == 1:
            print("Voltando...")
            limpar_tela()
            continue
         else:
            print("Fechando sistema...")
            break