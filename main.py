#pip install flask_sqlalchemy
# Permite a conexão da API com o banco de dados
# flask permite a criaçao de API com Python
# Response e Request -> Requisiçao 



from flask import Flask, Response, request
from flask_sqlalchemy import SQLAlchemy
import json
app = Flask('carros')

# Rastrerar modificações realizadas
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = True

#Configuração de conexão com banco de dados
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://root:Senai%40134@127.0.0.1/db_carros'

mybd = SQLAlchemy(app)

# Classe para definir o modelo dos dados que correspondem a tabela do banco de dados 
class Carros(mybd.Model): 
    __tablename__ = 'tb_carro'
    id_carro = mybd.Column(mybd.Integer, primary_key=True)
    marca = mybd.Column(mybd.String(100))
    modelo = mybd.Column(mybd.String(100))
    ano = mybd.Column(mybd.String(100))
    valor = mybd.Column(mybd.String(100))
    cor = mybd.Column(mybd.String(100))
    numero_vendas = mybd.Column(mybd.String(100))

    # Esse metodo to_json vai ser usado para converter o objeto em json 
    def to_json(self): 
        return {
            "id_carro": self.id_carro,
            "marca": self.marca,
            "modelo": self.modelo,
            "ano": self.ano,
            "valor": float(self.valor),
            "cor": self.cor,
            "numero_vendas": self.numero_vendas
        }
# -----------------------------------------------------
# METODO 1 - GET 
@app.route('/carros', methods = ['GET'])
def seleciona_carro(): 
    carro_selecionado = Carros.query.all()
    # Executa uma consulta no banco de dados (SELECT*FROM tb_carros)
    carro_json = [carro.to_json()
                  for carro in carro_selecionado]
    return gera_resposta(200, "Lista de Carros", carro_json)





# ------
# RESPOSTA PADRÃO 

# Dumps - Converte o dicionaro criado (body) em Json (json.dumps)



# METODO 2 - GET (POR ID)
@app.route('/carros/<id_carro_pam>', methods = ['GET'])
def seleciona_carro_id(id_carro_pam):
    carro_selecionado = Carros.query.filter_by(id_carro = id_carro_pam).first()
    # É COMO SE ESTIVESSE FAZENDO UM SELECT * FROM tb_carro WHERE id_carro = 1
    carro_json = carro_selecionado.to_json()

    return gera_resposta(200, "Lista de Carros", carro_json, 'Carro Encontrado!')

# METODO 3 - POST (ADICIONA UMA NOVA INFORMAÇÃO)
@app.route('/carros', methods = ['POST'])
def criar_carro():
    requisicao = request.get_json()
    try:
        carro = Carros(
            id_carro = requisicao['id_carro'],
            marca = requisicao['marca'],
            modelo = requisicao['modelo'],
            ano = requisicao ['ano'],
            valor = requisicao['valor'],
            cor = requisicao['cor'],
            numero_vendas = requisicao['numero_vendas']
            )
        mybd.session.add(carro)
        mybd.session.commit()
        return gera_resposta(201, carro.to_json(), 'Criado com sucesso!')
    
    except Exception as e:
        print('Erro', e)
        return gera_resposta(400,{}, 'Erro ao cadastrar!')



# METODO 4 - DELETE 
@app.route('/carros/<id_carro_pam>', methods = ['DELETE'])
def deleta_carro(id_carro_pam):
    carro = Carros.query.filter_by(id_carro = id_carro_pam).first()

    try:
        mybd.session.delete(carro)
        mybd.session.commit()
        return gera_resposta(200, carro.to_json(), "Deletando com sucesso!")
    except Exception as e:
        print('Erro', e)
        return gera_resposta(400, {}, "Erro ao dele")




# METODO 5 - PUT (ATUALIZA UM VALOR)
@app.route('/carros/<id_carro_pam>', methods = ['PUT'])
def atualiza_carro(id_carro_pam):
    carro = Carros.query.filter_by(id_carro = id_carro_pam).first()
    requisicao = request.get_json()
    try:
        if ('marca' in requisicao):
            carro.marca = requisicao ['marca']
        if('modelo' in requisicao):
            carro.modelo = requisicao['modelo']
        if ('ano' in requisicao):
            carro.ano = requisicao['ano']
        if ('valor' in requisicao):
            carro.valor = requisicao['valor']
        if('cor' in requisicao):
            carro.cor = requisicao['cor']
        if ('numero_vendas' in requisicao):
            carro.numero_vendas = requisicao['numero_vendas']
        mybd.session.add(carro)
        mybd.session.commit()
        
        return gera_resposta(201, carro.to_json(), 'Criado com sucesso!') 
    
    except Exception as e:
        print("Erro", e)
        return gera_resposta(400,{}, "Erro ao atualizar")
    
def gera_resposta(status, nome_do_conteudo, conteudo, mensagem=False):
    body = {}
    body['Lista de Carro'] = conteudo

    if(mensagem):
        body['mensagem'] = mensagem 

    return Response(json.dumps(body), status=status, mimetype='application//json')    

app.run(port=5000, host='localhost', debug=True)