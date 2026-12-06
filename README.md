# Amv Eventos

![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![Paradigma](https://img.shields.io/badge/Paradigma-POO-1F3A5F)
![Interface](https://img.shields.io/badge/Interface-Tkinter-E0A23B)
![Banco](https://img.shields.io/badge/Banco-SQLite-003B57?logo=sqlite&logoColor=white)
![Status](https://img.shields.io/badge/Status-Conclu%C3%ADdo-2E8B57)

Sistema desktop em Python, desenvolvido com **Programação Orientada a Objetos**, para organizar a logística de entrega de materiais de cozinha em eventos: motoristas, veículos, materiais, itens de entrega e o andamento de cada evento. Tem **interface gráfica** (Tkinter) e guarda os dados em um **banco SQLite**.

> Projeto acadêmico da disciplina de Programação Orientada a Objetos.

![Tela de eventos](docs/evidencias/gui_eventos.png)

---

## Sumário

- [Sobre o projeto](#sobre-o-projeto)
- [Funcionalidades](#funcionalidades)
- [Diagrama de classes](#diagrama-de-classes)
- [Base de dados](#base-de-dados)
- [Estrutura do repositório](#estrutura-do-repositório)
- [Como executar](#como-executar)
- [Testes](#testes)
- [Conceitos de POO aplicados](#conceitos-de-poo-aplicados)
- [Tecnologias e bibliotecas](#tecnologias-e-bibliotecas)
- [Equipe](#equipe)
- [Documentação](#documentação)

---

## Sobre o projeto

Eventos que dependem de estrutura de cozinha precisam que panelas, utensílios e equipamentos cheguem ao local certo, na quantidade certa e no dia combinado. Quando esse controle é feito à mão, é fácil perder informações como qual motorista ficou responsável, qual veículo foi usado e o que foi enviado.

O **Amv Eventos** reúne essas informações em um só lugar. Cada evento registra data, destino, motorista, veículo e a lista de itens transportados, além de um status que acompanha o seu andamento. Tudo é feito pela interface gráfica e fica salvo no banco de dados.

## Funcionalidades

| Classe | O que faz |
|---|---|
| `Motorista` | Cadastra e atualiza nome, CPF e CNH. Na atualização, só os campos informados são alterados. |
| `Veiculo` | Cadastra e atualiza placa, modelo e capacidade. Recusa capacidade zero ou negativa. |
| `MaterialCozinha` | Cadastra e atualiza nome, tipo e descrição dos materiais transportados. |
| `ItemEntrega` | Associa um material a uma quantidade; permite adicionar e remover unidades, com validação. |
| `Evento` | Reúne data, destino, motorista, veículo e itens; controla o status do evento. |
| `BancoDados` | Salva e lê os objetos no banco SQLite. |
| `Aplicacao` | Janela principal, com as abas Eventos, Motoristas, Veículos e Materiais. |

### Ciclo de vida do evento

```
Pendente ──criar()──► Criado ──finalizar()──► Finalizado
    │                    │
    └────cancelar()──────┴────cancelar()────► Cancelado
```

Transições fora dessa ordem (por exemplo, finalizar um evento cancelado) são recusadas com uma mensagem de erro.

## Diagrama de classes

![Diagrama de classes](docs/diagrama_de_classes.png)

O arquivo editável está em [`docs/diagrama_de_classes.drawio`](docs/diagrama_de_classes.drawio) (abra em [app.diagrams.net](https://app.diagrams.net)).

| Relação | Multiplicidade | Significado |
|---|---|---|
| Motorista e Evento | 1 para 0..* | Um motorista pode conduzir vários eventos. |
| Veiculo e Evento | 1 para 0..* | Um veículo pode ser usado em vários eventos. |
| Evento e ItemEntrega (agregação) | 1 para 0..* | Um evento reúne vários itens de entrega. |
| ItemEntrega e MaterialCozinha | 0..* para 1 | Cada item se refere a um material. |
| Aplicacao e BancoDados | 1 | A janela usa o banco para salvar e ler os dados. |

## Base de dados

O banco SQLite fica no arquivo `amv_eventos.db`, na raiz do projeto. Ele é criado automaticamente na primeira execução, já com alguns dados de exemplo.

| Tabela | Colunas |
|---|---|
| `motoristas` | id, nome, cpf, cnh |
| `veiculos` | id, placa, modelo, capacidade |
| `materiais` | id, nome, tipo, descricao |
| `eventos` | id, data, destino, status, motorista_id, veiculo_id |
| `itens_entrega` | id, evento_id, material_id, quantidade |

Para começar do zero, basta apagar o arquivo `amv_eventos.db`.

## Estrutura do repositório

```
Projeto-POO-AMV-Eventos/
├── src/
│   ├── main.py            # Inicia o sistema
│   ├── modelos.py         # As 5 classes do sistema
│   ├── banco_dados.py     # Classe BancoDados (SQLite)
│   ├── interface.py       # Classe Aplicacao (Tkinter)
│   └── teste_sistema.py   # Testes automáticos
├── docs/
│   ├── diagrama_de_classes.png               # Diagrama exportado (imagem)
│   ├── diagrama_de_classes.drawio            # Arquivo editável do draw.io
│   ├── evidencias/                           # Capturas de tela do sistema
│   └── Relatorio_Projeto_POO_Amv_Eventos.pdf # Relatório do projeto
├── .gitignore
└── README.md
```

## Como executar

**Pré-requisito:** Python 3 instalado. O projeto usa apenas a biblioteca padrão, então não há nada para instalar.

```bash
# 1. Clone o repositório
git clone https://github.com/renan2026/Projeto-POO-AMV-Eventos.git

# 2. Entre na pasta
cd Projeto-POO-AMV-Eventos

# 3. Execute
python src/main.py
```

> No Linux e no macOS, use `python3` no lugar de `python`. Em algumas distribuições Linux o Tkinter vem em um pacote separado (`sudo apt install python3-tk`).

## Testes

```bash
python src/teste_sistema.py
```

São 6 testes, que conferem as validações, as mudanças de status e a gravação no banco (em um banco temporário, na memória).

## Conceitos de POO aplicados

- **Classes e objetos:** cada entidade do problema é uma classe.
- **Associação:** `Evento` referencia `Motorista` e `Veiculo`; `ItemEntrega` referencia `MaterialCozinha`.
- **Agregação:** `Evento` mantém uma lista de `ItemEntrega`.
- **Herança:** a janela `Aplicacao` herda de `tk.Tk`.
- **Encapsulamento de regras:** cada classe valida os próprios dados (capacidade, quantidade, status).
- **Tratamento de exceções:** as classes usam `raise ValueError`, e a interface usa `try`/`except` para mostrar o erro ao usuário.
- **Separação em arquivos:** classes, banco de dados e interface ficam em arquivos diferentes.

## Tecnologias e bibliotecas

| Tecnologia | Uso |
|---|---|
| Python 3 | Implementação do sistema |
| `tkinter` / `ttk` | Interface gráfica |
| `sqlite3` | Banco de dados |
| `unittest` | Testes automáticos |
| UML e draw.io | Modelagem e desenho do diagrama de classes |
| Git e GitHub | Versionamento e colaboração |

## Equipe

| Integrante | Responsabilidade |
|---|---|
| **João** | Classes, banco de dados e testes; na interface, a ligação da tela com o banco (revisado por toda a equipe) |
| **David** | Diagrama de classes; na interface, a janela principal e as abas Motoristas, Veículos e Materiais (revisado por toda a equipe) |
| **Renan** | Relatório e documentação do repositório; na interface, a aba Eventos |

O repositório foi construído em conjunto pelos três integrantes.

## Documentação

- [Relatório do projeto (PDF)](docs/Relatorio_Projeto_POO_Amv_Eventos.pdf)
- [Diagrama de classes](docs/diagrama_de_classes.png)
- [Evidências (capturas de tela)](docs/evidencias/)
