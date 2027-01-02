#Level 1
#1. Print the length of a word
word = input ("Type a word: ")
print (len(word))

#2. Convert a sentence to uppercase
word_1 = input ("Type a sentence: ").upper()
print(word_1)

#3. Print the first and last character of a word
word_2 = input ("Type a word: ")
print(word_2[:1], word_2[-1])


#Level 2
#1. Count vowels in a sentence
word_3 = input ("Type a sentence: ").lower()
print (sum(word_3.count(v) for v in "aeiou")) #Sum adds the count together; count only takes one argument

#2. Reverse a word
word_4 = input ("Type a word: ")
reverse_word = word_4[::-1]
print (reverse_word)

#3. Ask for a full name and print each part on a separate line
full_name = input ("Input your full name: ")
for part in full_name.split():
    print(part)


#Level 3
#1. Check whether a word is a palindrome, ignoring capitalization
word_5 = input ("Input a word: ").lower()
palindrome = word_5 == word_5[::-1] #This checks the word to and fro since a palindrome is a word that has the same spelling front and back
print (palindrome)

#2. Build an acronym from a phrase
phrase_1 = input("Type a phrase: ")
acronym = "".join(word[0].upper() for word in phrase_1.split()) #Split turns the phrase into a list of words, [0] takes the first character of each word, Upper capitalizes each letter, Join glues the letter together
print (acronym)


#3. Report a sentence's character count, word cound and vowel count
word_6 = input("Type a sentence: ").lower()
print(len(word_6)) #char count
print(len(word_6.split())) #word count
print(sum(word_6.count(v) for v in "aeiou")) #Vowel count