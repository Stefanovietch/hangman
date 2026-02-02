import csv
import random
import datetime
import time
from tabulate import tabulate

def pick_words(word_list, amount):
    new_list = []
    length = len(word_list)-1
    for i in range(amount):
        new_word = word_list[random.randrange(length)]
        while new_word in new_list:
            new_word = word_list[random.randrange(length)]
        new_list.append(new_word)
    return new_list

with open('words_more_than_5_dictonary.txt','r') as f:
    list_words = pick_words(f.readlines(), 10)

words_correct = 0
word_index = 0
guess_amount = 0
alphabet = list('abcdefghijklmnopqrstuvwxyz')
print('Welcome player, what is your name?')
player_name = input()
while not 3 <= guess_amount <= 7:
    print('How many guesses do you want (from 3 to 7)')
    guess_amount_input = input()
    try:
        guess_amount = int(guess_amount_input)
    except ValueError:
        guess_amount = 0

print('The goal of this game is to correctly guess all 10 words.\n '
      'For each word you can guess a letter until it is complete,\n'
      ' but after ' + str(guess_amount) +' wrong guesses you fail and continue with the next word')
start_time = time.time()
for word in list_words:
    guess_field = ['.']*(len(word)-1)
    print('Word ' + str(word_index+1) + '\n' + "".join(guess_field))
    guessed_letters=[]
    word_index+=1
    tries = guess_amount
    while tries > 0:
        response = input()
        if response in guessed_letters:
            print(response + ' has been guessed already. ' + str(tries) + ' tries left. Guessed letters: ' + ''.join(guessed_letters) + '\n' + "".join(guess_field))
        elif len(response) == 1 and response in alphabet:
            guessed_letters.append(response)
            if response in word:
                for letter_index in range(len(word)):
                    if response == word[letter_index]:
                        guess_field[letter_index] = response
                if not '.' in guess_field:
                    print(''.join(guess_field) + '!\nWord guessed correctly!')
                    words_correct+=1
                    tries = 0
                else:
                    print(response + ' is in the word. ' + str(tries) + ' tries left. Guessed letters: ' + ''.join(guessed_letters) + '\n' + "".join(guess_field))
            else:
                tries-=1
                print(response + ' is not in the word. ' + str(tries) + ' tries left. Guessed letters: ' + ''.join(guessed_letters) + '\n' + "".join(guess_field)) if tries > 0 else print('No more tries left, the word was ' + str(word) + 'Continuing to the next word')
        else:
            print('Please provide a single letter.\n' + str(tries) + ' tries left. Guessed letters: ' + ''.join(guessed_letters) + '\n' + "".join(guess_field))
time_spent = round(time.time() - start_time, 2)
print('Out of a 10 words you guessed ' + str(words_correct) + ' correctly.')

with open ('highscores.csv','r') as f:
    reader = csv.reader(f)
    scores = []
    for score in reader:
        if len(score) == 7:
            scores.append([score[0],score[1],datetime.datetime.strptime(score[2], "%d-%b-%Y (%H:%M:%S)"),int(score[3]),int(score[4]),float(score[5]),float(score[6])])
    player_id = len(scores)
    scores.append([player_id,player_name,datetime.datetime.now().replace(microsecond=0),guess_amount,words_correct,round(words_correct/10,4)*100,time_spent])
    f.close()

same_diff_scores = []
for score in scores:
    if score[3] == guess_amount:
        same_diff_scores.append(score)

ranked = sorted(
    sorted(
        sorted(same_diff_scores, key=lambda x:x[2],reverse=True),
        key=lambda x:x[6],reverse=True),
    key=lambda x:x[4], reverse=True)

if ranked[0][0] == player_id:
    print('New Highscore!')

print('Difficulty: '+ str(guess_amount) +' guesses.')
rank_list = []
for rank in ranked:
    rank_list.append([rank[1], rank[4], rank[5], rank[6], rank[2]])
    if len(rank_list) >= 5:
        break
print(tabulate(rank_list,headers=["Name","Score","%","Time","Date"]))

with open('highscores.csv','a',newline='') as f:
    writer = csv.writer(f)
    writer.writerow([player_id,player_name,datetime.datetime.now().strftime("%d-%b-%Y (%H:%M:%S)"),guess_amount,words_correct,round(words_correct/10,4)*100,time_spent])
    f.close()

