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

# if len(sys.argv) != 3:
#     raise ValueError('Please enter input and output file names: ')
op_night_test = 'night_test.txt'
op_seat_test = 'seat_test.txt'
op_kitchen_test = 'kitchen_test.txt'
op_cough_test = 'cough_test.txt'
op_car_test = 'car_test.txt'
op_bike_test = 'bike_test.txt'
op_manufacturer_test = 'manufacturer_test.txt'
op_bike2_test = 'bike2_test.txt'
op_big_test = 'big_test.txt'
op_small_test = 'small_test.txt'
op_huge_test = 'huge_test.txt'
op_heavy_test = 'heavy_test.txt'


# replaced_content = ""
# with open(op_night_test, 'r') as op:
#     for line in op:
#         word_tokens = word_tokenize(line)
#         for i, word in enumerate(line.split()):
#             # print("word", word)
#             if (word == 'night') or (word == 'night'):
#                 word_tokens[i] = 'nightseat'
#                 replaced_content = replaced_content + (" ".join(word_tokens))+ "\n"
#                 break
#
# print("new Tests \n", replaced_content)
# op.close()
# op = open(op_night_test, 'w')
# op.write(replaced_content)
# op.close()
#
# replaced_content = ""
# with open(op_seat_test, 'r') as op:
#     for line in op:
#         word_tokens = word_tokenize(line)
#         for i, word in enumerate(line.split()):
#             # print("word", word)
#             if (word == 'seat') or (word == 'seats'):
#                 word_tokens[i] = 'nightseat'
#                 replaced_content = replaced_content + (" ".join(word_tokens))+ "\n"
#                 break
#
# print("new Tests \n", replaced_content)
# op.close()
# op = open(op_seat_test, 'w')
# op.write(replaced_content)
# op.close()
#
# replaced_content = ""
# with open(op_kitchen_test, 'r') as op:
#     for line in op:
#         word_tokens = word_tokenize(line)
#         for i, word in enumerate(line.split()):
#             if (word == 'kitchen') or (word == 'kitchens'):
#                 word_tokens[i] = 'kitchencough'
#                 replaced_content = replaced_content + (" ".join(word_tokens))+ "\n"
#                 break
#
# #print("new Tests \n", replaced_content)
# op.close()
# op = open(op_kitchen_test, 'w')
# op.write(replaced_content)
# op.close()
#
# replaced_content = ""
# with open(op_cough_test, 'r') as op:
#     for line in op:
#         word_tokens = word_tokenize(line)
#         for i, word in enumerate(line.split()):
#             if (word == 'cough') :
#                 word_tokens[i] = 'kitchencough'
#                 replaced_content = replaced_content + (" ".join(word_tokens))+ "\n"
#                 break
#
# #print("new Tests \n", replaced_content)
# op.close()
# op = open(op_cough_test, 'w')
# op.write(replaced_content)
# op.close()
#
#
# replaced_content = ""
# with open(op_car_test, 'r') as op:
#     for line in op:
#         word_tokens = word_tokenize(line)
#         for i, word in enumerate(line.split()):
#             if (word == 'car') or (word == 'cars'):
#                 word_tokens[i] = 'carbike'
#                 replaced_content = replaced_content + (" ".join(word_tokens))+ "\n"
#                 break
#
# #print("new Tests \n", replaced_content)
# op.close()
# op = open(op_car_test, 'w')
# op.write(replaced_content)
# op.close()
#
# replaced_content = ""
# with open(op_bike_test, 'r') as op:
#     for line in op:
#         word_tokens = word_tokenize(line)
#         for i, word in enumerate(line.split()):
#             if (word == 'bike') or (word == 'bikes') :
#                 word_tokens[i] = 'carbike'
#                 replaced_content = replaced_content + (" ".join(word_tokens))+ "\n"
#                 break
#
# #print("new Tests \n", replaced_content)
# op.close()
# op = open(op_bike_test, 'w')
# op.write(replaced_content)
# op.close()


replaced_content = ""
with open(op_manufacturer_test, 'r') as op:
    for line in op:
        word_tokens = word_tokenize(line)
        for i, word in enumerate(line.split()):
            if (word == 'manufacturer') :
                word_tokens[i] = 'manufacturerbike'
                replaced_content = replaced_content + (" ".join(word_tokens))+ "\n"
                break

#print("new Tests \n", replaced_content)
op.close()
op = open(op_manufacturer_test, 'w')
op.write(replaced_content)
op.close()

replaced_content = ""
with open(op_bike2_test, 'r') as op:
    for line in op:
        word_tokens = word_tokenize(line)
        for i, word in enumerate(line.split()):
            if (word == 'bike') : # or (word == 'bikes') :
                word_tokens[i] = 'manufacturerbike'
                replaced_content = replaced_content + (" ".join(word_tokens))+ "\n"
                break

#print("new Tests \n", replaced_content)
op.close()
op = open(op_bike2_test, 'w')
op.write(replaced_content)
op.close()


# replaced_content = ""
# with open(op_big_test, 'r') as op:
#     for line in op:
#         word_tokens = word_tokenize(line)
#         for i, word in enumerate(line.split()):
#             if (word == 'big') or (word == 'bigger') :
#                 word_tokens[i] = 'bigsmall'
#                 replaced_content = replaced_content + (" ".join(word_tokens))+ "\n"
#                 break
#
# #print("new Tests \n", replaced_content)
# op.close()
# op = open(op_big_test, 'w')
# op.write(replaced_content)
# op.close()
#
# replaced_content = ""
# with open(op_small_test, 'r') as op:
#     for line in op:
#         word_tokens = word_tokenize(line)
#         for i, word in enumerate(line.split()):
#             if (word == 'small') or (word == 'smaller') :
#                 word_tokens[i] = 'bigsmall'
#                 replaced_content = replaced_content + (" ".join(word_tokens))+ "\n"
#                 break
#
# #print("new Tests \n", replaced_content)
# op.close()
# op = open(op_small_test, 'w')
# op.write(replaced_content)
# op.close()
#
#
# replaced_content = ""
# with open(op_huge_test, 'r') as op:
#     for line in op:
#         word_tokens = word_tokenize(line)
#         for i, word in enumerate(line.split()):
#             if (word == 'huge') :
#                 word_tokens[i] = 'hugeheavy'
#                 replaced_content = replaced_content + (" ".join(word_tokens))+ "\n"
#                 break
#
# #print("new Tests \n", replaced_content)
# op.close()
# op = open(op_huge_test, 'w')
# op.write(replaced_content)
# op.close()
#
# replaced_content = ""
# with open(op_heavy_test, 'r') as op:
#     for line in op:
#         word_tokens = word_tokenize(line)
#         for i, word in enumerate(line.split()):
#             if (word == 'heavy') :
#                 word_tokens[i] = 'hugeheavy'
#                 replaced_content = replaced_content + (" ".join(word_tokens))+ "\n"
#                 break
#
# #print("new Tests \n", replaced_content)
# op.close()
# op = open(op_heavy_test, 'w')
# op.write(replaced_content)
# op.close()