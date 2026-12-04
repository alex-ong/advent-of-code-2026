"""
Day 02 solution module.
"""
from pathlib import Path
from collections import Counter
COLORS = "roygbv"
LONGEST_ORDER = "rvbgyo"
def get_input_file() -> Path:
    return Path(__file__).with_name("input.txt")

def generate_longest_path(characters):
    counter = Counter(characters)
    result = ""

    for color in LONGEST_ORDER:
        result += color * counter[color]

    return result
    
def generate_distance_matrix():
    result = {}
    for left in COLORS:
        for right in COLORS:
            double_colors = COLORS+COLORS
            left_index = double_colors.index(left)
            right_index = double_colors.index(right, left_index+1)
            result[(left, right)] = right_index - left_index
    return result

def read_file():
    with open(get_input_file(), "r", encoding="utf-8") as f:
        characters = f.read()
    return characters

def calculate_distance(distance_matrix, characters):
    current_color = "r"
    total_distance = 0
    for character in characters:
        distance = distance_matrix[(current_color, character)]
        total_distance += distance
        current_color = character
    return total_distance

def main():
    distance_matrix = generate_distance_matrix()
    characters = read_file()
    total_distance = calculate_distance(distance_matrix, characters)
    print(f"Total distance: {total_distance}")

    longest_path = generate_longest_path(characters)
    longest_path_distance = calculate_distance(distance_matrix, longest_path)
    print(f"Total distance of longest path: {longest_path_distance}")

if __name__ == "__main__": # pragma: no cover
    main()