-- Script SQL para criar o banco e dados de exemplo
-- Importe via phpMyAdmin (Importar) ou mysql.exe: mysql -u <user> -p < senha > < hotel_copacabana.sql

CREATE DATABASE IF NOT EXISTS `hotel_copacabana`;
USE `hotel_copacabana`;

-- Tabela de usuários
CREATE TABLE IF NOT EXISTS usuarios (
  id INT AUTO_INCREMENT PRIMARY KEY,
  nome VARCHAR(255) NOT NULL,
  email VARCHAR(255) UNIQUE NOT NULL,
  senha VARCHAR(255) NOT NULL
);

-- Tabela de funcionários
CREATE TABLE IF NOT EXISTS funcionarios (
  id INT AUTO_INCREMENT PRIMARY KEY,
  nome VARCHAR(255),
  cargo VARCHAR(255),
  salario DECIMAL(10,2),
  turno VARCHAR(100)
);

-- Tabela de fornecedores
CREATE TABLE IF NOT EXISTS fornecedores (
  id INT AUTO_INCREMENT PRIMARY KEY,
  nome VARCHAR(255),
  produto_fornecido VARCHAR(255),
  valor_pago DECIMAL(10,2),
  data_pagamento DATE
);

-- Tabela de produtos
CREATE TABLE IF NOT EXISTS produtos (
  id INT AUTO_INCREMENT PRIMARY KEY,
  nome VARCHAR(255),
  quantidade INT,
  preco DECIMAL(10,2)
);

-- Dados iniciais
INSERT INTO usuarios (id, nome, email, senha) VALUES
  (1, 'Admin', 'admin@copacabana.com', 'admin')
ON DUPLICATE KEY UPDATE nome=VALUES(nome);

INSERT INTO funcionarios (nome, cargo, salario, turno) VALUES
  ('Maria Silva', 'Recepcionista', 2800.00, 'Manhã'),
  ('João Santos', 'Gerente de Operações', 6500.00, 'Integral'),
  ('Ana Costa', 'Governanta', 3500.00, 'Tarde');

INSERT INTO fornecedores (nome, produto_fornecido, valor_pago, data_pagamento) VALUES
  ('Café Imperial', 'Café em grãos', 1250.00, '2024-10-01'),
  ('Laundry Service', 'Lavanderia', 980.50, '2024-10-10');

INSERT INTO produtos (nome, quantidade, preco) VALUES
  ('Toalha', 150, 12.90),
  ('Shampoo', 80, 19.50),
  ('Sabonete', 200, 4.75);