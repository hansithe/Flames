from collections import Counter

# converts hansith__)i900 into hansithi. remove all symbols, numbers and leaves only alphabets
def process_names(name: str) -> str:
    name = name.lower()
    list = []

    for char in name:
        if char.isalpha():
            list.append(char)

    clean_name: str = "".join(list)
    return clean_name

# countes and find similar chars in both strings includes duplicates too
def comman_letters(name1: str, name2: str) -> tuple[str, int]:
    name1 = process_names(name1)
    name2 = process_names(name2)

    common_counts: Counter[str] = Counter(name1) & Counter(name2)
    common_chars: list = list(common_counts.elements())

    common_chars_str: str = ", ".join(common_chars)
    return common_chars_str, len(common_chars)



    


