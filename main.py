import sys

from stats import get_num_words, count_characters, characters_sorted


def get_book_text(file):
    return file



def main():
      #"books/frankenstein.txt"
    if len(sys.argv) < 2:
        print(f"Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    path = sys.argv[1] 
    with open(path) as f:
        file_contents =f.read()
    
    
    content = get_book_text(file_contents)
    num_words = get_num_words(content)
    num_characters = count_characters(content.lower())
    sorted_char = characters_sorted(num_characters)
    print(f"============ BOOKBOT ============")
    print(f"Analyzing book found at {path}...")
    print(f"----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print(f"--------- Character Count -------")
    for item in sorted_char:
        if item["char"].isalpha() == True:
            print(f"{item["char"]}: {item["num"]}")
    print(f"============= END ===============")
    
main()