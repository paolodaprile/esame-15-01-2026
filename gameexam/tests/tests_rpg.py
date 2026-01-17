import unittest
import inspect
from rpg.game import Game, GameComponent, GameException


class TestR0(unittest.TestCase):
    def test_abstract(self):
        self.assertTrue(inspect.isabstract(GameComponent))


class TestR1(unittest.TestCase):
    def setUp(self):
        self._g1 = Game()

    def test_create_ability_stats(self):
        a1 = self._g1.create_ability("a1", 3, 7, 2)        
        self.assertEqual(["a1", 3, 7, 2], [a1.name, a1.attack, a1.defense, a1.health])

    def test_create_character_stats(self):
        self._g1.create_ability("a1", 3, 4, 2)
        self._g1.create_ability("a2", 2, 7, 1)
        c1 = self._g1.create_character("c1", "a1", "a2")
        self.assertEqual(["c1", 3, 7, 3], [c1.name, c1.attack, c1.defense, c1.health])

    def test_create_character_len(self):
        self._g1.create_ability("a1", 3, 4, 2)
        self._g1.create_ability("a2", 2, 7, 1)
        self._g1.create_ability("a3", 1, 1, 4)
        c1 = self._g1.create_character("d1", "a1", "a2", "a3")
        self.assertEqual(3, len(c1))

    def test_create_ability_len(self):
        a1 = self._g1.create_ability("a1", 3, 4, 2)
        a2 = self._g1.create_ability("a2", 2, 7, 1)
        a3 = self._g1.create_ability("a3", 1, 1, 4)
        abilities = [a1, a2, a3]
        self.assertEqual([0, 0, 0], [len(a) for a in abilities])
        self._g1.create_character("c1", "a1", "a2")
        self.assertEqual([1, 1, 0], [len(a) for a in abilities])
        self._g1.create_character("c2", "a2", "a3")
        self.assertEqual([1, 2, 1], [len(a) for a in abilities])
        
    def test_create_character_exception(self):
        self._g1.create_ability("a1", 3, 4, 2)
        self._g1.create_ability("a2", 2, 7, 1)
        self._g1.create_ability("a3", 1, 1, 4)
        self._g1.create_ability("a4", 5, 3, 3)
        self._g1.create_character("c1", "a1", "a2", "a3")
        self.assertRaises(GameException, self._g1.create_character, "c2", "a1", "a2", "a3", "a4")
    
    def test_stats_str(self):
        a1 = self._g1.create_ability("a1", 3, 4, 2)
        a2 = self._g1.create_ability("a2", 2, 7, 1)
        c1 = self._g1.create_character("c1", "a1", "a2")
        self.assertEqual("a1,3,4,2", str(a1))
        self.assertEqual("a2,2,7,1", str(a2))
        self.assertEqual("c1,3,7,3", str(c1))


class TestR2(unittest.TestCase):
    def setUp(self):
        self._g1 = Game()
        self._g1.create_ability("a1", 3, 4, 2)
        self._g1.create_ability("a2", 2, 7, 1)
        self._g1.create_ability("a3", 1, 1, 4)
        self._g1.create_character("c1", "a1", "a2")
        self._g1.create_character("c2", "a2", "a3")
        self._g1.create_character("c3", "a1", "a3")

    def test_create_team_len(self):
        t1 = self._g1.create_team("t1", ["c1", "c3"], lambda x: sum(x))
        t2 = self._g1.create_team("t2", ["c1", "c3", "c2"], lambda x: round(sum(x)/len(x)))
        self.assertEqual(2, len(t1))
        self.assertEqual(3, len(t2))
    
    def test_create_team_stats(self):
        t1 = self._g1.create_team("t1", ["c1", "c3"], lambda x: sum(x))
        t2 = self._g1.create_team("t2", ["c1", "c3", "c2"], lambda x: round(sum(x)/len(x)))
        self.assertEqual([6, 11, 9], [t1.attack, t1.defense, t1.health])
        self.assertEqual([3, 6, 5], [t2.attack, t2.defense, t2.health])

    def test_get_most_balanced_character(self):
        self._g1.create_team("t1", ["c1", "c2"], lambda x: sum(x))
        self._g1.create_team("t2", ["c2", "c3"], lambda x: sum(x))
        self.assertEqual(('c1', 4), self._g1.get_most_balanced_character("t1"))
        self.assertEqual(('c3', 3), self._g1.get_most_balanced_character("t2"))

    def test_get_component(self):
        self._g1.create_team("t1", ["c1", "c2"], lambda x: sum(x))
        self._g1.create_team("t2", ["c1", "c3"], lambda x: sum(x)/len(x))

        self.assertEqual("a1", self._g1.get_component("a1").name)
        self.assertEqual("a2", self._g1.get_component("a2").name)
        self.assertEqual("a3", self._g1.get_component("a3").name)

        self.assertEqual("c1", self._g1.get_component("c1").name)
        self.assertEqual("c2", self._g1.get_component("c2").name)
        self.assertEqual("c3", self._g1.get_component("c3").name)

        self.assertEqual("t1", self._g1.get_component("t1").name)
        self.assertEqual("t2", self._g1.get_component("t2").name)


class TestR3(unittest.TestCase):
    def setUp(self):
        self._g1 = Game()
        self._g1.create_ability("a1", 3, 4, 2)
        self._g1.create_ability("a2", 2, 7, 1)
        self._g1.create_ability("a3", 1, 1, 4)
        self._g1.create_ability("a4", 3, 3, 6)

        self._g1.create_character("c1", "a1", "a2")
        self._g1.create_character("c2", "a2", "a3")
        self._g1.create_character("c3", "a3", "a4")
        self._g1.create_character("c4", "a1", "a3")
        self._g1.create_character("c5", "a1", "a4")

        self._g1.link("c1", "c2")
        self._g1.link("c1", "c4")
        self._g1.link("c2", "c3")
        self._g1.link("c4", "c3")
        self._g1.link("c3", "c5")        
    
    def test_get_children(self):
        self.assertEqual({"c2", "c4"}, self._g1.get_children("c1"))
        self.assertEqual({"c3"}, self._g1.get_children("c2"))
        self.assertEqual({"c3"}, self._g1.get_children("c4"))
        self.assertEqual({"c5"}, self._g1.get_children("c3"))
        self.assertEqual(set(), self._g1.get_children("c5"))

    def test_get_parents(self):
        self.assertEqual({"c3"}, self._g1.get_parents("c5"))
        self.assertEqual({"c2", "c4"}, self._g1.get_parents("c3"))
        self.assertEqual({"c1"}, self._g1.get_parents("c4"))
        self.assertEqual({"c1"}, self._g1.get_parents("c2"))
        self.assertEqual(set(), self._g1.get_parents("c1"))

    def test_check_link(self):
        self.assertTrue(self._g1.check_link("c1", "c2"))
        self.assertTrue(self._g1.check_link("c1", "c4")) 
        self.assertTrue(self._g1.check_link("c4", "c3"))
        self.assertTrue(self._g1.check_link("c2", "c3"))
        self.assertTrue(self._g1.check_link("c3", "c5"))

        self.assertFalse(self._g1.check_link("c2", "c1"))
        self.assertFalse(self._g1.check_link("c4", "c1")) 
        self.assertFalse(self._g1.check_link("c3", "c4"))
        self.assertFalse(self._g1.check_link("c3", "c2"))
        self.assertFalse(self._g1.check_link("c5", "c3"))
        
        self.assertFalse(self._g1.check_link("c1", "c3"))
        self.assertFalse(self._g1.check_link("c2", "c5"))


class TestR4(unittest.TestCase):
    def setUp(self):
        self._g1 = Game()
        self._g1.create_ability("a1", 3, 4, 2)
        self._g1.create_ability("a2", 2, 7, 1)
        self._g1.create_ability("a3", 1, 1, 4)
        self._g1.create_ability("a4", 3, 3, 6)

        self._g1.create_character("c1", "a1", "a2")
        self._g1.create_character("c2", "a2", "a3")
        self._g1.create_character("c3", "a3", "a4")
        self._g1.create_character("c4", "a1", "a3")
        self._g1.create_character("c5", "a1", "a4")

    def test_find_path(self):
        self._g1.link("c1", "c2")
        self._g1.link("c1", "c3")
        self._g1.link("c2", "c4")
        self._g1.link("c3", "c5")
        self.assertEqual(['c1', 'c3', 'c5'], self._g1.find_path("c1", "c5")[0])

    def test_find_health(self):
        self._g1.link("c1", "c2")
        self._g1.link("c1", "c3")
        self._g1.link("c2", "c4")
        self._g1.link("c3", "c5")
        self.assertEqual(21, self._g1.find_path("c1", "c5")[1])

    def test_missing_path(self):
        self._g1.link("c1", "c2")
        self.assertIsNotNone(self._g1.find_path("c1", "c2"))
        self.assertIsNone(self._g1.find_path("c2", "c1"))
        self.assertIsNone(self._g1.find_path("c2", "c3"))

    def test_find_path_full(self):
        self._g1.link("c1", "c2")
        self._g1.link("c1", "c4")
        self._g1.link("c2", "c3")
        self._g1.link("c4", "c3")
        self._g1.link("c3", "c5")  
        path = self._g1.find_path("c1", "c5")
        path = (tuple(path[0]), path[1])
        self.assertIn(path, {(('c1', 'c2', 'c3', 'c5'), 26), (('v1', 'v4', 'v3', 'v5'), 27)})
