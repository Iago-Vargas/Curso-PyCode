# str - string
# int - inteiro
# float - números decimais
# boolean = true (1) or false (0)
# So pelo fato de estar com '' o python já entende que é uma string, o mesmo serve para . e números, por nao ser tipada ele tem alto entendimento

nome = 'Iago'
idade = 22
preco = 2.99
maior_de_idade = True

print('Meu nome é', nome,', Tenho',idade, 'de idade')
print('O preço da banana é:', preco)

if maior_de_idade == True:
    print(nome,'É maior de idade')
else:
    print(nome,"É menor de idade")