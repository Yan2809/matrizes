import matplotlib.pyplot as plt


def mostra_matriz(matriz):
    for linha in matriz:
        print(linha)
    return

def elementos_matriz(matriz):
    for i in range(len(matriz)):
        for j in range(len(matriz[0])):
            print(f"matriz[{i}][{j}] = {matriz[i][j]}")
    return

def cria_matriz(linhas, colunas):
    matriz = []
    for i in range(linhas):
        lista = []
        for j in range(colunas):
            lista.append(i)
        matriz.append(lista)
    return matriz

def cria_matriz_sequencial(linhas, colunas):
    contador = 0

    matriz = []
    for i in range(linhas):
        lista = []
        for j in range(colunas):
            lista.append(contador + 1)
            contador += 1
        matriz.append(lista)
    return matriz

def imagem(matriz):
    plt.imshow(matriz,'hot')
    plt.colorbar()
    plt.show()
    return

def cria_diagonal_ruim(linhas, colunas):
    diagonal = cria_matriz(linhas, colunas)
    for i in range(len(diagonal)):
        for j in range(len(diagonal[0])):
            if i == j:
                diagonal[i][j] = 1
    return diagonal

def cria_diagonal_boa(linhas, colunas):
    diagonal = cria_matriz(linhas, colunas)
    for i in range(len(diagonal)):
        diagonal[i][i] = 1
    return diagonal

def contra_diagonal_ruim(linhas, colunas):
    contra = cria_matriz(linhas, colunas)
    for i in range(linhas):
        for j in range(colunas):
            if i + j == len(contra) - 1:
                contra[i][j] = 1
    return contra

def contra_diagonal_boa(linhas, colunas):
    contra = cria_matriz(linhas, colunas)
    for i in range(linhas):
        # contra[i][len(contra)-i-1] = 1 (CORRETO MAS PODE PREJUDICAR NA LEITURA DO CÓDIGO)
        j = len(contra) - i - 1
        contra[i][j] = 1
    return contra

def cria_xadrez_ruim(linhas, colunas):
    xadrez = cria_matriz(linhas, colunas)
    for i in range(len(xadrez)):
        for j in range(len(xadrez[0])):
            if i % 2 == 0:
                if j % 2 == 0:
                    xadrez[i][j] = 0
                else:
                    xadrez[i][j] = 1
            else:
                if j % 2 == 0:
                    xadrez[i][j] = 1
                else:
                    xadrez[i][j] = 0
    return xadrez

def cria_xadrez_bom(linhas, colunas):
    xadrez = cria_matriz(linhas, colunas)
    for i in range(len(xadrez)):
        for j in range(len(xadrez[0])):
            if i % 2 == j % 2:
                xadrez[i][j] = 0
            else:
                xadrez[i][j] = 1
    return xadrez

def inverter_lista(lista):
    ultimo = len(lista) - 1
    for i in range(len(lista)//2):
        aux = lista[i]
        lista[i] = lista[ultimo - i]
        lista[ultimo - i] = aux
        print(lista)
    return lista

def transpor_matriz(matriz):
    for i in range(len(matriz)):
        for j in range(i, len(matriz[0])):
            aux = matriz[i][j]
            matriz[i][j] = matriz[j][i]
            matriz[j][i] = aux
            print(matriz)
    return matriz

matriz = cria_matriz_sequencial(4, 4)
imagem(matriz)
transpor_matriz(matriz)
print(f"Matriz transposta: {matriz}")
imagem(matriz)



def trigonal_superior_ruim():
    matriz = cria_matriz(10, 10)
    for i in range(len(matriz)):
        for j in range(len(matriz[0])):
            if j >= i:
                matriz[i][j]=1
    return matriz

def trigonal_superior_bom():
    matriz = cria_matriz(10, 10)
    for i in range(len(matriz)):
        for j in range(i, len(matriz[0])):
            matriz[i][j] = 1
    return matriz