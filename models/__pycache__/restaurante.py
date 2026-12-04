from avaliacao import Avaliacao

#apara alterar rapidamente use o atalho ctrl +f e seleciona a aba de baixo assim consegue alterar varios metodos com o mesmo nome de uma vez 
class Restaurante:
    restaurantes = []

    def __init__(self, _nome, categoria):
        self.nome = _nome.title()
        self.categoria = categoria
        self._ativo = False
        self._avaliacao = []
        Restaurante.restaurantes.append(self)
    
    def __str__(self): #self significa o que está alocado 
        return f'{self.nome} | {self.categoria}' 

    @classmethod
    def listar_restaurantes(cls):
        print(f'{'Nome do restaurante'.ljust(25)} | {'Categoria'.ljust(24)} |{'Avalição'.ljust(25)} | {'Status'}')
        for restaurante in cls.restaurantes:
            print(f'{restaurante.nome.ljust(25)} |{restaurante.categoria.ljust(25)} | {str(restaurante.media_avaliacao).ljust(25)} | {restaurante.ativo}' )

    @property
    def ativo(self):
        return '☑' if self._ativo else '☒' 

    def alternar_status(self): #metodos para os objetos 
        self._ativo = not self._ativo

    def receber_avaliacao(self, cliente, nota):
        nova_avaliacao = Avaliacao(cliente, nota)
        self._avaliacao.append(nova_avaliacao)

    @property
    def media_avaliacao(self):
            if not self._avaliacao:
                return '-'

            soma_notas = sum(avaliacao._nota for avaliacao in self._avaliacao)
            quantidade_notas = len(self._avaliacao)

            return round(soma_notas / quantidade_notas, 1)

restaurante_mushu = Restaurante('Muschu', "Chinesa")

restaurante_mushu.receber_avaliacao('jiro', 2)
restaurante_mushu.receber_avaliacao('eva', 5)
restaurante_mushu.receber_avaliacao('musub', 4)
restaurante_mushu.receber_avaliacao('hanabi', 3)

restaurante_mushu.alternar_status()

restaurante_config = Restaurante('Config', "Lanchonete")

restaurante_config.receber_avaliacao('Maria', 5)
restaurante_config.receber_avaliacao('Joao', 4)
restaurante_config.receber_avaliacao('Ana', 5)

Restaurante.listar_restaurantes()