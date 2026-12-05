import json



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
  