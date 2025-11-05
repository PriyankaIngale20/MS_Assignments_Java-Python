'''
---------------------------------------------------
  Filename: preprocess.py
  Author:   Kevin Labille
  Date:     August 2017
  Purpose:  Pass through HTML documents
            to remove HTML tags, URL,
            email addresses and punctuation.
---------------------------------------------------
'''


import ply.lex as lex
import sys
import os
import StringIO
import shutil

tokens = [
    "email",
    "textmodifier",
    "url",
    "meta",
    "img",
    "tag",
    "accent",
    "ascii",
    "words",
    "wordt",
    "word",
    "other"
]

def t_textmodifier(t):
    r"([A-Za-z]|[0-9])*\<([bB]|[Ss][Tt][Rr][Oo][Nn][Gg]|[iI]|[sS]|[Ee][mM]|[Mm][Aa][Rr][Kk]|[Ss][Mm][Aa][Ll][Ll]|[Dd][Ee][Ll]|[Ii][Nn][Ss]|[Ss][Uu][Bb]|[Ss][Uu][Pp])\>([A-Za-z]|[0-9])+\<\/([bB]|[Ss][Tt][Rr][Oo][Nn][Gg]|[iI]|[sS]|[Ee][mM]|[Mm][Aa][Rr][Kk]|[Ss][Mm][Aa][Ll][Ll]|[Dd][Ee][Ll]|[Ii][Nn][Ss]|[Ss][Uu][Bb]|[Ss][Uu][Pp])\>([A-Za-z]|[0-9])*"
    processTextModifier(t.value)

def t_email(t):
    r".+@.+"
    pass

def t_url(t):
    r"(((http[s]?:\/\/www))|(http[s]?:\/\/))[A-Za-z0-9_-]+\.[A-Za-z0-9\.\/\%&=\\\?_:;\-~]+"
    pass

def t_meta(t):
    r"\<[Mm][Ee][Tt][Aa][^>]*\>"
    processTag(t.value, 'content="')

def t_img(t):
    r"\<[Ii][Mm][Gg][^>]*\>"
    processTag(t.value, 'alt="')

def t_tag(t):
    r"\<[!\/]?([A-Za-z]|-)+[^>]*\>"
    pass

def t_accent(t):
    r"[A-Za-z]+\&[A-Za-z](grave|acute|circ|tilde|uml|ring);[A-Za-z]+"
    processAccent(t.value)

def t_ascii(t):
    r"\&([A-Za-z}+|#[0-9]+);"
    pass

def t_words(t):
    r"([A-Za-z]|[0-9])+'[Ss]"
    string = t.value
    downcasePrint(string[:-2])

def t_wordt(t):
    r"[A-Za-z]+\'[Tt]"
    string = t.value
    downcasePrint(string[:-2]+"t")

def t_word(t):
    r"[A-Za-z]+[\-\.]?[A-Za-z]+"
    downcasePrint(t.value)

def t_other(t):
    r"\n|."
    pass

def processTextModifier(string):
    start = string.find("<")
    end = string.find(">")
    while start != -1 and end != -1:
        string = string[0:start]+string[end+1:]
        start = string.find("<")
        end = string.find(">")
    downcasePrint(string)

def processTag(string, key):
    start = string.find(key)
    if start == -1 or ((key=='content="') and (string.find('http-equiv') != -1)):
        return
    word = string[start+len(key):]
    end = word.find('"')
    if end == -1:
        return
    words = word[0:end].replace(',','').replace('.','').split(' ')
    for w in words:
        downcasePrint(w)

def processAccent(string):
    start = string.find("&")
    if start == -1:
        return
    end = string.find(";")
    if end == -1:
        return
    downcasePrint(string[0:start]+string[start+1:start+2]+string[end+1:])

def t_error(t):
    raise TypeError("Unknown text '%s'" % (t.value))

def downcasePrint(string):
    stream.write(string.lower())
    stream.write("\n")

if len(sys.argv) != 3:
    print("USAGE: python preprocess <inputDir> <outputDir>")
    sys.exit(-1)

inputDir = sys.argv[1]
outputDir = sys.argv[2]
total = 0
parsed = 0
if not os.path.exists(outputDir):
        os.makedirs(outputDir)
else:
    print("Failed to create output directory. Output directory already exists.");
    sys.exit(-1);

for filename in os.listdir(inputDir):
    total += 1
    with open(inputDir+"/"+filename) as f:
        try:
            print("Parsing file: "+filename)
            contents = f.read()
            stream = StringIO.StringIO()
            lex.lex()
            lex.input(contents)

            while 1: 
                tok = lex.token()
                if not tok: break

            with open(outputDir+'/'+filename+'.txt', 'w') as fd:
                try:
                    stream.seek (0)
                    shutil.copyfileobj (stream, fd)
                    parsed += 1
                except IOError:
                    print("Cannot create output file "+outputDir+"/"+filename+".txt")
                finally:
                    stream.close()

        except IOError:
            print("Cannot read input file "+filename)
        except TypeError:
            print("Something went wrong")

print("Parsed "+str(parsed)+" out of "+str(total)+ " files.")
