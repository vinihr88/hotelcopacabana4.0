
import os
import mysql.connector

# Carrega configurações do arquivo senha.env (se existir)
def _load_env(path="senha.env"):
    env = {}
    try:
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                if "=" in line:
                    k, v = line.split("=", 1)
                    env[k.strip()] = v.strip()
    except FileNotFoundError:
        pass
    return env

_env = _load_env()


def conectar():
    return mysql.connector.connect(
        host=_env.get("DB_HOST", os.getenv("DB_HOST", "localhost")),
        user=_env.get("DB_USER", os.getenv("DB_USER", "root")),
        password=_env.get("DB_PASSWORD", os.getenv("DB_PASSWORD", "")),
        database=_env.get("DB_NAME", os.getenv("DB_NAME", "hotel_copacabana"))
    )


# Garante que o banco de dados exista antes de criar tabelas
# Conecta sem especificar database, cria o database, e depois conecta nele.
def criar_tabelas():
    host = _env.get("DB_HOST", os.getenv("DB_HOST", "localhost"))
    user = _env.get("DB_USER", os.getenv("DB_USER", "root"))
    password = _env.get("DB_PASSWORD", os.getenv("DB_PASSWORD", ""))
    db_name = _env.get("DB_NAME", os.getenv("DB_NAME", "hotel_copacabana"))

    # Conexão inicial sem database para criar se não existir
    bootstrap = mysql.connector.connect(host=host, user=user, password=password)
    boot_cur = bootstrap.cursor()
    boot_cur.execute(f"CREATE DATABASE IF NOT EXISTS `{db_name}`")
    boot_cur.close()
    bootstrap.close()

    # Agora conecta no database e cria as tabelas
    conn = mysql.connector.connect(host=host, user=user, password=password, database=db_name)
    cursor = conn.cursor()

    # === Tabela de usuários ===
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nome VARCHAR(255) NOT NULL,
            email VARCHAR(255) UNIQUE NOT NULL,
            senha VARCHAR(255) NOT NULL
        )
    """)

    # === Tabela de funcionários ===
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS funcionarios (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nome VARCHAR(255),
            cargo VARCHAR(255),
            salario DECIMAL(10,2),
            turno VARCHAR(100)
        )
    """)

    # === Tabela de fornecedores ===
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS fornecedores (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nome VARCHAR(255),
            produto_fornecido VARCHAR(255),
            valor_pago DECIMAL(10,2),
            data_pagamento DATE
        )
    """)

    # === Tabela de produtos ===
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS produtos (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nome VARCHAR(255),
            quantidade INT,
            preco DECIMAL(10,2)
        )
    """)

    conn.commit()
    cursor.close()
    conn.close()