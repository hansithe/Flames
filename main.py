from visuals import number_box_with_text, bullet_point_text, print_result_box
from logic import comman_letters, eliminate_letters

def main():
   while True:
      print()
      width: int = 65
      print("=" * width)
      print("=" * width)
      print()
      print(" " * 12 + "🔥     F • L • A • M • E • S     🔥")
      print()
      print(" " * 14 + "Relationship Compatibility CLI")
      print()
      print("=" * width)
      print("=" * width)

      # taking inputs from the user
      print()
      name1: str = input("Enter first name: ")
      print()
      name2: str = input("Enter second name: ")
      print()
      print("-" * width)
      print()

      # Step 1
      number_box_with_text(1, 3, "Cleaning names...")
      bullet_point_text(f"{name1} & {name2}")

      # Step 2
      number_box_with_text(2, 3, "Canceling common letters...")

      match_letters: str
      match_letters_count: int
      match_letters, match_letters_count = comman_letters(name1, name2)

      bullet_point_text(f"Matched: {match_letters}")
      print()
      bullet_point_text(f"Count: {match_letters_count}")

      # Step 3
      number_box_with_text(3, 3, "Eliminating letters from FLAMES...")
      result: str = eliminate_letters(match_letters_count)

      print("-" * width)
      print()

      # final step
      letter_fullform: dict[str, str] = {
         "F": "friends",
         "L": "lovers",
         "A": "affectionate",
         "M": "marriage",
         "E": "enemies",
         "S": "sliblings"
      }
      print_result_box(name1, name2, result, letter_fullform[result], width)

      # replay
      while True:
        print()
        choice = input("Play again? (y/n): ").strip().lower()
        if choice in ("y", "n"):
            break  
        print("Please enter 'y' or 'n'.")

    
      if choice == "n":
         print()
         print("Thanks for playing!")
         break  

if __name__ == "__main__":
   main()