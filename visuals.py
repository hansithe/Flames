

def number_box_with_text(num: int, total_num: int, text: str):
    print("┌─────┐")
    print(f"│ {num}/{total_num} │ {text}")
    print("└─────┘")

def dynamic_sizing_box_with_text(text: str, dropped_char: str):
    # padding means blank space in side the box before text or after is 3 spaces
    padding: int = 3
    target_col: int = 32
    
    # 1. Calculate total inner width (text length + left & right padding)
    width = len(text) + (padding * 2)

    # 2. Calculate arrow length so all "dropped" labels align vertically
    box_end = 4 + width
    arrow_len = max(1, target_col - box_end)
    arrow = ("─" * arrow_len) + ">"
    
    # 3. Build the 3 rows using rounded Unicode box characters
    top    = "  ╭" + ("─" * width) + "╮"
    middle = "> │" + (" " * padding) + text + (" " * padding) + "│" + f"{arrow} dropped '{dropped_char}'"
    bottom = "  ╰" + ("─" * width) + "╯"

    

    print(top)
    print(middle)
    print(bottom)

def bullet_point_text(text: str):
    print(f"\t> {text}")    