def get_num_words(text):
    text_list = text.split()
    return len(text_list)

def get_num_chars(text):
    lowercase_text = text.lower()
    letter_count = {}

    for letter in lowercase_text:
        if letter in letter_count:
            letter_count[letter] += 1
        else:
            letter_count[letter] = 1
    
    return letter_count

def sort_dict(dict):
    sorted_dict = []
    for letter, count in dict.items():
        if letter.isalpha():
            small_dict = {"char":letter, "num":count} 
            sorted_dict.append(small_dict)
    
    def sort_by(count):
        return count["num"]

    sorted_dict.sort(reverse=True,key=sort_by)
    
    return sorted_dict