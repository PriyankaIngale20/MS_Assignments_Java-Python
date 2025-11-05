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
from sklearn import metrics
import pandas as pd

# if len(sys.argv) != 7:
#     raise ValueError('Please enter input file name which has bigrams: ')

set_vocab = 'set4_vocab.txt'     # sys.argv[1]
class1_train = 'manufacturer_train.txt' # sys.argv[2]
class2_train = 'bike_train.txt'  # sys.argv[3]
class1_test = 'manufacturer_test.txt'   # sys.argv[4]
class2_test = 'bike2_test.txt'   # sys.argv[5]
#predicted_class = 'output_prediction.txt'  # sys.argv[6]


vocab_set = {}
class1_train_dic ={}
class2_train_dic ={}
class1_test_dic ={}
class2_test_dic ={}
cond_prob_class1 = {}  # to save conditional probability of words from test corpus - class1
cond_prob_class2 = {}


def read_textToDic(input_file):
    dic ={}
    with open(input_file, 'r') as inf:
        for line in inf:
            line= re.sub(r'\n', '', line)
            line= re.sub(r"[\(\)\'\']", '', line)
            ln= line.split(',')
            dic.update({ln[0]:ln[1]})
    return dic


def write_dic(filename):
    dic ={}
    with open(filename, 'r') as tf:
        for line in tf:
            token_list = word_tokenize(line)
            for token in set(token_list):
                cnt = token_list.count(token)
                if (dic.get(token) != None):  # already in dictionary
                    n_cnt = cnt + dic.get(token)
                    dic.update({token: n_cnt})
                else:    # token not yet in dictionary
                    dic.setdefault(token, cnt)
            if not line:
                tf.close()
                break
    return dic

def count_total_tokens(dic):
    numOfTokens = 0
    for value in dic.values():
        numOfTokens = numOfTokens+value
    return numOfTokens

def cal_cond_prob(test_dic, train_dic, v, classcount, cp_dic):
    numOfTokens = 0
    for key in test_dic.keys():
        count_wc = train_dic.get(key, 0)
        cp = (count_wc+1)/(classcount+v)
        cp_dic.setdefault(key, cp)
    return cp_dic


# ....... code for training model on dataset .......
vocab_set = read_textToDic(set_vocab)
#print(vocab_set)

class1_train_dic = write_dic(class1_train)
#print(class1_train_dic)
class2_train_dic = write_dic(class2_train)
#print(class2_train_dic)

class1_test_dic = write_dic(class1_test)
#print(class1_test_dic)
class2_test_dic = write_dic(class2_test)
#print(class2_test_dic)


# Calculating prior probability of class
with open(class1_train, 'r') as ct1:
    N1 = len(ct1.readlines())
    #print("N1:", N1)
    ct1.close()

with open(class2_train, 'r') as ct2:
    N2 = len(ct2.readlines())
    #print("N2:", N2)
    ct2.close()

# The probability of each class (from training data)
prior_class1 = N1/(N1+N2)
prior_class2 = N2/(N1+N2)

#print("prior_class1", prior_class1)
#print("prior_class2", prior_class2)

# Count of vocabulary of context words
mod_vocab = len(vocab_set)

# count(c) = number of tokens in training of respective class
count_class1 = count_total_tokens(class1_train_dic)
#print("count_class1:", count_class1)
count_class2 = count_total_tokens(class2_train_dic)
#print("count_class2:", count_class2)

# calculating conditional probability of test data for both classes and saving them in dictonary
cond_prob_class1 = cal_cond_prob(class1_test_dic, class1_train_dic, mod_vocab, count_class1, cond_prob_class1)
cond_prob_class2 = cal_cond_prob(class2_test_dic, class2_train_dic, mod_vocab, count_class2, cond_prob_class2)

#print("CP class1", cond_prob_class1)
#print("CP class2", cond_prob_class2)

# CP for words which are not in training sets

NCP1 = 1/(mod_vocab+count_class1)
NCP2 = 1/(mod_vocab+count_class2)
# print("NCP1:", NCP1, "NCP2", NCP2)

# ..... code to predict class .....

new_lines = ""
y_actual = []
y_predict = []

with open(class1_test, 'r') as ct1: # open(predicted_class, 'a') as pc:
    # print("For night_test file predictions")
    for line in ct1:
        y_actual.append(1)
        class1_prob = prior_class1
        class2_prob = prior_class2
        word_tokens1 = word_tokenize(line)
        for word in word_tokens1:
            c1pw = cond_prob_class1.get(word, NCP1)
            #print("Word and prob C1", word, c1pw)
            class1_prob = class1_prob * c1pw
            #print("class1_prob", class1_prob)
            c2pw = cond_prob_class2.get(word, NCP2)
            #print("Word and prob C2", word, c2pw)
            class2_prob = class2_prob * c2pw
            #print("class2_prob", class2_prob)
            #print("in for loop")

        # print("class1_prob", class1_prob, "class2_prob", class2_prob)
        if (class1_prob > class2_prob):
            #print("night_test Predicted class is Class 1")
            y_predict.append(1)
        else:
            #print("night_test Predicted class is Class 2")
            y_predict.append(2)
        if not line:
            break

with open(class2_test, 'r') as ct2: # open(predicted_class, 'a') as pc:
    # print("For seat_test file predictions")
    for line in ct2:
        y_actual.append(2)
        class1_prob = prior_class1
        class2_prob = prior_class2
        word_tokens2 = word_tokenize(line)
        for word in word_tokens2:
            c1pw = cond_prob_class1.get(word, NCP1)
            # print("Word and prob C1", word, c1pw)
            class1_prob = class1_prob * c1pw
            c2pw = cond_prob_class2.get(word, NCP2)
            # print("Word and prob C2", word, c1pw)
            class2_prob = class2_prob * c2pw

        # print("class1_prob", class1_prob, "class2_prob", class2_prob)
        if (class1_prob > class2_prob):
            #print("seat_test Predicted class is Class 1")
            y_predict.append(1)
        else:
            #print("seat_test Predicted class is Class 2")
            y_predict.append(2)
        if not line:
            break



c_matrix = metrics.confusion_matrix(y_actual, y_predict)
#print(c_matrix)
print("Word pair class 1 'manufacturer' and class 2 'bike' \nto disambiguate Pseudoword: manufacturerbike")

#print accuracy of model
print("\naccuracy of model", metrics.accuracy_score(y_actual, y_predict))

#print precision value of model
print("precision value of model", metrics.precision_score(y_actual, y_predict))

#print recall value of model
print("recall value of model", metrics.recall_score(y_actual, y_predict), "\n")

y_actual = pd.Series(y_actual, name='Actual class')
y_predict = pd.Series(y_predict, name='Predicted class')

#create confusion matrix
print(pd.crosstab(y_actual, y_predict))