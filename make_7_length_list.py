import json

new_7_length_list = []

with open('words_dictionary.json') as f:
    d = json.load(f)
    for word in d.keys():
        if 5 <= len(word) == 10:
            new_7_length_list.append(word)

with open('words_more_than_5_dictonary.txt','a') as f:
    for line in new_7_length_list:
        f.write('%s\n' %line)
    f.close()