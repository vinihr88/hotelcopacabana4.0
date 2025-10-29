from db import conectar

# ===================== FUNCIONÁRIOS =====================
def listar_funcionarios():
    conn = conectar()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM funcionarios")
    dados = cursor.fetchall()
    cursor.close()
    conn.close()
    return dados

def adicionar_funcionario(nome, cargo, salario, turno):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO funcionarios (nome, cargo, salario, turno) VALUES (%s, %s, %s, %s)",
        (nome, cargo, salario, turno)
    )
    conn.commit()
    cursor.close()
    conn.close()

def editar_funcionario(id, nome, cargo, salario, turno):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE funcionarios SET nome=%s, cargo=%s, salario=%s, turno=%s WHERE id=%s",
        (nome, cargo, salario, turno, id)
    )
    conn.commit()
    cursor.close()
    conn.close()

def excluir_funcionario(id):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM funcionarios WHERE id=%s", (id,))
    conn.commit()
    cursor.close()
    conn.close()

def obter_funcionario(id):
    conn = conectar()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM funcionarios WHERE id=%s", (id,))
    dado = cursor.fetchone()
    cursor.close()
    conn.close()
    return dado


# ===================== FORNECEDORES =====================
def listar_fornecedores():
    conn = conectar()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM fornecedores")
    dados = cursor.fetchall()
    cursor.close()
    conn.close()
    return dados

def adicionar_fornecedor(nome, produto_fornecido, valor_pago, data_pagamento):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO fornecedores (nome, produto_fornecido, valor_pago, data_pagamento) VALUES (%s, %s, %s, %s)",
        (nome, produto_fornecido, valor_pago, data_pagamento)
    )
    conn.commit()
    cursor.close()
    conn.close()

def editar_fornecedor(id, nome, produto_fornecido, valor_pago, data_pagamento):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE fornecedores SET nome=%s, produto_fornecido=%s, valor_pago=%s, data_pagamento=%s WHERE id=%s",
        (nome, produto_fornecido, valor_pago, data_pagamento, id)
    )
    conn.commit()
    cursor.close()
    conn.close()

def excluir_fornecedor(id):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM fornecedores WHERE id=%s", (id,))
    conn.commit()
    cursor.close()
    conn.close()


def pagar_fornecedor(id):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("UPDATE fornecedores SET valor_pago=%s WHERE id=%s", (0, id))
    conn.commit()
    cursor.close()
    conn.close()

def obter_fornecedor(id):
    conn = conectar()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM fornecedores WHERE id=%s", (id,))
    dado = cursor.fetchone()
    cursor.close()
    conn.close()
    return dado


# ===================== PRODUTOS =====================
def listar_produtos():
    conn = conectar()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM produtos")
    dados = cursor.fetchall()
    cursor.close()
    conn.close()
    return dados

def adicionar_produto(nome, quantidade, preco):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO produtos (nome, quantidade, preco) VALUES (%s, %s, %s)",
        (nome, quantidade, preco)
    )
    conn.commit()
    cursor.close()
    conn.close()

def editar_produto(id, nome, quantidade, preco):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE produtos SET nome=%s, quantidade=%s, preco=%s WHERE id=%s",
        (nome, quantidade, preco, id)
    )
    conn.commit()
    cursor.close()
    conn.close()

def excluir_produto(id):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM produtos WHERE id=%s", (id,))
    conn.commit()
    cursor.close()
    conn.close()

def obter_produto(id):
    conn = conectar()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM produtos WHERE id=%s", (id,))
    dado = cursor.fetchone()
    cursor.close()
    conn.close()
    return dado
