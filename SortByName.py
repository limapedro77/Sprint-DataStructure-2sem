listaDispositivos = []


def mergeSort(lista):
    if len(lista) <= 1:
        return lista

    meio = len(lista) // 2
    esquerda = mergeSort(lista[:meio])
    direita = mergeSort(lista[meio:])

    return merge(esquerda, direita)

def merge(esquerda, direita):
    resultado = []
    i = j = 0

    while i < len(esquerda) and j < len(direita):
        if esquerda[i].nome.lower() <= direita[j].nome.lower():
            resultado.append(esquerda[i])
            i += 1
        else:
            resultado.append(direita[j])
            j += 1

    resultado.extend(esquerda[i:])
    resultado.extend(direita[j:])
    return resultado

def sortAndList():
    global listaDispositivos
    listaDispositivos = mergeSort(listaDispositivos)
    for dispositivo in listaDispositivos:
        print(dispositivo)
        
    

class Dispositivo():
    def __init__(self, nome, estado, descricao, id, consumo=0):
        self._nome = nome
        self._estado = estado
        self._descricao = descricao
        self._consumo = consumo
        self._id = id
        listaDispositivos.append(self)
 
    def __str__(self):
        return f"{self._nome} (ID: {self._id}) - {self._estado} - {self._descricao} - Consumo: {self._consumo}W"
 
    @property
    def nome(self):
        return self._nome
   
    @property
    def estado(self):
        return self._estado
   
    @property
    def descricao(self):
        return self._descricao
 
    @property
    def id(self):
        return self._id
 
 
microondas = Dispositivo("Microondas", "Desligado", "Microondas de 20L", 1, 800)
geladeira = Dispositivo("Geladeira", "Ligado", "Geladeira Frost Free", 2, 150)
arcondicionado = Dispositivo("Ar-Condicionado", "Desligado", "Ar-Condicionado Split 12000 BTUs", 3, 1200)
televisao = Dispositivo("Televisão", "Ligado", "Smart TV 55 polegadas", 4, 100)
lampada = Dispositivo("Lâmpada", "Ligado", "Lâmpada LED 9W", 5, 9)
frigobar = Dispositivo("Frigobar", "Desligado", "Frigobar 25L", 77, 10)

sortAndList()
