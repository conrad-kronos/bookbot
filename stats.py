def get_num_words(text):
    return len(text.split())

def get_letter_stats(text):
    stats = {}
    for char in text:
        char = char.lower()
        if char.isalpha():
            if char in stats:
                stats[char] += 1
            else:
                stats[char] = 1
    return stats


def print_report(filepath, text):
    num_words = get_num_words(text)
    chars_dict = get_letter_stats(text)
    print('============ BOOKBOT ============')
    print(f"Analyzing book found at {filepath}...")
    print('----------- Word Count ----------')
    print(f"Found {num_words} total words")
    print('--------- Character Count -------')
    for k, v in sorted(chars_dict.items(), key=lambda item: item[1], reverse=True):
        print(f"{k}: {v}")
    print("============= END ===============")