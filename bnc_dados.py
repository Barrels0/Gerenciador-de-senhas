from connect import obter_conexao
import mysql.connector
def inicializar_banco():
    conexao = obter_conexao()
    if not conexao:
        return
        
    cursor = conexao.cursor()
    try:
        cursor.execute("""
                    CREATE TABLE IF NOT EXISTS aplicativos (
                        id INTEGER PRIMARY KEY AUTO_INCREMENT,
                        nome VARCHAR(100) NOT NULL,
                        usuario VARCHAR(100) NOT NULL,
                        senha VARCHAR(100) NOT NULL
                    )
                """)
    except mysql.connector.Error as e:
        conexao.rollback()
        print(f"Ocorreu um erro no banco: {e}")
    finally:
        cursor.close()
        conexao.close()