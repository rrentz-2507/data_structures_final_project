import json
#from typing import Dict, List, Optional, Tuple


class Theme:

  """Represents a story theme with visual motifs, color palette, and target traits."""

  def __init__(
      self,
      key: str,
      display_name: str,
      description: str,
      motifs: list[str],
      color_palette: list[str],
      target_traits: dict[str, float],
  ):
    self.key = key
    self.display_name = display_name
    self.description = description
    self.motifs = motifs
    self.color_palette = color_palette
    self.target_traits = target_traits

  @classmethod
  def from_dict(cls, key: str, data: dict) -> 'Theme':
    """Factory method to instantiate a Theme object from a JSON dictionary entry."""
    return cls(
        key=key,
        display_name=data.get('display_name', key.capitalize()),
        description=data.get('description', ''),
        motifs=data.get('motifs', []),
        color_palette=data.get('color_palette', []),
        target_traits=data.get('target_traits', {}),
    )

class Actor:
  """Represents an actor profile with their name, traits they portray well, and past genres"""

  def __init__(
      self,
      actor_id: int,
      name: str,
      traits: dict[str,float],
      past_genres: list[str],
  ):
    self.actor_id = actor_id
    self.name = name
    self.traits = traits
    self.past_genres = past_genres

  @classmethod
  def from_dict(cls, data: dict) -> 'Actor':
    """Factory method to instantiate an Actor object from a json dictionary"""

    return cls(
      actor_id = data['actor_id'],
      name = data['name'],
      traits = data.get('traits', {}), #defensive programming if key does not exist
      past_genres = data.get('past_genres',[])

    )

  def compute_match_score(self, target_traits: dict[str,float]) -> float:
    """Calculates a match score based on the actor's weighted traits and the theme's weighted traits
    using a summation formula"""

    score = 0.0
    for trait,value in target_traits.items():
      if trait in self.traits:
        score += value * self.traits[trait]

    return round(score, 4)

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
      
