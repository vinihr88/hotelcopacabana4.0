import mysql.connector
from db import _load_env

def main():
    env = _load_env()
    host = env.get("DB_HOST", "localhost")
    user = env.get("DB_USER", "root")
    password = env.get("root", "")
    db_name = env.get("DB_NAME", "hotel_copacabana")

    print("Conectando ao MySQL…")
    # Conexão inicial sem database para criar se não existir
    bootstrap = mysql.connector.connect(host=host, user=user, password=password)
    boot_cur = bootstrap.cursor()
    boot_cur.execute(f"CREATE DATABASE IF NOT EXISTS `{db_name}`")
    boot_cur.close()
    bootstrap.close()
    print(f"Database `{db_name}` criado/verificado.")

    # Agora conecta no database e cria as tabelas
    conn = mysql.connector.connect(host=host, user=user, password=password, database=db_name)
    cur = conn.cursor()

    print("Criando tabelas…")
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS usuarios (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nome VARCHAR(255) NOT NULL,
            email VARCHAR(255) UNIQUE NOT NULL,
            senha VARCHAR(255) NOT NULL
        )
        """
    )

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS funcionarios (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nome VARCHAR(255),
            cargo VARCHAR(255),
            salario DECIMAL(10,2),
            turno VARCHAR(100)
        )
        """
    )

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS fornecedores (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nome VARCHAR(255),
            produto_fornecido VARCHAR(255),
            valor_pago DECIMAL(10,2),
            data_pagamento DATE
        )
        """
    )

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS produtos (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nome VARCHAR(255),
            quantidade INT,
            preco DECIMAL(10,2)
        )
        """
    )

    conn.commit()

    print("Inserindo dados de exemplo…")
    # Usuário inicial
    cur.execute("INSERT IGNORE INTO usuarios (id, nome, email, senha) VALUES (1, %s, %s, %s)",
                ("Admin", "admin@copacabana.com", "admin"))

    # Funcionários
    funcionarios = [
        ("Maria Silva", "Recepcionista", 2800.00, "Manhã"),
        ("João Santos", "Gerente de Operações", 6500.00, "Integral"),
        ("Ana Costa", "Governanta", 3500.00, "Tarde"),
    ]
    cur.executemany(
        "INSERT INTO funcionarios (nome, cargo, salario, turno) VALUES (%s, %s, %s, %s)",
        funcionarios
    )

    # Fornecedores
    fornecedores = [
        ("Café Imperial", "Café em grãos", 1250.00, "2024-10-01"),
        ("Laundry Service", "Lavanderia", 980.50, "2024-10-10"),
    ]
    cur.executemany(
        "INSERT INTO fornecedores (nome, produto_fornecido, valor_pago, data_pagamento) VALUES (%s, %s, %s, %s)",
        fornecedores
    )

    # Produtos
    produtos = [
        ("Toalha", 150, 12.90),
        ("Shampoo", 80, 19.50),
        ("Sabonete", 200, 4.75),
    ]
    cur.executemany(
        "INSERT INTO produtos (nome, quantidade, preco) VALUES (%s, %s, %s)",
        produtos
    )

    conn.commit()
    cur.close()
    conn.close()
    print("Banco criado e populado com sucesso.")

if __name__ == "__main__":
    try:
        main()
    except mysql.connector.Error as err:
        print("Erro ao criar banco:", err)
        print("Dica: Ajuste credenciais em senha.env (DB_HOST, DB_USER, DB_PASSWORD, DB_NAME).")