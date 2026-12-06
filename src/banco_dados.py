# Classe responsável por salvar e ler os dados no banco SQLite.
# O SQLite guarda tudo em um único arquivo (amv_eventos.db).

import sqlite3

from modelos import Motorista, Veiculo, MaterialCozinha, ItemEntrega, Evento


class BancoDados:
    def __init__(self, arquivo):
        self.conexao = sqlite3.connect(arquivo)
        self.criar_tabelas()

    def criar_tabelas(self):
        cursor = self.conexao.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS motoristas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT, cpf TEXT, cnh TEXT
            )""")
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS veiculos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                placa TEXT, modelo TEXT, capacidade REAL
            )""")
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS materiais (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT, tipo TEXT, descricao TEXT
            )""")
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS eventos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                data TEXT, destino TEXT, status TEXT,
                motorista_id INTEGER REFERENCES motoristas(id),
                veiculo_id INTEGER REFERENCES veiculos(id)
            )""")
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS itens_entrega (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                evento_id INTEGER REFERENCES eventos(id),
                material_id INTEGER REFERENCES materiais(id),
                quantidade INTEGER
            )""")
        self.conexao.commit()

    # ---------------- Motoristas ----------------
    def salvar_motorista(self, motorista):
        cursor = self.conexao.cursor()
        cursor.execute("INSERT INTO motoristas (nome, cpf, cnh) VALUES (?, ?, ?)",
                       (motorista.nome, motorista.cpf, motorista.cnh))
        self.conexao.commit()
        motorista.id = cursor.lastrowid  # o banco escolhe o id

    def listar_motoristas(self):
        cursor = self.conexao.cursor()
        cursor.execute("SELECT id, nome, cpf, cnh FROM motoristas")
        motoristas = []
        for linha in cursor.fetchall():
            motoristas.append(Motorista(linha[0], linha[1], linha[2], linha[3]))
        return motoristas

    def buscar_motorista(self, id_motorista):
        cursor = self.conexao.cursor()
        cursor.execute("SELECT id, nome, cpf, cnh FROM motoristas WHERE id = ?", (id_motorista,))
        linha = cursor.fetchone()
        return Motorista(linha[0], linha[1], linha[2], linha[3])

    # ---------------- Veículos ----------------
    def salvar_veiculo(self, veiculo):
        cursor = self.conexao.cursor()
        cursor.execute("INSERT INTO veiculos (placa, modelo, capacidade) VALUES (?, ?, ?)",
                       (veiculo.placa, veiculo.modelo, veiculo.capacidade))
        self.conexao.commit()
        veiculo.id = cursor.lastrowid

    def listar_veiculos(self):
        cursor = self.conexao.cursor()
        cursor.execute("SELECT id, placa, modelo, capacidade FROM veiculos")
        veiculos = []
        for linha in cursor.fetchall():
            veiculos.append(Veiculo(linha[0], linha[1], linha[2], linha[3]))
        return veiculos

    def buscar_veiculo(self, id_veiculo):
        cursor = self.conexao.cursor()
        cursor.execute("SELECT id, placa, modelo, capacidade FROM veiculos WHERE id = ?", (id_veiculo,))
        linha = cursor.fetchone()
        return Veiculo(linha[0], linha[1], linha[2], linha[3])

    # ---------------- Materiais ----------------
    def salvar_material(self, material):
        cursor = self.conexao.cursor()
        cursor.execute("INSERT INTO materiais (nome, tipo, descricao) VALUES (?, ?, ?)",
                       (material.nome, material.tipo, material.descricao))
        self.conexao.commit()
        material.id = cursor.lastrowid

    def listar_materiais(self):
        cursor = self.conexao.cursor()
        cursor.execute("SELECT id, nome, tipo, descricao FROM materiais")
        materiais = []
        for linha in cursor.fetchall():
            materiais.append(MaterialCozinha(linha[0], linha[1], linha[2], linha[3]))
        return materiais

    def buscar_material(self, id_material):
        cursor = self.conexao.cursor()
        cursor.execute("SELECT id, nome, tipo, descricao FROM materiais WHERE id = ?", (id_material,))
        linha = cursor.fetchone()
        return MaterialCozinha(linha[0], linha[1], linha[2], linha[3])

    # ---------------- Eventos ----------------
    def salvar_evento(self, evento):
        cursor = self.conexao.cursor()
        cursor.execute(
            "INSERT INTO eventos (data, destino, status, motorista_id, veiculo_id) VALUES (?, ?, ?, ?, ?)",
            (evento.data, evento.destino, evento.status, evento.motorista.id, evento.veiculo.id))
        self.conexao.commit()
        evento.id = cursor.lastrowid

    def salvar_item(self, evento, item):
        cursor = self.conexao.cursor()
        cursor.execute(
            "INSERT INTO itens_entrega (evento_id, material_id, quantidade) VALUES (?, ?, ?)",
            (evento.id, item.material.id, item.quantidade))
        self.conexao.commit()
        item.id = cursor.lastrowid

    def atualizar_status(self, evento):
        cursor = self.conexao.cursor()
        cursor.execute("UPDATE eventos SET status = ? WHERE id = ?", (evento.status, evento.id))
        self.conexao.commit()

    def listar_eventos(self):
        cursor = self.conexao.cursor()
        cursor.execute("SELECT id, data, destino, status, motorista_id, veiculo_id FROM eventos")
        eventos = []
        for linha in cursor.fetchall():
            motorista = self.buscar_motorista(linha[4])
            veiculo = self.buscar_veiculo(linha[5])
            evento = Evento(linha[0], linha[1], linha[2], motorista, veiculo, linha[3])

            # Busca os itens deste evento
            cursor_itens = self.conexao.cursor()
            cursor_itens.execute(
                "SELECT id, material_id, quantidade FROM itens_entrega WHERE evento_id = ?",
                (evento.id,))
            for item in cursor_itens.fetchall():
                material = self.buscar_material(item[1])
                evento.itens.append(ItemEntrega(item[0], item[2], material))

            eventos.append(evento)
        return eventos

    # ---------------- Dados de exemplo ----------------
    def inserir_dados_exemplo(self):
        carlos = Motorista(None, "Carlos Silva", "123.456.789-00", "ABC12345")
        ana = Motorista(None, "Ana Souza", "987.654.321-00", "XYZ98765")
        kombi = Veiculo(None, "ABC-1234", "Kombi", 1200.0)
        fiorino = Veiculo(None, "DEF-5678", "Fiat Fiorino", 650.0)
        panela = MaterialCozinha(None, "Panela Industrial", "Inox", "Panela 50L")
        fogao = MaterialCozinha(None, "Fogão Industrial", "Equipamento", "Fogão 4 bocas")
        for motorista in [carlos, ana]:
            self.salvar_motorista(motorista)
        for veiculo in [kombi, fiorino]:
            self.salvar_veiculo(veiculo)
        for material in [panela, fogao]:
            self.salvar_material(material)

        evento1 = Evento(None, "15/10/2026", "Cozinha Comunitária Centro", carlos, kombi)
        evento1.criar()
        evento1.finalizar()
        self.salvar_evento(evento1)
        self.salvar_item(evento1, ItemEntrega(None, 15, panela))
        self.salvar_item(evento1, ItemEntrega(None, 2, fogao))

        evento2 = Evento(None, "20/12/2026", "Festa de Fim de Ano - Bairro Norte", ana, fiorino)
        evento2.criar()
        self.salvar_evento(evento2)
        self.salvar_item(evento2, ItemEntrega(None, 6, panela))
