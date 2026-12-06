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
        except Exception as e:
            print("An error occurred:", e)

def normalize_word(word: str) -> str:
    """
    Removes punctuation and converts word to lowercase

    :param word: The word to be normalized
    :return: The normalized word
    """
    cleaned_line = ''.join(filter(str.isalnum, word))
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

if query != 'q':
    try:
        coexistant_lines = find_coexistance(d, query)
        if coexistant_lines:
            print("Lines containing all query words:", coexistant_lines)
        else:

