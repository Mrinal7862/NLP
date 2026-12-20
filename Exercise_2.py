import nltk 
from nltk.stem import PorterStemmer
from nltk.tokenize import word_tokenize

nltk.download('punkt_tab')

ps = PorterStemmer()

sentence = input("Enter the sentece: ")
words = word_tokenize(sentence)

print("Original words: ")
print(words)

print("Stemmed words")
for word in words: 
    print(word, "--->", ps.stem(word))