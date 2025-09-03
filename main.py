import random

# Welcome letter with user
print("""         *** Welcome to { Hangman } game ***

                       +---+
                       |   |
                       O   |
                      /|\  |
                      / \  |
                           |
                     =========

""")

# words list
words_list="beautiful","bad","good","cheap"


# Computer choice 
words=random.choice(words_list)


# Drawing places writing the letters "_"
places=[]
for y in words:
  places.append("_")

print(" ".join(places))


# Ask from user enter a letter


# 'Hangman' pictures
Hangman=['''
  +---+
  |   |
      |
      |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
      |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========''']


# Repeated lettes=[]
R_letters=[]


# life number
life=6


# Make loop

while life > 0 and "_" in places:
  letter=input("\n-Enter a letter :")

  for x in range(len(words)):
  
    
    if  words[x] == letter.lower() :
      places[x]=letter
  if letter.lower() in words:    
    print(f"\n        << You have {life} tries again >>")
    print(" ".join(places))
  


    
  elif letter in R_letters:
      print(f"\n        << You have {life} tries again >>\n * You indeed choose this character alredy *")
      

  elif   letter.lower() not in words:
      life -= 1
    
      #  x --> pictures number
      a= 6 - life
      print(Hangman[a])
    
      print(f"\n        << You have {life} tries again >> ")
      R_letters.append(letter)

# In end
if "_" in places:
  print("""
      +---+
      |   |
      O   |
     /|\  |
     / \  |
          |
   =========
  
  """)

else:
  print("""
                      *******
                      YOU WIN
                      *******
  
  """)