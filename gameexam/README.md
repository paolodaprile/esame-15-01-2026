# Role-playing game
Scrivere un programma python che permetta di rappresentare un role-playing (video)game (rpg).

I moduli e le classi vanno sviluppati nel package *rpg*.
Non spostare o rinominare moduli e classi esistenti e non modificare le signature dei metodi.

In *main.py* viene fornito del semplice codice, da voi modificabile, che testa le funzionalità base.
Esso mostra esempi di uso dei metodi principali dei controlli richiesti.

Tutte le eccezioni, se non altrimenti specificato, sono di tipo *GameException* definito nel modulo *game*.


## R1: Componenti (6/17)
La classe *Game* nel modulo *game* rappresenta il videogioco.

La classe astratta *GameComponent* rappresenta un componente del gioco.
Un componente del gioco è identificato univocamente dal suo nome, ottenibile tramite la property:
- ```name(self) -> str```

Inoltre, la classe possiede delle **PROPERTY ASTRATTE** che rappresentano le statistiche del componente:
- ```attack(self) -> int``` attacco.
- ```defense(self) -> int``` difesa.
- ```health(self) -> int``` punti vita.

Ogni componente ha una rappresentazione in stringa, ottenibile tramite il metodo
```python
__str__(self) -> str:
```
e costituita dal suo nome e dai valori delle sue statistiche, separati da virgole (ad. es. *Guerriero,3,8,2*).

Infine ogni componente possiede una dimensione, ottenibile tramite il metodo:
```python
__len__(self) -> int:
```

La classe *Game* permette di definire due tipi di componenti: abilità e personaggi.

Il metodo
```python
create_ability(self, name: str, attack: int, defense: int, health: int) -> GameComponent
```
permette di definire un'abilità.
I metodo accetta come parametri il nome dell'abilità, e le rispettive statistiche (attacco, difesa, e punti vita).
Il metodo restituisce l'abilità creata.

Il metodo
```python
create_character(self, name: str, *abilities: str) -> GameComponent
```
permette di creare un personaggio.
Il metodo accetta il nome del personaggio, e un numero variabile di nomi di abilità che esso possiede.
Il metodo restituisce il personaggio creato.

Le statistiche di un personaggio dipendono dalle abilità che possiede.
I punti di attacco (e di difesa) sono pari al massimo tra quelli delle abilità che possiede, mentre i punti vita sono la somma di quelli delle abilità che possiede.
Il metodo lancia un'eccezione se al personaggio vengono attribute più di tre abilità.

La dimensione (```__len()__```) di una abilità è pari al numero di personaggi che la possiedono, mentre la dimensione (```__len()__```) di un personaggio è pari al numero di abilità che possiede.


## R2: Squadre (4/17)
La classe *Game* permette di definire un terzo tipo di componente: le squadre.

Il metodo
```python
create_team(self, name: str, characters: List[str], func: Callable[[List[int]], int] = None) -> GameComponent
```
della classe *Game* permette di creare una nuova squadra.
Accetta come parametri il nome della squadra, la lista dei nomi dei personaggi che la compongono (lo stesso personaggio può essere in più squadre) e una funzione di valutazione che permette di calcolare le statistiche della squadra.
Il metodo restituisce la squadra creata.

Data una statistica (attacco, difesa, o punti vita), la funzione di valutazione accetta come parametro una lista contenente i valori di quella statistica per ciascuno degli personaggi appartenenti alla squadra, e calcola i valore della statistica per la squadra.

La dimensione (```__len(self)__```) di una squadra è pari al numero di personaggi che la compongono.

Il metodo
```python
get_most_balanced_character(self, team_name: str) -> Tuple[str, int]
```
della classe *Game* accetta come parametro il nome di una squadra e restituisce una tupla che identifica il personaggio della squadra con le statistiche più bilanciate, il personaggio per cui la differenza tra il valore massimo e minimo delle sue statistiche (attacco, difesa, e punti vita) è minore.
La tupla restituita contiene il nome del personaggio, e il valore della differenza.

Il metodo
```python
get_component(self, name: str) -> GameComponent
```
della classe *Game* restituisce un componente del gioco dato il nome che lo identifica.

**ATTENZIONE**: quando il tipo dell'oggetto restituito da un metodo è **GameComponent**, la notazione include anche le classi figlie (**GameComponent** è astratto).


## R3: Campo di gioco (3/17)
Il metodo
```python
link(self, ch_name_1: str, ch_name_2: str) -> None:
```
della classe *Game* accetta come parametri i nomi di due personaggi e crea un collegamento *DIREZIONALE* tra di essi sul campo di gioco (dal primo al secondo personaggio).

Il metodo
```python
get_children(self, ch_name: str) -> Set[str]
```
della classe *Game* accetta come parametro il nome di un personaggio, e restituisce un set contenente i nomi dei personaggi che egli può raggiungere tramite un collegamento *DIREZIONALE*.

Il metodo
```python
get_parents(self, ch_name: str) -> Set[str]
```
della classe *Game* accetta come parametro il nome di un personaggio, e restituisce un set contenente i nomi dei personaggi che lo possono raggiungere tramite un collegamento *DIREZIONALE*.

Il metodo
```python
check_link(self, ch_name_1: str, ch_name_2: str) -> bool:
```
della classe *Game* accetta come parametri i nomi di due personaggi e restituisce **True** se esiste un collegamento *DIREZIONALE* che unisce il primo al secondo, altrimenti restituisce **False**.

## R4: Percorsi (4/17)
Il metodo
```python
find_path(self, ch_name_start: str, ch_name_end: str) -> Optional[Tuple[List[str], int]]
```
della classe *Game* accetta come parametri i nomi di due personaggi.
Se presente, il metodo restituisce un percorso che collega il primo al secondo, attraversando collegamenti *DIREZIONALI*.
Se non esiste un percorso, il metodo deve restituire ```None```.

Il percorso restituito è rappresentato da una tupla di due elementi.
Il primo elemento contiene la lista di nomi di personaggi per cui bisogna transitare per andare dal personaggio di partenza a quello di arrivo.
Il secondo elemento rappresenta la somma dei punti vita dei personaggi per cui si transita durante il percorso.

Se più percorsi sono possibili, è sufficiente restituirne uno qualsiasi.
