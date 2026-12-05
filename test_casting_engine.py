import unittest
from casting_engine import CastingEngine
from models import Actor, Theme


class TestCastingEngine(unittest.TestCase):

  def setUp(self):
    """Set up a fresh CastingEngine populated with test objects before each test method runs."""
    self.engine = CastingEngine()

    # Add sample theme: isolation
    isolation_data = {
        "display_name": "Isolation & Solitude",
        "target_traits": {"stoic": 1.0, "intense": 0.6},
    }
    self.engine.themes["isolation"] = Theme.from_dict(
        "isolation", isolation_data
    )

    # Add sample actors
    dafoe_data = {
        "actor_id": 101,
        "name": "Willem Dafoe",
        "traits": {"intense": 1.0, "stoic": 0.6},
    }
    murphy_data = {
        "actor_id": 102,
        "name": "Cillian Murphy",
        "traits": {"stoic": 0.8, "intense": 1.0},
    }

    self.engine.actors = [
        Actor.from_dict(dafoe_data),
        Actor.from_dict(murphy_data),
    ]

  def test_get_theme_valid(self):
    """Tests O(1) retrieval of an existing theme key."""
    theme = self.engine.get_theme("isolation")
    self.assertIsNotNone(theme)
    self.assertEqual(theme.display_name, "Isolation & Solitude")
    self.assertEqual(theme.target_traits["stoic"], 1.0)

  def test_get_theme_invalid(self):
    """Tests that looking up a missing theme returns None without crashing."""
    theme = self.engine.get_theme("nonexistent_theme")
    self.assertIsNone(theme)

  def test_get_actor_by_name_exact(self):
    """Tests looking up an actor by exact name match."""
    actor = self.engine.get_actor_by_name("Cillian Murphy")
    self.assertIsNotNone(actor)
    self.assertEqual(actor.actor_id, 102)
    self.assertEqual(actor.name, "Cillian Murphy")

  def test_get_actor_by_name_case_and_whitespace(self):
    """Tests that lookup handles lowercase, uppercase, and extra whitespace."""
    # Lowercase with leading/trailing spaces
    actor_lower = self.engine.get_actor_by_name("  cillian murphy  ")
    self.assertIsNotNone(actor_lower)
    self.assertEqual(actor_lower.name, "Cillian Murphy")

    # All uppercase
    actor_upper = self.engine.get_actor_by_name("WILLEM DAFOE")
    self.assertIsNotNone(actor_upper)
    self.assertEqual(actor_upper.actor_id, 101)

  def test_get_actor_by_name_not_found(self):
    """Tests looking up an actor name that does not exist in the engine."""
    actor = self.engine.get_actor_by_name("Nonexistent Actor")
    self.assertIsNone(actor)

  def test_get_actors_valid(self):
    """Tests retrieval of the loaded actors list."""
    self.assertEqual(len(self.engine.actors),2)
    self.assertEqual(self.engine.actors[0].name, "Willem Dafoe")
    self.assertEqual(self.engine.actors[1].name, "Cillian Murphy")

  def test_score_all_actors_valid_theme(self):
    """Tests match score calculation across loaded actors for a valid theme."""
    results = self.engine.score_all_actors("isolation")
    self.assertEqual(len(results), 2)

    # Expected score math for Isolation (stoic: 1.0, intense: 0.6):
    # - Willem Dafoe:   (1.0 * 0.6) + (0.6 * 1.0)  = 1.2
    # - Cillian Murphy: (1.0 * 0.8) + (0.6 * 1.0)  = 0.8 + 0.6 = 1.4
    scores_by_name = {actor.name: score for score, actor in results}
    self.assertAlmostEqual(scores_by_name["Willem Dafoe"], 1.2)
    self.assertAlmostEqual(scores_by_name["Cillian Murphy"], 1.4)

  def test_score_all_actors_invalid_theme_raises_keyerror(self):
    """Tests that attempting to score against an unlisted theme key raises a KeyError."""
    with self.assertRaises(KeyError):
      self.engine.score_all_actors("invalid_theme_key")

  def test_get_top_k_actors_structure_and_percentage(self):
    """Tests that top K actors return correct percentage scores and matched traits."""
    results = self.engine.get_top_k_actors("isolation", k=2)

    # Should return exactly K=2 results
    self.assertEqual(len(results), 2)


    score1, actor1, traits1 = results[0]
    self.assertAlmostEqual(score1, 87.5, places=1)
    self.assertEqual(actor1.name, "Cillian Murphy")  # Willem Dafoe has the highest match score
    self.assertIn("stoic", traits1)
    self.assertIn("intense", traits1)


    score2, actor2, traits2 = results[1]
    self.assertAlmostEqual(score2, 75, places=1)

  def test_get_top_k_actors_invalid_theme(self):
    """Tests that querying an invalid theme key returns an empty list."""
    results = self.engine.get_top_k_actors("invalid_theme_key", k=5)
    self.assertEqual(results, [])


if __name__ == "__main__":
  unittest.main()