#create wordle type clone
import nltk
from nltk.corpus import wordnet

nltk.download('wordnet')
def is_real_word(word):
    return wordnet.synsets(word) != []


def check_word(user_input):
    # check if character exists in word.
    # chck if character is in exact place.
    user_list = []
    word_of_the_day_list = []
    

    for a in user_input:
        user_list.append(a)

    for b in word_of_the_day:
        word_of_the_day_list.append(b)

    for i,c in enumerate(user_list):
        for j in range(5):
            if c == word_of_the_day_list[j]:
                #char_exists.append(c)
                if i == j:
                    print(f"{c} exists in the word and at exact place")
                    break
                else:
                    print(f"{c} exists in the word")
                    break

    


word_of_the_day = 'metal'




i = 1

while i <= 6 :

    print(f"type 5 letter word. attempt {i} ")
    user_input = input()
    user_input = user_input.lower()

    if len(user_input) != 5:
        print("not a 5 letter word, retry")
        continue
        
    else:
        print("you have entered 5 letter word")
        if is_real_word(user_input):
            print("User entered an actual word")

            if user_input == word_of_the_day:
                print(f"Fantastic, {word_of_the_day} is the correct word!")
                break
            else:
                check_word(user_input)
                print("Not the right word, try again")
                
        else:
            print("Not a real word, try again")
            continue
    i=i+1





