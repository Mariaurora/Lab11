import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self.G = nx.Graph()

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        # TODO
        self.G.clear()

        #cotruisco i nodi
        stazioni = DAO.get_stazioni(year)
        dizionario_stazioni = {}
        for stazione in stazioni:
            self.G.add_node(stazione)
            dizionario_stazioni[stazione.id] = stazione


        #aggiungo gli archi
        tratte = DAO.get_tratte(year)
        for tratta in tratte :
           s1 = dizionario_stazioni[tratta.id_stazione1]
           s2= dizionario_stazioni[tratta.id_stazione2]
           self.G.add_edge(s1,s2)




    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        return list(self.G.nodes())



    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        # TODO
        return self.G.degree(node)

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        # TODO
        return nx.number_connected_components(self.G)

    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """
        #METODO RICORSIVO DFS
        visitati = set()  # tengo traccia dei nodi già visitati
        elenco_nodi = []  # lista che terrà in ordine i nodi dell'albero di visite

        def ricorsione(nodo):
            # segno di aver visitato il nodo
            visitati.add(nodo)
            elenco_nodi.append(nodo)
            for vicino in self.G.neighbors(nodo):
                if vicino not in visitati:
                    ricorsione(vicino)

        # parte la ricorsione
        ricorsione(start)
        elenco_nodi.remove(start)
        return elenco_nodi

    #METODO networkx dfs_tree
    def get_reachable_dfs_tree(self, start):
        albero = nx.dfs_tree(self.G, start) #restituisce un nuovo grafo
        elenco_nodi = list(albero.nodes())
        elenco_nodi.remove(start)
        return elenco_nodi


