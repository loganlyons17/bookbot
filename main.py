from stats import get_num_words
from stats import get_num_chars
from stats import sort_dict
import sys

if len(sys.argv) < 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)

filepath = sys.argv[1]

def get_book_text(filepath):
    with open(filepath) as f:
        return f.read()

def print_syntax():
    
    text = get_book_text(filepath)
    num_words = get_num_words(text)
    char_dict = get_num_chars(text)
    sorted_dict = sort_dict(char_dict)
    
    
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {filepath}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    
    for item in sorted_dict:
        if not item["char"].isalpha():
          continue
        print(f"{item['char']}: {item['num']}")

    print("============= END ===============")

def main():
    print_syntax()

main()