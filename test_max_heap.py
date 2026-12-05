import unittest
from max_heap import MaxHeap
from models import Actor, Theme
from casting_engine import CastingEngine

class TestMaxHeap(unittest.TestCase):
    def setUp(self):
      self.actor_a = Actor.from_dict({
        "actor_id": 1,
        "name": "Actor A",
        "traits": {"intense": 1.0},
      })
      self.actor_b = Actor.from_dict({
        "actor_id": 2,
        "name": "Actor B",
        "traits": {"stoic": 0.8},
      })
      self.actor_c = Actor.from_dict({
        "actor_id": 3,
        "name": "Actor C",
        "traits": {"melancholy": 0.5},
      })

    def test_insert_and_pop(self):
       """Tests that inserting and popping from the Max-Heap maintains the correct order,
       while also checking heap length."""
       self.heap = MaxHeap()
       self.assertEqual(len(self.heap), 0)

    #   Insert actors with different match scores and verify the order of popping.
       self.heap.insert(.5, self.actor_c)
       self.heap.insert(1.2, self.actor_a)
       self.assertEqual(len(self.heap), 2)

       score1, name1, actor1 = self.heap.pop()
       self.assertEqual(name1, "Actor A")
       self.assertEqual(len(self.heap), 1)
       self.heap.insert(0.8, self.actor_b)
       self.assertEqual(len(self.heap), 2)

       score2, name2, actor2 = self.heap.pop()
       score3, name3, actor3 = self.heap.pop()
       self.assertEqual(name2, "Actor B")
       self.assertEqual(name3, "Actor C")
       self.assertEqual(len(self.heap), 0)

    def test_tie_breaking_equal_scores(self):
        """Tests that equal match scores are broken alphabetically by actor name."""
        heap = MaxHeap()
        # Both actors have a match score of 1.0
        heap.insert(1.0, self.actor_b)  # "Actor B"
        heap.insert(1.0, self.actor_a)  # "Actor A"

        # Alphabetically higher name ("Actor B" > "Actor A" in string comparison) pops first
        first_score, first_name, _ = heap.pop()
        second_score, second_name, _ = heap.pop()

        self.assertEqual(first_score, 1.0)
        self.assertEqual(second_score, 1.0)
        self.assertEqual(first_name, "Actor B")
        self.assertEqual(second_name, "Actor A")

    def test_pop_empty_heap(self):
        """Tests that popping from an empty heap returns None gracefully."""
        heap = MaxHeap()
        self.assertIsNone(heap.pop())

    def test_pop_single_element(self):
        """Tests popping when the heap contains exactly one element."""
        heap = MaxHeap()
        heap.insert(1.2, self.actor_a)

        item = heap.pop()
        self.assertIsNotNone(item)
        self.assertEqual(item[0], 1.2)
        self.assertEqual(len(heap), 0)


if __name__ == "__main__":
    unittest.main()