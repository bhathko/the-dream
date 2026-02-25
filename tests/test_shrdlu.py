import unittest
import sys
import os

# Add repo root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from shrdlu.world import World, Block
from shrdlu.parser import Parser
from shrdlu.engine import Engine

class TestParser(unittest.TestCase):
    def setUp(self):
        self.parser = Parser()

    def test_basic_commands(self):
        res = self.parser.parse("pick up the red block")
        self.assertEqual(res["action"], "pickup")
        self.assertEqual(res["target"]["color"], "red")
        self.assertEqual(res["target"]["shape"], "block")

        res = self.parser.parse("put the green block on the blue block")
        self.assertEqual(res["action"], "put")
        self.assertEqual(res["target"]["color"], "green")
        self.assertEqual(res["destination"]["color"], "blue")

    def test_move_command(self):
        res = self.parser.parse("move the red block to the table")
        self.assertEqual(res["action"], "put")
        self.assertEqual(res["target"]["color"], "red")
        self.assertEqual(res["destination"]["type"], "table")

    def test_find_command(self):
        res = self.parser.parse("find the blue pyramid")
        self.assertEqual(res["action"], "find")
        self.assertEqual(res["target"]["color"], "blue")
        self.assertEqual(res["target"]["shape"], "pyramid")

class TestWorld(unittest.TestCase):
    def setUp(self):
        self.world = World()
        self.b1 = Block("red", "block")
        self.b2 = Block("blue", "block")
        self.world.add_block(self.b1)
        self.world.add_block(self.b2)

    def test_pickup(self):
        success, msg = self.world.pickup(self.b1.id)
        self.assertTrue(success)
        self.assertEqual(self.world.holding, self.b1)

        # Can't pick up again
        success, msg = self.world.pickup(self.b2.id)
        self.assertFalse(success)

    def test_put_down(self):
        self.world.pickup(self.b1.id)
        success, msg = self.world.put_down(self.b2.id)
        self.assertTrue(success)
        self.assertEqual(self.world.on_top_of[self.b1.id], self.b2.id)

    def test_is_clear(self):
        self.world.pickup(self.b1.id)
        self.world.put_down(self.b2.id)
        # b1 is on b2. So b2 is NOT clear.
        self.assertFalse(self.world.is_clear(self.b2.id))
        self.assertTrue(self.world.is_clear(self.b1.id))

    def test_put_on_self(self):
        self.world.pickup(self.b1.id)
        success, msg = self.world.put_down(self.b1.id)
        self.assertFalse(success)
        self.assertIn("itself", msg)

class TestEngine(unittest.TestCase):
    def setUp(self):
        self.world = World()
        self.engine = Engine(self.world)
        self.b1 = Block("red", "block")
        self.b2 = Block("blue", "block")
        self.world.add_block(self.b1)
        self.world.add_block(self.b2)

    def test_execution_flow(self):
        # Pick up red block
        cmd = {"action": "pickup", "target": {"color": "red", "shape": "block"}}
        res = self.engine.execute(cmd)
        self.assertIn("picked up", res)
        self.assertEqual(self.world.holding, self.b1)

        # Put on blue block
        cmd = {"action": "put", "target": None, "destination": {"color": "blue", "shape": "block"}}
        res = self.engine.execute(cmd)
        self.assertIn("put", res)
        self.assertEqual(self.world.on_top_of[self.b1.id], self.b2.id)

if __name__ == '__main__':
    unittest.main()
