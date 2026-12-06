# Classes do sistema Amv Eventos.
# Cada classe representa uma "coisa" do mundo real: motorista, veículo,
# material de cozinha, item de entrega e evento.


class Motorista:
    def __init__(self, id_motorista, nome, cpf, cnh):
        self.id = id_motorista
        self.nome = nome
        self.cpf = cpf
        self.cnh = cnh

    def cadastrar(self, nome, cpf, cnh):
        self.nome = nome
        self.cpf = cpf
        self.cnh = cnh

    def atualizar(self, nome=None, cpf=None, cnh=None):
        # Só muda o que foi informado
        if nome:
            self.nome = nome
        if cpf:
            self.cpf = cpf
        if cnh:
            self.cnh = cnh


class Veiculo:
    def __init__(self, id_veiculo, placa, modelo, capacidade):
        if capacidade <= 0:
            raise ValueError("A capacidade deve ser um número positivo.")
        self.id = id_veiculo
        self.placa = placa
        self.modelo = modelo
        self.capacidade = capacidade

    def cadastrar(self, placa, modelo, capacidade):
        if capacidade <= 0:
            raise ValueError("A capacidade deve ser um número positivo.")
        self.placa = placa
        self.modelo = modelo
        self.capacidade = capacidade

    def atualizar(self, placa=None, modelo=None, capacidade=None):
        if capacidade is not None and capacidade <= 0:
            raise ValueError("A capacidade deve ser um número positivo.")
        if placa is not None:
            self.placa = placa
        if modelo is not None:
            self.modelo = modelo
        if capacidade is not None:
            self.capacidade = capacidade


class MaterialCozinha:
    def __init__(self, id_material, nome, tipo, descricao):
        self.id = id_material
        self.nome = nome
        self.tipo = tipo
        self.descricao = descricao

    def cadastrar(self, nome, tipo, descricao):
        self.nome = nome
        self.tipo = tipo
        self.descricao = descricao

    def atualizar(self, nome=None, tipo=None, descricao=None):
        if nome:
            self.nome = nome
        if tipo:
            self.tipo = tipo
        if descricao:
            self.descricao = descricao


class ItemEntrega:
    def __init__(self, id_item, quantidade, material):
        if quantidade <= 0:
            raise ValueError("A quantidade deve ser positiva.")
        self.id = id_item
        self.quantidade = quantidade
        self.material = material  # um objeto MaterialCozinha

    def adicionar(self, qtd):
        if qtd <= 0:
            raise ValueError("A quantidade a ser adicionada deve ser positiva.")
        self.quantidade += qtd

    def remover(self, qtd):
        if qtd <= 0:
            raise ValueError("A quantidade a ser removida deve ser positiva.")
        if qtd > self.quantidade:
            raise ValueError("Não é possível remover mais itens do que a quantidade disponível.")
        self.quantidade -= qtd


class Evento:
    def __init__(self, id_evento, data, destino, motorista, veiculo, status="Pendente"):
        self.id = id_evento
        self.data = data            # texto, por exemplo "15/10/2026"
        self.destino = destino
        self.motorista = motorista  # um objeto Motorista
        self.veiculo = veiculo      # um objeto Veiculo
        self.status = status
        self.itens = []             # lista de objetos ItemEntrega

    def criar(self):
        if self.status != "Pendente":
            raise ValueError("Só é possível criar um evento que está Pendente.")
        self.status = "Criado"

    def finalizar(self):
        if self.status != "Criado":
            raise ValueError("Só é possível finalizar um evento que está Criado.")
        self.status = "Finalizado"

    def cancelar(self):
        if self.status == "Finalizado" or self.status == "Cancelado":
            raise ValueError("Este evento já foi encerrado e não pode ser cancelado.")
        self.status = "Cancelado"

    def adicionar_item(self, item):
        if self.status == "Finalizado" or self.status == "Cancelado":
            raise ValueError("Não é possível adicionar itens a um evento encerrado.")
        self.itens.append(item)

    def total_itens(self):
        total = 0
        for item in self.itens:
            total += item.quantidade
        return total
