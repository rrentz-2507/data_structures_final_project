import sys
from casting_engine import CastingEngine

def display_menu(engine: CastingEngine):
  print("\n========================================")
  print("      CINEMATIC CASTING ENGINE          ")
  print("========================================")
  print("Available Themes:")
  for key, theme in engine.themes.items():
    print(f"  - [{key}] : {theme.display_name}")
  print("========================================")

def main():
  # 1. Initialize engine & load data files
  engine = CastingEngine()
  try:
    engine.load_themes("theme_motifs.json")
    engine.load_actors("actor_profiles.json")
  except FileNotFoundError as e:
    print(f"Error loading data files: {e}")
    sys.exit(1)
    print(
      f"Loaded {len(engine.themes)} themes and {len(engine.actors)} actors."
  )

  # 2. Interactive CLI Loop
  while True:
    display_menu(engine)
    user_input = (
        input("\nEnter theme key to see details and rank actors (or 'q' to quit): ")
        .strip()
        .lower()
    )

    if user_input in ("q", "quit", "exit"):
      print("\nThank you for using Cinematic Casting Engine! Goodbye.")
      break

    theme = engine.get_theme(user_input)
    if not theme:
      print(f"Unknown theme key '{user_input}'. Please try again.")
      continue

    # Display Theme Information & Target Traits
    print(f"\nTheme Details: {theme.display_name}")
    print(f"\nDescription: {theme.description}")
    print(f"\nMotifs: {', '.join(theme.motifs)}")
    print(f"\nColor Palette: {', '.join(theme.color_palette)}")
    print("\nTarget Traits & Weights:")
    for trait, weight in theme.target_traits.items():
      print(f"  - {trait:<15} : {weight*5:.1f} / 5.0")
    print()

    
    # Prompt for K
    k_input = input("How many top actors would you like to rank (K)? ").strip()
    try:
      k = int(k_input)
      if k <= 0:
        raise ValueError
    except ValueError:
      print("Please enter a valid positive integer for K.")
      continue

    # 3. Get top K actors using MaxHeap ranking pipeline
    results = engine.get_top_k_actors(user_input, k)

    # 4. Display Formatted Results
    # Display Formatted Results
    print(
        f"\nTOP {len(results)} CAST RECOMMENDATIONS FOR '{theme.display_name}'"
    )
    print("=" * 65)
    for rank, (score, actor, matched_traits) in enumerate(results, 1):
        traits_str = (
            ", ".join(matched_traits)
            if matched_traits
            else "None (General Fit)"
        )
        print(f"{rank}. {actor.name:<24} | Match: {score:>5.1f}%")
        print(f"   Matched Traits: {traits_str}")
        print("-" * 65)
    
    while True:
      actor_input = (
        input(
          "\nWould you like to view an actor's profile? Enter name (or 'n' to"
          " skip/exit): "
        )
        .strip()
      )

      if actor_input.lower() in ("n", "no", "q", "quit", ""):
        print("Returning to main menu...")
        break


      actor = engine.get_actor_by_name(actor_input)


      if not actor:
        print(
          f"No actor found with the name '{actor_input}'. Please check spelling"
          " and try again."
        )
      else:
        print(f"\n==========================================")
        print(f"ACTOR PROFILE: {actor.name}")
        print(f"==========================================")
        print(f"Actor ID    : {actor.actor_id}")
        print(f"Past Genres : {', '.join(actor.past_genres)}")
        print("Traits:")
        for trait, value in actor.traits.items():
          print(f"  - {trait:<15} : {value * 5:.1f} / 5.0")
        print(f"==========================================")

if __name__ == "__main__":
  main()


