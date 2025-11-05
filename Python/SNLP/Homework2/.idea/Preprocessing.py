import os
import io
import glob
import sys
import test
import nltk
from nltk import re
from nltk.corpus import stopwords
import string
import itertools
from nltk.stem import WordNetLemmatizer
from nltk import word_tokenize
from nltk.stem import PorterStemmer
import time
import math


lemmatizer = WordNetLemmatizer()

# Read input and output filenames from command line

# if len(sys.argv) != 3:
#     raise ValueError('Please enter input and output file names: ')

input_file = 'amazon_reviews.txt'  # 'amazon_reviews.txt' or temp.txt
op_night = open('night.txt', 'w+')
op_seat = open('seat.txt', 'w+')
op_kitchen = open('kitchen.txt', 'w+')
op_cough = open('cough.txt', 'w+')
op_car = open('car.txt', 'w+')
op_bike = open('bike.txt', 'w+')
op_manufacturer = open('manufacturer.txt', 'w+')
op_big = open('big.txt', 'w+')
op_small = open('small.txt', 'w+')
op_huge = open('huge.txt', 'w+')
op_heavy = open('heavy.txt', 'w+')
op_token = open('token_count.txt', 'w+')


# input_file = sys.argv[1]
# output_file = sys.argv[2]

vocab_set1 = {}    # for total corpus of set1
vocab_set2 = {}    # for total corpus of set2
vocab_set3 = {}    # for total corpus of set3
vocab_set4 = {}    # for total corpus of set4
vocab_set5 = {}    # for total corpus of set5
vocab_set6 = {}    # for total corpus of set6

set1_vocab = 'set1_vocab.txt'    # for total corpus of set1
set2_vocab = 'set2_vocab.txt'   # for total corpus of set2
set3_vocab = 'set3_vocab.txt'    # for total corpus of set3
set4_vocab = 'set4_vocab.txt'    # for total corpus of set4
set5_vocab = 'set5_vocab.txt'   # for total corpus of set5
set6_vocab = 'set6_vocab.txt'   # for total corpus of set6


# ----------- All Methods Defined Here ---------------- #

def tokenize_lemmatize(word_tokens):
    #word_tokens = word_tokenize(text)
    # provide context i.e. part-of-speech
    lemmas = [lemmatizer.lemmatize(word, pos='v') for word in word_tokens]
    return lemmas


def tokenize_stemming(text):
    #word_tokens = word_tokenize(text)
    ps = PorterStemmer()
    root = [ps.stem(word) for word in word_tokens]
    return root

def write_dic(token_list, dic):
    for token in set(token_list):
        cnt = token_list.count(token)
        if (dic.get(token) != None):  # already in dictionary
            n_cnt = cnt + dic.get(token)
            dic.update({token: n_cnt})
        else:    # token not yet in dictionary
            dic.setdefault(token, cnt)
    return dic

def dicToText(dic, textfile):
    with open(textfile, 'w') as tf:
        for key, val in dic.items():
            elem = (key, val)
            string = str(elem)
            tf.write(string)
            tf.write("\n")
            if not line:
                tf.close()
                break
    return None


def filter_NVAdjAdv(tokens):
    newList = []
    for list in tokens:
        if (list[1] == 'VBP' or list[1] == 'VBZ'):
            newList.append(list)
        elif (list[1] == 'JJ' or list[1] == 'JJR'):
            newList.append(list)
        elif (list[1] == 'JJS' or list[1] == 'NN'):
            newList.append(list)
        elif (list[1] == 'NNS' or list[1] == 'NNP'):
            newList.append(list)
        elif (list[1] == 'NNPS' or list[1] == 'VB'):
            newList.append(list)
        elif (list[1] == 'VBD' or list[1] == 'VBG'):
            newList.append(list)
        elif (list[1] == 'VBN'):
            newList.append(list)
    untaged = nltk.untag(newList)
    return untaged


def chat_words_conversion(text):
    new_text = []
    for w in text.split():
        if w.upper() in chat_words_list:
            new_text.append(chat_words_map_dict[w.upper()])
        else:
            new_text.append(w)
    return " ".join(new_text)


def remove_html_tags(text):
    pattern = re.compile('<.*?>')
    return pattern.sub(r'', text)


def remove_url(text):
    pattern = re.compile(r'https?://\S+|www\.\S+')
    return pattern.sub(r'', text)


def remove_emoji(text):
    emoji_pattern = re.compile("["
                               u"\U0001F600-\U0001F64F"  # emoticons
                               u"\U0001F300-\U0001F5FF"  # symbols & pictographs
                               u"\U0001F680-\U0001F6FF"  # transport & map symbols
                               u"\U0001F1E0-\U0001F1FF"  # flags (iOS)
                               u"\U00002702-\U000027B0"
                               u"\U000024C2-\U0001F251"
                               "]+", flags=re.UNICODE)
    return emoji_pattern.sub(r'', text)


def remove_punctuation(text):
    text = re.sub(r'[^\w\s]', '', text)
    return text


def remove_repeat_words(text):
    temp = text.split()
    temps = [k for k, g in itertools.groupby(temp)]
    return " ".join(temps)


def remove_stopwords(text):
    final_text = []
    for i in text.split():
        if i.strip().lower() not in stop:
            final_text.append(i.strip().lower())
    return " ".join(final_text)


def remove_numbers(text):
    text = re.sub(r'\d+', '', text)
    return text


def remove_white_space(text):
    text = text.strip()
    return re.sub(" +", " ", text)


# def convert_lowercase(text):
#     lowert = text.lower()
#     return lowert


def get_context (token_list, index, count):
    x = index-count
    y = index+count+1
    if ((x < 0) and (y > len(token_list))):
        #print(token_list[0:len(token_list)])
        new_list =  token_list[0:len(token_list)]
    elif((y > len(token_list)) and (x>= 0)):
        #print(token_list[x:len(token_list)])
        new_list =  token_list[x:len(token_list)]
    elif((x < 0) and (y <= len(token_list))):
        #print(token_list[0:y])
        new_list =  token_list[0:y]
    else:
        #print(token_list[x:y])
        new_list =  token_list[x:y]
    return new_list


def trainTestSplit(inputfile_1, outputfile_1, outputfile_2):
    with open(inputfile_1, 'r') as ip1, open(outputfile_1, 'w') as op1 , open(outputfile_2, 'w') as op2:
        lines = ip1.readlines()
        x = len(lines)
        y =  math.floor(x * 0.8)
        print("x, y", x, y)
        i = 0
        for index, line in enumerate(lines):
            if (y > (index+1)):
                op1.write(line)
                i = i+1
                ("index and i:", index, i)
            else:
                op2.write(line)
                #i = i+1
            if not line:
                ip1.close()
                op1.close()
                op2.close()
    return None




# Clean all the input file
def cleaning(text):
    text1 = chat_words_conversion(text)
    text2 = remove_html_tags(text1)
    text3 = remove_url(text2)
    text4 = remove_emoji(text3)
    text5 = remove_punctuation(text4)
    text6 = remove_stopwords(text5)
    text7 = remove_repeat_words(text6)
    text8 = remove_numbers(text7)
    text9 = remove_white_space(text8)
    return text9


# -------------- Methods End ------------------ #


# --------------- Text Pre-processing and Bigram counting ---------------- #

# 1. Replacing chat words with its abbreviations
# List of chat words
chat_words = """
AFAIK=As Far As I Know
ASAP=As Soon As Possible
ATK=At The Keyboard
ATM=At The Moment
A3=Anytime Anywhere Anyplace
BTW=By The Way
B4=Before
FAQ=Frequently Asked Questions
FC=Fingers Crossed
FWIW=For What It's Worth
FYI=For Your Information
GAL=Get A Life
GG=Good Game
GN=Good Night
GMTA=Great Minds Think Alike
GR8=Great
G9=Genius
IC=I See
IMHO=In My Honest Opinion
IMO=In My Opinion
IOW=In Other Words
IRL=In Real Life
LOL=Laughing Out Loud
LTNS=Long Time No See
L8R=Later
MTE=My Thoughts Exactly
M8=Mate
NRN=No Reply Necessary
OIC=Oh I See
PITA=Pain In The A..
PRT=Party
PRW=Parents Are Watching
ROFL=Rolling On The Floor Laughing
ROFLOL=Rolling On The Floor Laughing Out Loud
ASL=Age, Sex, Location
THX=Thank You
U=You
U2=You Too
U4E=Yours For Ever
WB=Welcome Back
WTG=Way To Go!
W8=Wait
"""

stop = set(stopwords.words('english'))

# Separate chat word short forms from above list
chat_words_map_dict = {}
chat_words_list = []
for line in chat_words.split("\n"):
    if line != "":
        cw = line.split("=")[0]
        cw_expanded = line.split("=")[1]
        chat_words_list.append(cw)
        chat_words_map_dict[cw] = cw_expanded
chat_words_list = set(chat_words_list)


# 3. Bigram counting after filtering Noun and adjectives with POS tagging
startTime2 = time.time()
with open(input_file, 'r') as tf:
    for line in tf:
        word_tokens = word_tokenize(line)
        tagged = nltk.pos_tag(word_tokens)
        tokens = filter_NVAdjAdv(tagged)
        newTokens = tokenize_lemmatize(tokens)
        #print("NewTokens",newTokens)
        text = " ".join(newTokens)
        text1 = cleaning(text)
        token_list = word_tokenize(text1)
        #print("token_list", token_list)
        range = 20
        for i, word in enumerate(text1.split()):
            if (word == 'night') :      #or (word == 'nights')
                new_list = get_context(token_list, i, range)
                new_text = " ".join(new_list)
                op_night.write(new_text)
                op_night.write("\n")
                vocab_set1 = write_dic(new_list, vocab_set1)
                #set1_class1 = write_dic(new_list, set1_class1)
            elif (word == 'seat'): # or (word == 'seats'):
                new_list = get_context(token_list, i, range)
                new_text = " ".join(new_list)
                op_seat.write(new_text)
                op_seat.write("\n")
                vocab_set1 = write_dic(new_list, vocab_set1)
                #set1_class2 = write_dic(new_list, set1_class2)
            elif (word == 'kitchen') : # or (word == 'kitchens'):
                new_list = get_context(token_list, i, range)
                new_text = " ".join(new_list)
                op_kitchen.write(new_text)
                op_kitchen.write("\n")
                vocab_set2 = write_dic(new_list, vocab_set2)
                #set2_class1 = write_dic(new_list, set2_class1)
            elif (word == 'cough'):
                new_list = get_context(token_list, i, range)
                new_text = " ".join(new_list)
                op_cough.write(new_text)
                op_cough.write("\n")
                vocab_set2 = write_dic(new_list, vocab_set2)
                #set2_class2 = write_dic(new_list, set2_class2)
            elif (word == 'car') : # or (word == 'cars'):
                new_list = get_context(token_list, i, range)
                new_text = " ".join(new_list)
                op_car.write(new_text)
                op_car.write("\n")
                vocab_set3 = write_dic(new_list, vocab_set3)
                #set3_class1 = write_dic(new_list, set3_class1)
            elif (word == 'bike'): # or (word == 'bikes'):
                new_list = get_context(token_list, i, range)
                new_text = " ".join(new_list)
                op_bike.write(new_text)
                op_bike.write("\n")
                vocab_set3 = write_dic(new_list, vocab_set3)
                #set3_class2 = write_dic(new_list, set3_class2)
                vocab_set4 = write_dic(new_list, vocab_set4)
                #set4_class2 = write_dic(new_list, set4_class2)
            elif (word == 'manufacturer'):
                new_list = get_context(token_list, i, range)
                new_text = " ".join(new_list)
                op_manufacturer.write(new_text)
                op_manufacturer.write("\n")
                vocab_set4 = write_dic(new_list, vocab_set4)
                #set4_class1 = write_dic(new_list, set4_class1)
            elif (word == 'big') : # or (word == 'bigger')):
                new_list = get_context(token_list, i, range)
                new_text = " ".join(new_list)
                op_big.write(new_text)
                op_big.write("\n")
                vocab_set5 = write_dic(new_list, vocab_set5)
                #set5_class1 = write_dic(new_list, set5_class1)
            elif (word == 'small') : # or (word == 'smaller'):
                new_list = get_context(token_list, i, range)
                new_text = " ".join(new_list)
                op_small.write(new_text)
                op_small.write("\n")
                vocab_set5 = write_dic(new_list, vocab_set5)
                #set5_class2 = write_dic(new_list, set5_class2)
            elif (word == 'huge'):
                new_list = get_context(token_list, i, range)
                new_text = " ".join(new_list)
                op_huge.write(new_text)
                op_huge.write("\n")
                vocab_set6 = write_dic(new_list, vocab_set6)
                #set6_class1 = write_dic(new_list, set6_class1)
            elif (word == 'heavy'):
                new_list = get_context(token_list, i, range)
                new_text = " ".join(new_list)
                op_heavy.write(new_text)
                op_heavy.write("\n")
                vocab_set6 = write_dic(new_list, vocab_set6)
                #set6_class2 = write_dic(new_list, set6_class2)
        if not line:
            tf.close()
            # op_night.close()
            # op_seat.close()
            # op_kitchen.close()
            # op_cough.close()
            # op_car.close()
            break

    # print("Vocab in context set 1", vocab_set1)
    # print("Vocab in context set 2", vocab_set2)
    # print("Vocab in context set 3", vocab_set3)
    # print("Vocab in context set 4", vocab_set4)
    # print("Vocab in context set 5", vocab_set5)
    # print("Vocab in context set 6", vocab_set6)


dicToText(vocab_set1, set1_vocab)
dicToText(vocab_set2, set2_vocab)
dicToText(vocab_set3, set3_vocab)
dicToText(vocab_set4, set4_vocab)
dicToText(vocab_set5, set5_vocab)
dicToText(vocab_set6, set6_vocab)

trainTestSplit('night.txt', 'night_train.txt', 'night_test.txt')
trainTestSplit('seat.txt', 'seat_train.txt', 'seat_test.txt')
trainTestSplit('kitchen.txt', 'kitchen_train.txt', 'kitchen_test.txt')
trainTestSplit('cough.txt', 'cough_train.txt', 'cough_test.txt')
trainTestSplit('car.txt', 'car_train.txt', 'car_test.txt')
trainTestSplit('bike.txt', 'bike_train.txt', 'bike_test.txt')
trainTestSplit('manufacturer.txt', 'manufacturer_train.txt', 'manufacturer_test.txt')
trainTestSplit('big.txt', 'big_train.txt', 'big_test.txt')
trainTestSplit('small.txt', 'small_train.txt', 'small_test.txt')
trainTestSplit('huge.txt', 'huge_train.txt', 'huge_test.txt')
trainTestSplit('heavy.txt', 'heavy_train.txt', 'heavy_test.txt')


