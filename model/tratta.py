from dataclasses import dataclass
from datetime import time

from model.stazione import Stazione


@dataclass
class Tratta:
    id : int
    id_stazione1 : int
    id_stazione2 : int
    distanza : int
    tipo : str
    durata : int
    anno : int

    def __str__(self):
        return f'[{self.id}] {self.id_stazione1} {self.id_stazione2}'

    def __repr__(self):
        return f'[{self.id}] {self.id_stazione1} {self.id_stazione2}'

    def __hash__(self):
        return hash(self.id)