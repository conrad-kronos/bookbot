import sys
from stats import get_num_words, get_letter_stats, print_report

def get_book_text(filepath):
    with open(filepath) as f:
        return f.read()


def main():
    if len(sys.argv) < 2:
        print('Usage: python3 main.py <path_to_book>')
        exit(1)
    else:
        filepath = sys.argv[1]
        content = get_book_text(filepath)
        print_report(filepath, content)

if __name__ == '__main__':
    main()
