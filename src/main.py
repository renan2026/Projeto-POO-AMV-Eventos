# Arquivo que inicia o sistema. Para rodar, na pasta do projeto:
#     python src/main.py

from banco_dados import BancoDados
from interface import Aplicacao

banco = BancoDados("amv_eventos.db")

# Na primeira vez o banco está vazio: cadastra alguns dados de exemplo
if len(banco.listar_motoristas()) == 0:
    banco.inserir_dados_exemplo()

janela = Aplicacao(banco)
janela.mainloop()
