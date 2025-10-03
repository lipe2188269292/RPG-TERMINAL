
loja_carros = {
    'mercedes':{
        'valor': 200.000,
        'cor': 'verde',
        },
    'BMW':{
        'valor': 400.000,
        'cor': 'preto',
        },
}


for k,v in loja_carros.items():
      loja_carros.get(k)['valor']*=1.15
print(loja_carros)
{'mercedes': {'valor': 229.99999999999997, 'cor': 'verde'}, 'BMW': {'valor': 459.99999999999994, 'cor': 'preto'}}

[ ]
loja_fruta = {
    'melancia': 3.00,
    'pitaya': 14.00,
    'mandioca': 4.00,
}


#função get
preco_mandioca = loja_fruta.get('mandioca',{})
print('Mandioca:', preco_mandioca)


#função update: metodo usado para atualizar os valores
loja_fruta.update({'Mandioca': 4.0,'Siriguela': 5})
print(loja_fruta,'#Siriguela adicionado')


#remover um dado do dicionario
loja_fruta.pop('Siriguela')
print(loja_fruta,'#Siriguela removida')

#função itens: metodo de leitura de um dicionario
for chave, valor in loja_fruta.items():
  print(f'key:{chave}: value:{valor}')
Mandioca: 4.0
{'melancia': 3.0, 'pitaya': 14.0, 'mandioca': 4.0, 'Mandioca': 4.0, 'Siriguela': 5} #Siriguela adicionado
{'melancia': 3.0, 'pitaya': 14.0, 'mandioca': 4.0, 'Mandioca': 4.0} #Siriguela removida
key:melancia: value:3.0
key:pitaya: value:14.0
key:mandioca: value:4.0
key:Mandioca: value:4.0
RPG_Terminal


[ ]
player = {
    '1':{
          'nome':'Nilson',
          'idade': 24,
          'ryos': 320.50,
          'classe': 'Mago',
          'familia': 'Loki',
          'habilidades': {
              'ataque': 10,
              'defesa': 1,
              'vida': 10,
          },
          'nivel': 100,
          'xp': 0,
          'equipamento': []
    },
    '2': {
        'nome': 'Apollo',
        'idade': 16,
        'ryos': 0.0,
        'classe': 'Guerreiro',
        'familia': 'Zeus',
        'habilidades': {
            'ataque': 23,
            'defesa': 1,
            'vida': 1,
        },
        'nivel': 25,
        'xp': 0,
        'equipamentos': [0]

    },
    '2': {}
}


equipamentos = {
    '1':{
        'nome': 'Espada de madeira',
        'classe': 'Guerreiro',
        'habilidades': {
            'ataque': 1,
            'defesa': 1,
            'vida': 0,
        },
            },

   '2':{
        'nome': 'Livro velho',
        'classe': 'Mago',
        'nivel': 1,
        'habilidades': {
            'ataque': 1,
            'defesa': 0,
            'vida': 1,
        },
           },
    '3':{
        'nome': 'Arco de madeira',
        'classe': 'Arqueiro',
        'nivel': 1,
        'habilidades': {
            'ataque': 2,
            'defesa': 0,
            'vida': 0,
        }
    }
}

[ ]
#Exericicos

loja_comidas ={
    'laranja baiana':{
        'valor': 4.00,
    },
    'maca verde':{
        'valor': 5.00,
    },
    'coco verde':{
        'valor': 2.00,
    },
}

for k,v in loja_comidas.items():
  loja_comidas.get(k)['valor']*1.2
print(loja_comidas)

loja_comidas.update({'Mexerica': 4.00})
print(loja_comidas,'#Mexirica adicionada')

for chave, valor in loja_comidas.items():
  print(f"key:{chave}: value:'{valor}")

loja_comidas.pop('maca verde')
print(loja_comidas, '#Maca verde removida')
{'laranja baiana': {'valor': 4.0}, 'maca verde': {'valor': 5.0}, 'coco verde': {'valor': 2.0}}
{'laranja baiana': {'valor': 4.0}, 'maca verde': {'valor': 5.0}, 'coco verde': {'valor': 2.0}, 'Mexerica': 4.0} #Mexirica adicionada
key:laranja baiana: value:'{'valor': 4.0}
key:maca verde: value:'{'valor': 5.0}
key:coco verde: value:'{'valor': 2.0}
key:Mexerica: value:'4.0
{'laranja baiana': {'valor': 4.0}, 'coco verde': {'valor': 2.0}, 'Mexerica': 4.0} #Maca verde removida
Produtos pagos do Colab - Cancelar contratos
