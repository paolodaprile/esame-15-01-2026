from rpg.game import Game, GameException


def main():
    print("----------------- R1 -----------------")
    g1 = Game()

    perception = g1.create_ability("Perception", 1, 8, 3)
    print(perception.name)                                              # Perception
    print([perception.attack, perception.defense, perception.health])   # [1, 8, 3]
    print(len(perception))                                              # 0
    print(str(perception))                                              # Perception,1,8,3

    agility = g1.create_ability("Agility", 3, 2, 9)
    print(agility.name)                                         # Agility
    print([agility.attack, agility.defense, agility.health])    # [3, 2, 9]
    print(len(agility))                                         # 0
    print(str(agility))                                         # Agility,3,2,9

    ch1 = g1.create_character("Ch1", "Perception", "Agility")
    print(ch1.name)                                 # Ch1
    print([ch1.attack, ch1.defense, ch1.health])    # [3, 8, 12]
    print(len(ch1))                                 # 2
    print([len(perception), len(agility)])          # [1, 1]
    print(str(ch1))                                 # Ch1,3,8,12

    g1.create_ability("Persuade", 3, 2, 9)
    g1.create_ability("Melee", 5, 1, 1) 
    try:
        g1.create_character("Ch0", "Perception", "Agility", "Persuade", "Melee")
        print("[Error] Too many abilities for character not detected")
    except GameException:
        print("Correctly detected: Too many abilities for character")  # Correctly detected: Too many abilities for character

    print("----------------- R2 -----------------")
    g1.create_character("Ch2", "Persuade")
    team1 = g1.create_team("Team1", ["Ch1", "Ch2"], lambda x: sum(x))
    print(team1.name)                                   # Team1
    print([team1.attack, team1.defense, team1.health])  # [6, 10, 21]
    print(len(team1))                                   # 2

    print(g1.get_component("Melee").name)    # Melee
    print(g1.get_component("Ch2").name)      # Ch2
    print(g1.get_component("Team1").name)    # Team1

    print(g1.get_most_balanced_character("Team1"))  # ('Ch2', 7)

    print("----------------- R3 -----------------")
    g1.create_character("Ch3", "Agility", "Melee")
    g1.create_character("Ch4", "Persuade", "Melee", "Perception")

    g1.link("Ch1", "Ch2")
    g1.link("Ch1", "Ch3")
    g1.link("Ch2", "Ch4")
    g1.link("Ch3", "Ch4")

    print(g1.get_children("Ch1"))   # {'Ch2', 'Ch3'}
    print(g1.get_children("Ch2"))   # {'Ch4'}
    print(g1.get_children("Ch3"))   # {'Ch4'}
    print(g1.get_children("Ch4"))   # set()

    print(g1.get_parents("Ch1"))    # set()
    print(g1.get_parents("Ch2"))    # {'Ch1'}
    print(g1.get_parents("Ch3"))    # {'Ch1'}
    print(g1.get_parents("Ch4"))    # {'Ch2', 'Ch3'}

    print(g1.check_link("Ch1", "Ch2"))  # True
    print(g1.check_link("Ch1", "Ch3"))  # True
    print(g1.check_link("Ch2", "Ch4"))  # True
    print(g1.check_link("Ch3", "Ch4"))  # True

    print(g1.check_link("Ch2", "Ch1"))  # False
    print(g1.check_link("Ch3", "Ch1"))  # False
    print(g1.check_link("Ch4", "Ch2"))  # False
    print(g1.check_link("Ch4", "Ch1"))  # False

    print(g1.check_link("Ch1", "Ch4"))  # False
    print(g1.check_link("Ch2", "Ch3"))  # False

    print("----------------- R4 -----------------") 
    print(g1.find_path("Ch2", "Ch4"))   # (['Ch2', 'Ch4'], 22)
    print(g1.find_path("Ch1", "Ch4"))   # (['Ch1', 'Ch2', 'Ch4'], 34) oppure (['Ch1', 'Ch3', 'Ch4'], 35)
    print(g1.find_path("Ch4", "Ch1"))   # None
    print(g1.find_path("Ch2", "Ch3"))   # None


if __name__ == "__main__":
    main()
