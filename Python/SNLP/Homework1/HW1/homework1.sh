#!/bin/bash
python count_bigrams.py amazon_reviews.txt output.txt
python find_collocations.py output.txt bigram2.txt
