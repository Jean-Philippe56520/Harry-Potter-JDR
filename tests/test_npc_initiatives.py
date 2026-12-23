import unittest
from engine.npc_registry import NPCRegistry
from engine.npc_initiatives import Initiative, ready

class InitiativeTests(unittest.TestCase):
    def setUp(self):
        self.registry = NPCRegistry()
        self.actor = self.registry.register("actor", "Test", "B")
        self.actor.establish("available", True, as_of="1983-10-04", source="fixture")
        self.now = "1983-10-04T12:00"
        self.item = Initiative("i", "actor", "test", self.now,
            required_knowledge=("fact",), required_resources=(("coins", 2),),
            dependencies=("prior",), obstacles=("door",), requires_player=True)

    def test_conditions(self):
        def select(**kwargs):
            return ready([self.item], self.registry, now=self.now, **kwargs)
        self.assertEqual(select(), [])
        self.actor.learn_fact("fact", as_of="1983-10-04", source="fixture")
        self.assertEqual(select(), [])
        self.actor.resources["coins"] = 2
        self.assertEqual(select(completed=["prior"]), [])
        self.assertEqual(select(completed=["prior"], cleared_obstacles=["door"]), [self.item])
        self.assertEqual(self.actor.resources["coins"], 2)
        self.assertTrue(self.item.requires_player)
        self.assertEqual(select(completed=["prior","i"], cleared_obstacles=["door"]), [])

    def test_future_and_unknown_availability(self):
        future = Initiative("f", "actor", "test", "1983-10-05T12:00")
        self.assertEqual(ready([future], self.registry, now=self.now), [])
        self.registry.register("unknown", "Other", "C")
        item = Initiative("u", "unknown", "test", self.now)
        self.assertEqual(ready([item], self.registry, now=self.now), [])

    def test_duplicate_ids(self):
        with self.assertRaises(ValueError):
            ready([self.item,self.item], self.registry, now=self.now)

    def test_chronological_order(self):
        a = Initiative("a", "actor", "test", self.now)
        b = Initiative("b", "actor", "test", "1983-10-04T11:00")
        self.assertEqual(ready([a,b], self.registry, now=self.now), [b,a])
