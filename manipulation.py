#Ask user to enter a sentence
str_manip = input("enter a sentence")
#calculate the length of the sentence
length = len(str_manip)
print("length of the sentence",length)
#find the last letter and replace every occurrence of it with a space
last_letter = str_manip[-1]
new_sentence = str_manip.replace(last_letter,"@")
print("sentence after replacement", new_sentence)
#print the last 3 characters backwards
last_three_backwards = str_manip[-1:-4:-1]
print("last three characters backwards",last_three_backwards)
#create afive letter word using the first3 and last 2 charcters
five_letter_word = str_manip[0:3] + str_manip[-1:-4-1]
print("five letter word", five_letter_word)

