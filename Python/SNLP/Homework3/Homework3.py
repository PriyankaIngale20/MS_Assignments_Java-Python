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
import numpy as np
import random



if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise ValueError('Please enter input and output file names: ')

    print("Program Started")
    lemmatizer = WordNetLemmatizer()
    d_bigrams = {}  # dictionary to save all bigrams
    d_unigrams = {}  # dictionary to save all unibigrams
    d_normalized = {} # dictonary for normalized bigrams
    d_lps_norm = {} # dictonary for normalized bigrams using laplas Add-1 method

    punctuations = '''!()[]{};:"\,<>./?@#$%^&*_~'''
    input_file = sys.argv[1]
    #input_file = 'Shakespear.txt'  # 'amazon_reviews.txt' or temp.txt
    output_file = 'output.txt'

    # Sent1 = "All the world's a stage"
    # Sent2 = "to be or not to be"
    # Sent3 = "astronaut Internet telephone"
    #
    # word1 = 'sleep'
    # word2 = 'love'
    # word3 = 'twitter'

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


    def remove_html_tags(text):
        pattern = re.compile('<.*?>')
        return pattern.sub(r'', text)


    def remove_url(text):
        pattern = re.compile(r'https?://\S+|www\.\S+')
        return pattern.sub(r'', text)


    def remove_punctuation(text):
        no_punc = ""
        for char in text:
            if char not in punctuations:
                no_punc = no_punc + char
        return no_punc


    def remove_numbers(text):
        text = re.sub(r'\d+', '', text)
        return text


    def remove_white_space(text):
        text = text.strip()
        return re.sub(" +", " ", text)


    def convert_lowercase(text):
        lowered = text.lower()
        return lowered


    def remove_dashWith_space(text):
        text = re.sub("[-]", " ", text)
        return text


    def remove_quote(text):
        text = re.sub("^'", "", text)
        text = re.sub("$'", "", text)
        return text


    # Clean all the input file
    def cleaning(text):
        text = remove_html_tags(text)
        text = remove_url(text)
        text = remove_punctuation(text)
        text = remove_numbers(text)
        text = remove_white_space(text)
        text = convert_lowercase(text)
        text = remove_dashWith_space(text)
        text = remove_white_space(text)
        # text = remove_invertedcomma(text)
        return text


    def normalize_bigrams(d1, d2):
        d={}
        for key, val in d2.items():
            # print("val", val)
            # print("val2", d_unigrams.get(key[0]))
            cnt = int(val) / int(d1.get(key[0]))
            # print("bigram and pro", key, cnt)
            d.setdefault(key, cnt)
        return d

    def normalize_laplace(d1, d2):
        d={}
        for key, val in d2.items():
            # print("val", val)
            # print("val2", d_unigrams.get(key[0]))
            cnt = (int(val) +1)/ (int(d1.get(key[0]))+len(d1))
            # print("bigram and pro", key, cnt)
            d.setdefault(key, cnt)
        return d

    def calculate_text_probability(text, dict, flag):
        texts = convert_lowercase(text)
        token = texts.split()
        token.append("</s>")
        token.insert(0, "<s>")
        #print(token)
        brgm = [(token[i - 1], token[i]) for i in range(1, len(token))]
        #print(brgm)
        prob = 0
        for c in brgm:
            #print("bigram", c)
            if (dict.get(c) != None):
                #print(c, dict.get(c))
                #print(c, d_bigrams.get(c))
                prob = prob + math.log(dict.get(c))
            else:
                if flag == 0:
                    #print(c, "0")
                    prob = prob + 0
                else:
                    p = missing_word_prob(c)
                    #print("P", p)
                    prob = prob + p
        if prob != 0:
            probability = np.exp(prob)
        else:
            probability = 0
        return probability


    def missing_word_prob(bigram):
        if (d_unigrams.get(bigram[0]) == None) and (d_unigrams.get(bigram[1]) == None):
            p = math.log((1 / len(d_unigrams)))
        elif (d_unigrams.get(bigram[0]) != None) and (d_unigrams.get(bigram[1]) == None):
            p = math.log((1 / d_unigrams.get(bigram[0]) + len(d_unigrams)))
        else:
            p = math.log((1 / len(d_unigrams)))
        return p

    def make_a_sentence(word1, dict):
        #print(word1)
        lst = get_nextWord_list(word1, dict)
        disp_sent =[] # to hold 8 words to create sentence
        disp_sent.append(word1) # add first word to list
        for x in range(7):
            sorted_values = sorted(lst.items(), key=lambda z:z[1], reverse=True)
            new_lst = sorted_values[:5]
            temp_wlst =[]
            for a, b in new_lst:
                temp_wlst.append(a[1])
                #print("First part", a[1])
            sel = random.choice(temp_wlst)
            #print(sel)
            if sel == '</s>':
                temp_wlst.remove('</s>')
                #print(temp_wlst)
                if len(temp_wlst) != 0:
                    sel = random.choice(temp_wlst)
                    #print("sel 2", sel)
                    disp_sent.append(sel)
            else:
                disp_sent.append(sel)
            lst = get_nextWord_list(sel,dict)
        return disp_sent

    def get_nextWord_list(word, dict):
        lst = {}  #
        keys = dict.keys()
        cnt = 0
        for part1, part2 in sorted(keys, reverse=True):
            if part1 == word:
                key = (part1, part2)
                x = dict.get((word, part2))
                lst.setdefault(key, x)
            else:
                cnt=cnt+1
        if cnt == len(dict):
            temp_d = sorted(dict.items(), key=lambda q:q[1], reverse=True)
            temp_d = temp_d[:100]
            sel = random.choice(temp_d)
            #print("-----", sel[0][0])
            if sel[0][0] == '<s>':
                sel = random.choice(temp_d)
            lst = get_nextWord_list(sel[0][0], dict)
        return lst

with io.open(input_file, 'r') as ip, io.open(output_file, 'w') as op:
    # new_count = 0
    for line in ip:
        # print(len(line))
        if line.strip(): # if len(line) > 1:
            texts = cleaning(line)
            op.write(texts)
            op.write("\n")
            word_tokens = texts.split()  # word_tokenize(texts)
            tokens = []
            tokens.append("<s>")
            for word in word_tokens:
                txt = remove_quote(word)
                tokens.append(txt)
            tokens.append("</s>")
            # print("word_tokens", tokens)
            bigrams = [(tokens[i - 1], tokens[i]) for i in range(1, len(tokens))]
            # print("bigrams", bigrams)
            for c in set(bigrams):
                count = bigrams.count(c)
                if (d_bigrams.get(c) != None):
                    new_count = count + d_bigrams.get(c)
                    d_bigrams.update({c: new_count})
                else:
                    d_bigrams.setdefault(c, count)
            for token in set(tokens):
                cnt = tokens.count(token)
                if (d_unigrams.get(token) != None):  # already in dictionary
                    n_cnt = cnt + d_unigrams.get(token)
                    d_unigrams.update({token: n_cnt})
                else:  # token not yet in dictionary
                    d_unigrams.setdefault(token, cnt)
        if not line:
            break

# ------------------- Normalize by unigrams ------------------ #
print("Top 50 high frequent words")
m = sorted(d_unigrams.items(), key=lambda q:q[1], reverse=True)
print(m[:50])
print("Top 50 high frequent bigrams")
n = sorted(d_bigrams.items(), key=lambda q:q[1], reverse=True)
print(n[:50])

d_normalized = normalize_bigrams(d_unigrams, d_bigrams) # without smoothing

d_lps_norm = normalize_laplace(d_unigrams, d_bigrams) # with smoothing

print("Welcome to the Shakespeare's world\n")

choice = 'y'

while choice == 'y':
    print("Type any sentence to check probability that it is similar to Shakespeare's\n")
    sent = input()
    c1 = calculate_text_probability(sent, d_normalized, 0)
    c2 = calculate_text_probability(sent, d_lps_norm, 1)
    print("Probability of sentence - ", sent, " - without smoothing is:", c1, "\n")
    print("Probability of sentence - ", sent, " - with smoothing is:", c2, "\n")
    print("Enter y to check next sentence probability and n to stop")
    choice = input()

# ------------------- Generate Sentence ------------------ #

choice = 'y'

while choice == 'y':
    print("Type any word check what sentence Shakespeare's corpus generates\n")
    word = input()
    listofwords1 = make_a_sentence(word, d_normalized)
    print("Sentence without LaPlace smoothing - ", ' '.join(listofwords1), ".\n")
    listofwords2 = make_a_sentence(word, d_lps_norm)
    print("Sentence with LaPlace smoothing - ", ' '.join(listofwords2), ".\n")
    print("Enter y to generate next sentence with given word and n to stop")
    choice = input()

