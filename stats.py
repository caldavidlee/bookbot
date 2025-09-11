def get_num_words(book_text):
    num_words = len(book_text.split())
    return num_words

def get_num_characters(book_text):
    #book_text is a string
    #for loop to iterate over each letter in the string
    #if the letter is not in the dictionary, add it to the dictionary
    #if the letter is in the dictionary, increment the value
    dictionary_of_characters = {}
    for letter in book_text.lower():
        if letter in dictionary_of_characters:
            dictionary_of_characters[letter] += 1
        else:
            dictionary_of_characters[letter] = 1
    return dictionary_of_characters

def sort_on(items):
    return items["num"]

def report_character_counts(dictionary_of_characters):
    temp_list = []
    for items in dictionary_of_characters:
        if not items.isalpha():
            continue
        temp_list.append({"char": items, "num": dictionary_of_characters[items]})

    print(temp_list)
    print("TEST")
    temp_list.sort(reverse=True, key=sort_on)
    return temp_list
    
