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


lemmatizer = WordNetLemmatizer()

# Read input and output filenames from command line

# if len(sys.argv) != 3:
#     raise ValueError('Please enter input and output file names: ')

input_file = 'amazon_reviews.txt'  # 'amazon_reviews.txt' or temp.txt
output_file1 = 'output.txt'
output_file2 = 'token_count.txt'

# input_file = sys.argv[1]
# output_file = sys.argv[2]
bigramsWithoutPOS = 'bigram1.txt'
#bigramsWithPOS = 'bigram2.txt'


# ----------- All Methods Defined Here ---------------- #

def tokenize_lemmatize(text):
    word_tokens = word_tokenize(text)
    # provide context i.e. part-of-speech
    lemmas = [lemmatizer.lemmatize(word, pos='v') for word in word_tokens]
    return lemmas


def tokenize_stemming(text):
    word_tokens = word_tokenize(text)
    ps = PorterStemmer()
    root = [ps.stem(word) for word in word_tokens]
    return root


def filter_NVAdjAdv(tokens):
    newList = []
    for list in tokens:
        if (list[1] == 'JJ') or (list[1] == 'JJR'):
            newList.append(list)
        elif (list[1] == 'JJS') or (list[1] == 'NN'):
            newList.append(list)
        elif (list[1] == 'NNS') or (list[1] == 'NNP'):
            newList.append(list)
        elif list[1] == 'NNPS':
            newList.append(list)
    # print("newList", newList)
    # for items in newList:
    #     if (items[1] == ('JJ' or 'JJR' or 'JJS')) and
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

# 2. Text preprocessing and calculating and saving bigrams without part of speach tagging

# Clean text, count bigrams and save it in dictionary d (Which is internally implemented as hash function)
startTime1 = time.time()
d = {}  # dictionary to save all bigrams
dw = {}  # dictionary to save count of unique words
with io.open(input_file, 'r') as ip, io.open(output_file1, 'w') as op, io.open(bigramsWithoutPOS, 'w') as b1:
        for line in ip:
            texts = cleaning(line)
            tokens = tokenize_lemmatize(texts)
            bigrams = [(tokens[i - 1], tokens[i]) for i in range(1, len(tokens))]
            for c in set(bigrams):
                count = bigrams.count(c)
                if (d.get(c) != None):  # if pair not occur first time
                    new_count = count + d.get(c)
                    d.update({c: new_count})
                else:  # pair come first time
                    d.setdefault(c, count)
            for token in set(tokens):
                cnt = tokens.count(token)
                if (dw.get(token) != None):  # already in dictionary
                    n_cnt = cnt + dw.get(token)
                    dw.update({token: n_cnt})
                else:    # token not yet in dictionary
                    dw.setdefault(token, cnt)
                # print("dw is ", dw)
            if not line:
                break

        print("\n total unique tokens are: ", len(dw), "\n")

        print("Total bigrams without POS tagging", len(d))
        # Printing top 100 bigrams in output file and saving all other in other text file
        sorted_values = sorted(d.items(), key=lambda x: x[1])  # sorting bigrams in reverse frequency of occurrence
        print("Top 100 bigrams and their frequencies calculated without POS tagging \n")
        i = 0
        for elem in reversed(sorted_values):
            string = str(elem)
            b1.write(string)
            b1.write("\n")
            if i <= 100:
                print(i+1, string)
                i = i+1
            if not line:
                b1.close()
                break
        sorted_values = []
        d.clear()
        executionTime1 = (time.time() - startTime1)
        print('Execution time for bigrams calculation without POS in seconds: ' + str(executionTime1))

# 3. Bigram counting after filtering Noun and adjectives with POS tagging
startTime2 = time.time()
newDic = {}
with open(input_file, 'r') as tf:
    for line in tf:
        tokens = tokenize_lemmatize(line)
        tagged = nltk.pos_tag(tokens)
        newTokens = filter_NVAdjAdv(tagged)
        text = " ".join(newTokens)
        text1 = cleaning(text)
        token = tokenize_lemmatize(text1)
        bigrams = [(token[i - 1], token[i]) for i in range(1, len(token))]
        for c in set(bigrams):
            count = bigrams.count(c)
            if (newDic.get(c) != None):
                new_count = count + newDic.get(c)
                newDic.update({c: new_count})
            else:
                newDic.setdefault(c, count)
        if not line:
            tf.close()
            break

print("Total bigrams with POS tagging", len(newDic))

with io.open(output_file1, 'a') as of1:
    sorted_values = sorted(newDic.items(), key=lambda x: x[1])
    i = 0 # len(sorted_values) -1
    print("\n Top 100 bigrams and their frequencies (calculated with POS tagging) \n")
    for elem in reversed(sorted_values):
        string = str(elem)
        of1.write(string)
        of1.write("\n")
        if i <= 100:
            print(i+1, string)
            i = i+1
        if not line:
            of1.close()
            break

newDic.clear()
sorted_values = []
executionTime2 = (time.time() - startTime2)
print('Execution time for bigrams calculation with POS in seconds: ' + str(executionTime2))


with open(output_file2, 'a') as of2:
    for key, val in dw.items():
        elem = (key, val)
        string = str(elem)
        of2.write(string)
        of2.write("\n")
        if not line:
            of2.close()
            break
