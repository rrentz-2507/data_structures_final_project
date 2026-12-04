import unittest
from casting_engine import Theme, Actor

class TestTheme(unittest.TestCase):

  def test_theme_from_dict_complete(self):
    """Tests loading a complete Theme object from a dictionary."""
    data = {
        "display_name": "Isolation & Solitude",
        "description": "Explores physical or emotional detachment.",
        "motifs": ["lighthouses", "clocks"],
        "color_palette": ["#1C2A38", "#4A607A"],
        "target_traits": {"stoic": 1.0, "melancholy": 0.8},
    }
    theme = Theme.from_dict("isolation", data)
    self.assertEqual(theme.key, "isolation")
    self.assertEqual(theme.display_name, "Isolation & Solitude")
    self.assertEqual(len(theme.color_palette), 2)
    self.assertEqual(theme.color_palette[0], "#1C2A38")
    self.assertEqual(len(theme.motifs), 2)
    self.assertEqual(theme.target_traits["stoic"], 1.0)


  def test_theme_from_dict_defaults(self):
    """Tests that missing optional fields default safely to empty collections."""
    data = {"display_name": "Minimal Theme"}
    theme = Theme.from_dict("minimal", data)
    self.assertEqual(theme.motifs, [])
    self.assertEqual(theme.color_palette, [])
    self.assertEqual(theme.target_traits, {})

class TestActor(unittest.TestCase):
  def test_actor_from_dict_complete(self):
    data = {
    "actor_id": 101,
    "name": "Willem Dafoe",
    "traits": {
      "intense": 1.0,
      "eccentric": 1.0,
      "unpredictable": 0.8,
      "vulnerable": 0.8,
      "stoic": 0.6
    },
    "past_genres": ["Drama", "Horror", "Indie", "Thriller"]
    }
    actor = Actor.from_dict(data)
    self.assertEqual(actor.actor_id, 101)
    self.assertEqual(actor.name, "Willem Dafoe")
    self.assertEqual(len(actor.traits), 5)
    self.assertEqual(actor.traits["intense"], 1.0)
    self.assertEqual(len(actor.past_genres), 4)
    self.assertEqual(actor.past_genres[0], "Drama")

  def test_compute_match_score_partial_traits(self):
    """Tests match score calculation when an actor possesses some (but not all) theme traits."""
    actor_data = {
        "actor_id": 101,
        "name": "Willem Dafoe",
        "traits": {"intense": 1.0, "stoic": 0.6},
        "past_genres": ["Drama", "Horror"],
    }
    actor = Actor.from_dict(actor_data)

    # Theme target traits: stoic (1.0), intense (0.6), calculated (0.8)
    # Expected score = (1.0 * 0.6) + (0.6 * 1.0) + (0.8 * 0.0) = 0.6 + 0.6 + 0.0 = 1.2
    target_traits = {"stoic": 1.0, "intense": 0.6, "calculated": 0.8}
    score = actor.compute_match_score(target_traits)

    self.assertEqual(score, 1.2)

  def test_compute_match_score_zero_match(self):
    """Tests match score calculation when an actor has no matching traits for the theme."""
    actor_data = {
        "actor_id": 102,
        "name": "Actor B",
        "traits": {"charismatic": 0.8},
        "past_genres": ["Comedy"],
    }
    actor = Actor.from_dict(actor_data)

    target_traits = {"stoic": 1.0, "brooding": 0.8}
    score = actor.compute_match_score(target_traits)

    self.assertEqual(score, 0.0)


if __name__ == "__main__":
  unittest.main()