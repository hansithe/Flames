

def number_box_with_txt(num: int, total_num: int, text: str):
    print("┌─────┐")
    print(f"│ {num}/{total_num} │ {text}")
    print("└─────┘")


def bullet_point_txt(text: str):
    print(f"\t> {text}")    