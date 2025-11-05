import os
import io
import glob
import sys
import test
import nltk
#nltk.download('averaged_perceptron_tagger')
from nltk import re
import string
import numpy as np
from collections import OrderedDict
from nltk import word_tokenize, pos_tag
from nltk.stem import WordNetLemmatizer
from nltk.tag import untag
import time
lemmatizer = WordNetLemmatizer()


# if len(sys.argv) != 2:
#     raise ValueError('Please enter input file name which has bigrams: ')
#
#
# input_file1 = sys.argv[1]
# input_file2 = sys.argv[2]

input_file1 = 'bigram1.txt' # "output.txt"
input_file2 = 'token_count.txt'
newDic = {} # to store new bigram and its count
tokenCount = {}  # read count of each token
collocationDictonary={}

def read_textToDic(input_file):
    dic ={}
    # ls=[]
    with open(input_file, 'r') as inf:
        for line in inf:
            line= re.sub(r'\n', '', line)
            line= re.sub(r"[\(\)\'\']", '', line)
            ln= line.split(',')
            if int(ln[2]) >= 6:
                bigrams = (ln[0], ln[1])
                dic.update({bigrams:int(ln[2])})
            else:
                    break
    return dic


def read_tokenToDic(input_file):
    dic ={}
    # ls=[]
    with open(input_file, 'r') as inf:
        for line in inf:
            line= re.sub(r'\n', '', line)
            line= re.sub(r"[\(\)\'\']", '', line)
            ln= line.split(',')
            dic.update({ln[0]:int(ln[1])})
            if not line:
                break
    return dic


def chiSquare_value_calculator(dic, cnt):
    for key, val in dic.items():
        if val >= 1:
            Q11 = val
            Q21 = Q12 = -val
            # print(key[0], key[1])
            # return_values = {(val=val+v)
            for k,v in dic.items():
                if (k[0]==key[0]):
                    Q21 = Q21 + v
                if (k[1]==key[1]):
                    Q12 = Q12 + v
            Q22 = cnt - (Q11+Q12+Q21)
            E11 = (Q11+Q12)*(Q11+Q21)/len(dic)
            E12 = (Q11+Q12)*(Q12+Q22)/len(dic)
            E21 = (Q21+Q22)*(Q11+Q21)/len(dic)
            E22 = (Q21+Q22)*(Q12+Q22)/len(dic)
            chi1 = (Q11-E11)**2/E11
            chi2 = (Q12-E12)**2/E12
            chi3 = (Q21-E21)**2/E21
            chi4 = (Q22-E22)**2/E22
            chi = chi1+chi2+chi3+chi4
            if chi >= 3.841:
                collocationDictonary.update({key:(val, chi)})
                #print("Key, Value chi :", key, val, chi)
        else:
            break
    return collocationDictonary

startTime = time.time()

newDic = read_textToDic(input_file1)
tokenCount = read_tokenToDic(input_file2)
collocationDictonary = chiSquare_value_calculator(newDic, len(tokenCount))
print("Total found collocations are:", len(collocationDictonary))
print("Top 100 collocations are")
i = 0
for elem in collocationDictonary.items():
    if i <= 99 :
        print(i+1, str(elem))
        i = i+1
    else:
        break

newDic.clear()
executionTime = (time.time() - startTime)
print('Execution time for bigrams calculation with POS in seconds: ' + str(executionTime))

