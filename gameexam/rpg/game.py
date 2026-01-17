from abc import ABC, abstractmethod
from typing import Callable, List, Tuple, Set, Optional


class GameException(Exception):
    pass


class GameComponent(ABC):
    def __init__(self, name):
        self._name=name
    
    @property
    def name(self) -> str:
        return self._name

    @property
    @abstractmethod
    def attack(self) -> int:
        pass

    @property
    @abstractmethod
    def defense(self) -> int:
        pass

    @property
    @abstractmethod
    def health(self) -> int:
        pass

class Ability(GameComponent):
    def __init__(self, name, attack, defense, health):
        super().__init__(name)
        self._attack=attack
        self._defense=defense
        self._health=health
        self._characters=[]
        
    def add_character(self, character):
        self._characters.append(character)

    @property
    def characters(self):
        return self._characters

    @property
    def attack(self)->int:
        return self._attack

    @property
    def defense(self)->int:
        return self._defense

    @property
    def health(self)->int:
        return self._health

    def __repr__(self):
        return (f'{self._name},{self._attack},{self._defense},{self._health}')

    def __len__(self):
        return len(self._characters)

class Character(GameComponent):
    def __init__(self, name, *abilities):
        super().__init__(name)
        self._abilities=abilities
        if len(abilities)>3:
            raise GameException(f'Too many abilities for character')

    @property
    def abilities(self):
        return self._abilities

    @property
    def attack(self)->int:
        return max([a.attack for a in self._abilities])
    
    @property
    def defense(self)->int:
        return max([a.defense for a in self._abilities])

    @property
    def health(self)->int:
        return sum([a.health for a in self._abilities])

    def __len__(self):
        return len(self._abilities)

    def __repr__(self):
        return (f'{self.name},{self.attack},{self.defense},{self.health}')
    
class Team(GameComponent):
    def __init__(self, name, characters, func):
        super().__init__(name)
        self._characters=characters
        self._func=func
    
    @property
    def characters(self):
        return self._characters

    @property
    def attack(self)->int:
        return round(self._func([c.attack for c in self._characters]))

    @property
    def defense(self)->int:
        return round(self._func([c.defense for c in self._characters]))

    @property
    def health(self)->int:
        return round(self._func([c.health for c in self._characters]))
     
    def __len__(self):
        return len(self._characters)

class Game:
    def __init__(self) -> None:
        self._components={}
        self._connections={}

    def connect(self, ch_name1, ch_name2 ):
        self._connections[ch_name1]=ch_name2

    @property
    def connected(self):
        return self._connections

    # R1
    def create_ability(self, name: str, attack: int, defense: int, health: int) -> GameComponent:
        ability=Ability(name, attack, defense, health)
        self._components[name]=ability
        return ability

    def create_character(self, name: str, *abilities: str) -> GameComponent:
        ability=[self._components[a] for a in abilities]
        character=Character(name, *ability)
        self._components[name]=character
        for a in ability:
            a.add_character(character)
        return character
    
    # R2
    def create_team(self, name: str, characters: List[str], func: Callable[[List[int]], int] = None) -> GameComponent:
        team=Team(name, [self._components[c] for c in characters], func)
        self._components[name]=team
        return team
    
    def get_most_balanced_character(self, team_name: str) -> Tuple[str, int]:
        pass
        

    def get_component(self, name: str) -> GameComponent:
        return self._components[name]

    # R3
    def link(self, ch_name_1: str, ch_name_2: str) -> None:
        pass

    def get_children(self, ch_name: str) -> Set[str]:
        pass
    
    def get_parents(self, ch_name: str) -> Set[str]:
        pass
    
    def check_link(self, ch_name_1: str, ch_name_2: str) -> bool:
        pass

    # R4
    def find_path(self, ch_name_start: str, ch_name_end: str) -> Optional[Tuple[List[str], int]]:
        pass
