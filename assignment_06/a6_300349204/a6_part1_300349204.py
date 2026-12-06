import string

def open_file():
    '''None->file object
    See the assignment text for what this function should do'''
    file_name = input("Enter the name of the file: ")
    while True:
        try:
            fp = open(file_name, 'r')
            return fp
        except FileNotFoundError:
            print("There is no file with that name. Try again.")
            file_name = input("Enter the name of the file: ")
        except Exception as e:
            print("An error occurred:", e)
            file_name = input("Enter the name of the file: ")

def normalize_word(word: str) -> str:
    """
    Removes punctuation, numbers, and converts word to lowercase

    :param word: The word to be normalized
    :return: The normalized word
    """
    cleaned_line = ''.join(filter(str.isalpha, word))
    return cleaned_line.strip(string.punctuation).lower()

def add_word_line(word_dict: dict, word: str, ln_num: int):
    """
    Add a line number to th set associated with word.

    :param word_dict: The dictionary of words and their line numbers
    :param word: The word to be added
    :param ln_num: The line number of the word
    :return: None
    """
    if word not in word_dict:
        word_dict[word] = set()
    word_dict[word].add(ln_num)

def read_file(fp):
    '''(file object)->dict
    See the assignment text for what this function should do'''
    word_dict = {}
    for ln_num, line in enumerate(fp, start=1):
        for word in line.split():
            normalized_word = normalize_word(word)
            if len(normalized_word) >= 2:
                add_word_line(word_dict, normalized_word, ln_num)

    return word_dict

def intersect_update(set1, set2):
    """
    Primitive implementation of set.intersect_update() (because I assume we're not allowed to use this method)

    :param set1: The set to be updated
    :param set2: The set to intersect with
    :return: The updated set
    """
    for item in set1.copy():
        if item not in set2:
            set1.remove(item)
    return set1

def find_coexistance(D, query):
    '''(dict,str)->list
    See the assignment text for what this function should do'''
    query_words = query.split()

    if len(query_words) == 0:
        raise ValueError("Word '' not in the file.")
    elif len(query_words) == 1 and query_words[0] not in D:
        raise ValueError(f"Word '{query_words[0]}' not in the file.")

    coexistant_lines = set()
    for word in query_words:
        if word not in D:
            raise ValueError(f"Word '{word}' not in the file.")
        if not coexistant_lines:
            coexistant_lines.update(D[word])
        else:
            intersect_update(coexistant_lines, D[word])
    return sorted(list(coexistant_lines))
    

##############################
# main
##############################
file=open_file()
d=read_file(file)
query=input("Enter one or more words separated by spaces, or 'q' to quit: ").strip().lower()

while query != 'q':
    cleaned_query = ' '.join(normalize_word(word) for word in query.split())
    try:
        coexistant_lines = find_coexistance(d, cleaned_query)
        if coexistant_lines:
            print("The one or more works you entered coexisted in the following lines of the file:")
            print(*coexistant_lines)
        else:
            print("The one or more words you entered does not coexist in a same line of the file.")
    except ValueError as e:
        print(e)
    query=input("Enter one or more words separated by spaces, or 'q' to quit: ").strip().lower()
else:
    exit()