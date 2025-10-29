import mysql.connector

try:
    conn = mysql.connector.connect(
        host="localhost",        # ou IP do servidor MySQL
        user="app_user",         # usuário criado no MySQL
        password="minhasenha",   # senha do usuário
        database="hotel_copacabana"  # banco que você criou
    )
    print("Conectado com sucesso ao MySQL!")
    conn.close()
except mysql.connector.Error as err:
    print("Erro ao conectar:", err)
