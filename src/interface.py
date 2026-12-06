# Interface gráfica do Amv Eventos, feita com Tkinter (já vem com o Python).
# A janela tem 4 abas: Eventos, Motoristas, Veículos e Materiais.

import tkinter as tk
from tkinter import ttk, messagebox

from modelos import Motorista, Veiculo, MaterialCozinha, ItemEntrega, Evento

AZUL = "#1F3A5F"


class Aplicacao(tk.Tk):  # a janela principal herda de tk.Tk
    def __init__(self, banco):
        super().__init__()
        self.banco = banco
        self.title("Amv Eventos")
        self.geometry("1150x560")

        estilo = ttk.Style()
        estilo.theme_use("clam")
        estilo.configure("Treeview.Heading", background=AZUL, foreground="white")

        titulo = tk.Label(self, text="Amv Eventos", bg=AZUL, fg="white",
                          font=("Segoe UI", 18, "bold"), anchor="w", padx=15, pady=10)
        titulo.pack(fill="x")

        abas = ttk.Notebook(self)
        abas.pack(fill="both", expand=True, padx=10, pady=10)

        self.aba_eventos = ttk.Frame(abas, padding=10)
        self.aba_motoristas = ttk.Frame(abas, padding=10)
        self.aba_veiculos = ttk.Frame(abas, padding=10)
        self.aba_materiais = ttk.Frame(abas, padding=10)
        abas.add(self.aba_eventos, text="Eventos")
        abas.add(self.aba_motoristas, text="Motoristas")
        abas.add(self.aba_veiculos, text="Veículos")
        abas.add(self.aba_materiais, text="Materiais")

        self.montar_aba_motoristas()
        self.montar_aba_veiculos()
        self.montar_aba_materiais()
        self.montar_aba_eventos()
        self.atualizar_tudo()

    # ---------- Funções de apoio ----------
    def criar_campo(self, pai, texto, linha):
        """Cria um rótulo com uma caixa de texto embaixo e devolve a caixa."""
        ttk.Label(pai, text=texto).grid(row=linha, column=0, sticky="w")
        campo = ttk.Entry(pai, width=30)
        campo.grid(row=linha + 1, column=0, pady=(0, 8))
        return campo

    def criar_tabela(self, pai, colunas):
        """Cria uma tabela (Treeview) com as colunas informadas."""
        tabela = ttk.Treeview(pai, columns=colunas, show="headings", height=15)
        for coluna in colunas:
            tabela.heading(coluna, text=coluna)
            if coluna == "ID":
                tabela.column(coluna, width=40)
            else:
                tabela.column(coluna, width=120)
        tabela.pack(side="left", fill="both", expand=True)
        return tabela

    # ---------- Aba Motoristas ----------
    def montar_aba_motoristas(self):
        formulario = ttk.Frame(self.aba_motoristas)
        formulario.pack(side="left", fill="y", padx=(0, 10))
        self.campo_nome = self.criar_campo(formulario, "Nome", 0)
        self.campo_cpf = self.criar_campo(formulario, "CPF", 2)
        self.campo_cnh = self.criar_campo(formulario, "CNH", 4)
        ttk.Button(formulario, text="Cadastrar motorista",
                   command=self.cadastrar_motorista).grid(row=6, column=0, sticky="we")
        self.tabela_motoristas = self.criar_tabela(self.aba_motoristas, ["ID", "Nome", "CPF", "CNH"])

    def cadastrar_motorista(self):
        nome = self.campo_nome.get()
        cpf = self.campo_cpf.get()
        cnh = self.campo_cnh.get()
        if nome == "" or cpf == "" or cnh == "":
            messagebox.showerror("Erro", "Preencha nome, CPF e CNH.")
            return
        motorista = Motorista(None, nome, cpf, cnh)
        self.banco.salvar_motorista(motorista)
        self.campo_nome.delete(0, "end")
        self.campo_cpf.delete(0, "end")
        self.campo_cnh.delete(0, "end")
        self.atualizar_tudo()

    # ---------- Aba Veículos ----------
    def montar_aba_veiculos(self):
        formulario = ttk.Frame(self.aba_veiculos)
        formulario.pack(side="left", fill="y", padx=(0, 10))
        self.campo_placa = self.criar_campo(formulario, "Placa", 0)
        self.campo_modelo = self.criar_campo(formulario, "Modelo", 2)
        self.campo_capacidade = self.criar_campo(formulario, "Capacidade (kg)", 4)
        ttk.Button(formulario, text="Cadastrar veículo",
                   command=self.cadastrar_veiculo).grid(row=6, column=0, sticky="we")
        self.tabela_veiculos = self.criar_tabela(self.aba_veiculos, ["ID", "Placa", "Modelo", "Capacidade"])

    def cadastrar_veiculo(self):
        try:
            capacidade = float(self.campo_capacidade.get())
            veiculo = Veiculo(None, self.campo_placa.get(), self.campo_modelo.get(), capacidade)
        except ValueError as erro:
            messagebox.showerror("Erro", "Capacidade inválida. " + str(erro))
            return
        self.banco.salvar_veiculo(veiculo)
        self.campo_placa.delete(0, "end")
        self.campo_modelo.delete(0, "end")
        self.campo_capacidade.delete(0, "end")
        self.atualizar_tudo()

    # ---------- Aba Materiais ----------
    def montar_aba_materiais(self):
        formulario = ttk.Frame(self.aba_materiais)
        formulario.pack(side="left", fill="y", padx=(0, 10))
        self.campo_material = self.criar_campo(formulario, "Nome", 0)
        self.campo_tipo = self.criar_campo(formulario, "Tipo", 2)
        self.campo_descricao = self.criar_campo(formulario, "Descrição", 4)
        ttk.Button(formulario, text="Cadastrar material",
                   command=self.cadastrar_material).grid(row=6, column=0, sticky="we")
        self.tabela_materiais = self.criar_tabela(self.aba_materiais, ["ID", "Nome", "Tipo", "Descrição"])

    def cadastrar_material(self):
        if self.campo_material.get() == "":
            messagebox.showerror("Erro", "Informe o nome do material.")
            return
        material = MaterialCozinha(None, self.campo_material.get(),
                                   self.campo_tipo.get(), self.campo_descricao.get())
        self.banco.salvar_material(material)
        self.campo_material.delete(0, "end")
        self.campo_tipo.delete(0, "end")
        self.campo_descricao.delete(0, "end")
        self.atualizar_tudo()

    # ---------- Aba Eventos ----------
    def montar_aba_eventos(self):
        formulario = ttk.Frame(self.aba_eventos)
        formulario.pack(side="left", fill="y", padx=(0, 10))
        self.campo_data = self.criar_campo(formulario, "Data (DD/MM/AAAA)", 0)
        self.campo_destino = self.criar_campo(formulario, "Destino", 2)

        ttk.Label(formulario, text="Motorista").grid(row=4, column=0, sticky="w")
        self.escolha_motorista = ttk.Combobox(formulario, state="readonly", width=28)
        self.escolha_motorista.grid(row=5, column=0, pady=(0, 8))

        ttk.Label(formulario, text="Veículo").grid(row=6, column=0, sticky="w")
        self.escolha_veiculo = ttk.Combobox(formulario, state="readonly", width=28)
        self.escolha_veiculo.grid(row=7, column=0, pady=(0, 8))

        ttk.Button(formulario, text="Cadastrar evento",
                   command=self.cadastrar_evento).grid(row=8, column=0, sticky="we")

        # Parte de itens: adiciona um material ao evento selecionado na tabela
        ttk.Label(formulario, text="Material").grid(row=9, column=0, sticky="w", pady=(25, 0))
        self.escolha_material = ttk.Combobox(formulario, state="readonly", width=28)
        self.escolha_material.grid(row=10, column=0, pady=(0, 8))
        self.campo_quantidade = self.criar_campo(formulario, "Quantidade", 11)
        ttk.Button(formulario, text="Adicionar item ao evento selecionado",
                   command=self.adicionar_item).grid(row=13, column=0, sticky="we")

        lado_direito = ttk.Frame(self.aba_eventos)
        lado_direito.pack(side="left", fill="both", expand=True)
        botoes = ttk.Frame(lado_direito)
        botoes.pack(side="bottom", fill="x", pady=(8, 0))
        ttk.Label(botoes, text="Evento selecionado:").pack(side="left")
        ttk.Button(botoes, text="Criar", command=self.criar_evento).pack(side="left", padx=4)
        ttk.Button(botoes, text="Finalizar", command=self.finalizar_evento).pack(side="left", padx=4)
        ttk.Button(botoes, text="Cancelar", command=self.cancelar_evento).pack(side="left", padx=4)
        self.tabela_eventos = self.criar_tabela(
            lado_direito, ["ID", "Data", "Destino", "Motorista", "Veículo", "Itens", "Status"])
        self.tabela_eventos.column("Destino", width=230)

    def cadastrar_evento(self):
        posicao_motorista = self.escolha_motorista.current()  # -1 se nada foi escolhido
        posicao_veiculo = self.escolha_veiculo.current()
        if self.campo_data.get() == "" or self.campo_destino.get() == "":
            messagebox.showerror("Erro", "Preencha a data e o destino.")
            return
        if posicao_motorista == -1 or posicao_veiculo == -1:
            messagebox.showerror("Erro", "Escolha um motorista e um veículo.")
            return
        motorista = self.motoristas[posicao_motorista]
        veiculo = self.veiculos[posicao_veiculo]
        evento = Evento(None, self.campo_data.get(), self.campo_destino.get(), motorista, veiculo)
        self.banco.salvar_evento(evento)
        self.campo_data.delete(0, "end")
        self.campo_destino.delete(0, "end")
        self.atualizar_tudo()

    def evento_selecionado(self):
        """Devolve o evento marcado na tabela, ou None se nenhum estiver marcado."""
        selecao = self.tabela_eventos.selection()
        if not selecao:
            messagebox.showinfo("Aviso", "Selecione um evento na tabela.")
            return None
        posicao = self.tabela_eventos.index(selecao[0])
        return self.eventos[posicao]

    def adicionar_item(self):
        evento = self.evento_selecionado()
        if evento is None:
            return
        posicao_material = self.escolha_material.current()
        if posicao_material == -1:
            messagebox.showerror("Erro", "Escolha um material.")
            return
        try:
            quantidade = int(self.campo_quantidade.get())
            item = ItemEntrega(None, quantidade, self.materiais[posicao_material])
            evento.adicionar_item(item)
        except ValueError as erro:
            messagebox.showerror("Erro", "Não foi possível adicionar o item. " + str(erro))
            return
        self.banco.salvar_item(evento, item)
        self.campo_quantidade.delete(0, "end")
        self.atualizar_tudo()

    def criar_evento(self):
        evento = self.evento_selecionado()
        if evento is None:
            return
        try:
            evento.criar()
        except ValueError as erro:
            messagebox.showerror("Erro", str(erro))
            return
        self.banco.atualizar_status(evento)
        self.atualizar_tudo()

    def finalizar_evento(self):
        evento = self.evento_selecionado()
        if evento is None:
            return
        try:
            evento.finalizar()
        except ValueError as erro:
            messagebox.showerror("Erro", str(erro))
            return
        self.banco.atualizar_status(evento)
        self.atualizar_tudo()

    def cancelar_evento(self):
        evento = self.evento_selecionado()
        if evento is None:
            return
        try:
            evento.cancelar()
        except ValueError as erro:
            messagebox.showerror("Erro", str(erro))
            return
        self.banco.atualizar_status(evento)
        self.atualizar_tudo()

    # ---------- Atualiza as tabelas e as listas de escolha ----------
    def atualizar_tudo(self):
        self.motoristas = self.banco.listar_motoristas()
        self.veiculos = self.banco.listar_veiculos()
        self.materiais = self.banco.listar_materiais()
        self.eventos = self.banco.listar_eventos()

        # Apaga as linhas antigas das tabelas
        for tabela in [self.tabela_motoristas, self.tabela_veiculos,
                       self.tabela_materiais, self.tabela_eventos]:
            for linha in tabela.get_children():
                tabela.delete(linha)

        for m in self.motoristas:
            self.tabela_motoristas.insert("", "end", values=(m.id, m.nome, m.cpf, m.cnh))
        for v in self.veiculos:
            self.tabela_veiculos.insert("", "end", values=(v.id, v.placa, v.modelo, v.capacidade))
        for m in self.materiais:
            self.tabela_materiais.insert("", "end", values=(m.id, m.nome, m.tipo, m.descricao))
        for e in self.eventos:
            self.tabela_eventos.insert("", "end", values=(
                e.id, e.data, e.destino, e.motorista.nome, e.veiculo.modelo,
                e.total_itens(), e.status))

        # Opções das listas de escolha da aba Eventos
        self.escolha_motorista["values"] = [m.nome for m in self.motoristas]
        self.escolha_veiculo["values"] = [v.modelo + " - " + v.placa for v in self.veiculos]
        self.escolha_material["values"] = [m.nome for m in self.materiais]
