import os

restaurantes = [{'nome': 'Praça', 'categoria': 'Japonesa', 'ativo':False}, 
                {'nome': 'Gendai', 'categoria': 'Japonesa', 'ativo':True},
                {'nome': 'Outback', 'categoria': 'Churrascaria', 'ativo': False}] #Dicionários em uma lista


def exibir_nome_programa():
    print("""     
      
      丂闩乃龱尺 㠪乂尸尺㠪丂丂

       """) 

def exibir_funcoes():
    print('1. CADASTRAR RESTAURANTE')
    print('2. LISTAR RESTAURANTE')
    print('3. ALTERNAR ESTADO DO RESTAURANTE')
    print('4. SAIR \n')

#print(f"Você escolheu a opção {opcao_escolhida} ") 
def finalizar_app(): 
    exibir_subtitulos('FINALIZANDO APP...')

def voltar_ao_menu_principal():
    input('Pressione ENTER para voltar ao menu principal... \n')
    main()

def opcao_invalida():
    print('Opção inválida, tente novamente \n')
    voltar_ao_menu_principal()

def exibir_subtitulos(texto):
    os.system('cls')
    linha = '*' * len(texto)
    print(linha)
    print(texto)
    print(linha)
    print()

def cadastrar_novo_restaurante():
    ''' #DocString
    Essa função cadastra um novo restaurante
    
    Input: Nome do restaurante e categoria
    Output: Adiciona o restaurante na lista de restaurantes

    '''
    exibir_subtitulos('CADASTRAR NOVO RESTAURANTE' )

    nome_restaurante = input('Digite o nome do restaurante: ')
    categoria = input(f'Digite a categoria do restaurante {nome_restaurante}:  ')
    dados_restaurante = {'nome': nome_restaurante, 'categoria': categoria, 'ativo': False} #quando cria um restaurante, ele nn é ativo
    restaurantes.append(dados_restaurante)

    print(f' Restaurante: {nome_restaurante} cadastrado com sucesso! \n')

    voltar_ao_menu_principal()

def listar_restaurantes():
    '''Essa função lista os restaurantes cadastrados'''
    exibir_subtitulos('LISTA DE RESTAURANTES ')

    print(f'{" NOME".ljust(20)}  {"CATEGORIA".ljust(20)}  STATUS')

    for restaurante in restaurantes:
        nome_restaurante = restaurante['nome']
        categoria = restaurante['categoria']
        ativo = restaurante['ativo'] 

        print(f' {nome_restaurante.ljust(20)} {categoria.ljust(20)} {'Ativo' if ativo else 'Inativo'}')

    voltar_ao_menu_principal()

def alternar_estado_restaurante():
    '''Essa função alterna o estado do restaurante'''
    exibir_subtitulos('ALTERNAR ESTADO DO RESTAURANTE ')

    nome_restaurante = input('Digite o nome do restaurante que deseja alternar o estado: ')
    restaurante_encontrado = False

    for restaurante in restaurantes:
        if nome_restaurante == restaurante['nome']:
            restaurante_encontrado = True
            restaurante['ativo'] = not restaurante['ativo']
            mensagem = f'O restaurante {nome_restaurante} foi ativado com sucesso!' if restaurante['ativo'] else f'O restaurante {nome_restaurante} foi desativado com sucesso!'
            print(mensagem)

    if not restaurante_encontrado:
        print(f'O restaurante {nome_restaurante} não foi encontrado!')

    voltar_ao_menu_principal()

def exibir_opcoes():
    try: 
        opcao_escolhida = int (input('Escolha uma opção: '))

        if opcao_escolhida == 1:
            cadastrar_novo_restaurante()
        elif opcao_escolhida == 2:
            listar_restaurantes()
        elif opcao_escolhida == 3:
            alternar_estado_restaurante()
        elif opcao_escolhida == 4:
            finalizar_app()
        else:
            opcao_invalida()       
    except:
        opcao_invalida()

def main():
    os.system('cls')     
    exibir_nome_programa()
    exibir_funcoes()
    exibir_opcoes()
 
if __name__ == '__main__':
    main()