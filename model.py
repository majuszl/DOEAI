import fdb
class Usuario:
    def __init__(self, id_usuario, nome, e_mail, senha, cnpj, categoria, descricao_da_causa, cep, chave_pix, num_agencia, num_conta, nome_banco, endereco, complemento, nome_resp, telefone, site_url, facebook, instagram, cidade, aprovada):
        self.id_usuario = id_usuario
        self.nome = nome
        self.e_mail = e_mail
        self.senha = senha
        self.cnpj = cnpj
        self.categoria = categoria
        self.descricao_da_causa = descricao_da_causa
        self.cep = cep
        self.chave_pix = chave_pix
        self.num_agencia = num_agencia
        self.num_conta = num_conta
        self.nome_banco = nome_banco
        self.endereco = endereco
        self.complemento = complemento
        self.nome_resp = nome_resp
        self.telefone = telefone
        self.site_url = site_url
        self.facebook = facebook
        self.instagram = instagram
        self.cidade = cidade
        self.aprovada = aprovada

import fdb
class Doacoes:
    def __init__(self, id_doacoes, valor, data_doacao, id_usuario, id_ong):
        self.id_doacoes = id_doacoes
        self.valor = valor
        self.data_doacao = data_doacao
        self.id_usuario = id_usuario
        self.id_ong = id_ong

class Projeto:
    def __init__(self, id_projeto, data_projeto, descricao):
        self.id_projeto = id_projeto
        self.data_projeto = data_projeto
        self.descricao = descricao
