def get_num_words(content):
    words_list = content.split()
    return len(words_list)

def count_characters(content):
    characters_dic = {}
    
    for char in content:
        characters_dic[char] = 0

    for charkey in characters_dic:
        count = 0
        for char in content:
            
            if char == charkey:
                count += 1
            characters_dic[charkey] = count

    
    return characters_dic


def characters_sorted(characters_dic):

    sorted_list = []
    for char in characters_dic:
        sorted_list.append({"char": char,"num": characters_dic[char]})
    sorted_list.sort(reverse=True, key=sort_on)
    return sorted_list


def sort_on(item):
    return item["num"]