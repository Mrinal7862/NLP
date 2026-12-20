import nltk 
from nltk.tokenize import word_tokenize

nltk.download("punkt_tab")
nltk.download("averaged_perceptron_tagger_eng")

sentence = input("Enter a sentence: ")

words = word_tokenize(sentence)

pos_tags = nltk.pos_tag(words)

print("word & POS Tags")

for word, tag in pos_tags:
    print(word, " : ", tag)