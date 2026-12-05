import json

from max_heap import MaxHeap
from models import Actor, Theme




class CastingEngine:

  """Main engine managing theme lookups (Hash Table) and actor trait matching."""

  def __init__(self):
    self.themes: dict[str, Theme] = {}
    self.actors: list[Actor] = []

  def load_themes(self, file: str) -> None:
    with open(file, "r") as fp:
      data = json.load(fp)
      for key, theme in data.items():
        self.themes[key] = Theme.from_dict(key, theme)

  def load_actors(self, file: str) -> None:
    with open(file, "r") as fp:
      data = json.load(fp)
      self.actors = [Actor.from_dict(actor) for actor in data]

  def get_theme(self, theme_key: str) -> Theme | None:
    """O(1) Hash Table lookup for a specific theme."""
    return self.themes.get(theme_key)
  
  def get_actor_by_name(self, name: str) -> Actor | None:
    """Returns the Actor object matching the given name (case-insensitive), or None if not found."""
    search_name = name.strip().lower()
    for actor in self.actors:
      if actor.name.lower() == search_name:
        return actor
    return None

  def score_all_actors(self, theme_key: str) -> list[tuple[float, Actor]]:
    """Calculates match scores for all loaded actors against the given theme."""
    theme = self.get_theme(theme_key)
    if not theme:
      raise KeyError(f"Theme '{theme_key}' not found in engine.")

    actor_scores = []
    for actor in self.actors:
      score = actor.compute_match_score(theme.target_traits)
      actor_scores.append((score,actor))
    return actor_scores
      
  def get_top_k_actors(
    self, theme_key: str, k: int
  ) -> list[tuple[float, Actor, list[str]]]:
    """Returns top K actors, their normalized match percentage, and matching trait names."""
    theme = self.get_theme(theme_key)
    if not theme:
        return []

    # Calculate maximum possible score for normalization
    max_possible_score = sum(theme.target_traits.values())

    actors = self.score_all_actors(theme_key)
    heap = MaxHeap()

    for raw_score, actor in actors:
        # Scale score to 0 - 100%
        match_percentage = (
            (raw_score / max_possible_score) * 100
            if max_possible_score > 0
            else 0.0
        )
        heap.insert(match_percentage, actor)

    results = []
    for _ in range(min(k, len(heap))):
        match_percentage, name, actor = heap.pop()
        matched_traits = [
            trait
            for trait in theme.target_traits
            if trait in actor.traits and actor.traits[trait] > 0
        ]
        results.append((match_percentage, actor, matched_traits))

    return results