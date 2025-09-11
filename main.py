from stats import get_num_words, get_num_characters, report_character_counts, sort_on
import sys

def get_book_text(file_path):
    with open(file_path) as f:
        file_contents = f.read()
        return file_contents


def main():
    if (len(sys.argv) != 2):
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    file_path = sys.argv[1]
    print(get_book_text(file_path))
    print(f"{get_num_words(get_book_text(file_path))} words found in the document")
    dictionary_of_characters = get_num_characters(get_book_text(file_path))
    result = (report_character_counts(dictionary_of_characters))
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {file_path}...")
    print("----------- Word Count -----------")
    print(f"Found {get_num_words(get_book_text(file_path))} total words")
    print("----------- Character Count -----------")
    for item in result:
        print(f"{item['char']}: {item['num']}")
    print("============= END ===============")

main()
