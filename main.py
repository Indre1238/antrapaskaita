#Sukurti du kintamuosius. Jiems priskirti savo mylimo aktoriaus vardą ir pavardę
# kaip stringus (Jonas Jonaitis). Atspausdinti trumpesnį stringą.
from dataclasses import replace
from operator import and_
from shlex import split

#mylist = ["apple", "banana", "cherry"]
#x = len(mylist)
name = 'Jonas'
sur_name = 'Jonaitis'
if len(name) < len(sur_name):
    print(name)
else:
    print(sur_name)


#Sukurti du kintamuosius. Jiems priskirti savo mylimo aktoriaus vardą ir pavardę kaip stringus.
# Vardą atspausdinti tik didžiosiom raidėm, o pavardę tik mažosioms. (LEONARDO dicaprio)

name = 'Angelina'
sur_name = 'Jolie'
name = name.upper()
sur_name = sur_name.lower()
print(name)
print(sur_name)

#Sukurti du kintamuosius. Jiems priskirti savo mylimo aktoriaus vardą ir pavardę kaip stringus.
# Sukurti trečią kintamąjį ir jam priskirti stringą, sudarytą iš pirmų vardo ir pavardės kintamųjų reikšmių raidžių.
# Jį atspausdinti. (LD)


name = 'Angelina'
sur_name = 'Jolie'
c = name[0] + sur_name[0]
print(c)


#Sukurti du kintamuosius. Jiems priskirti savo mylimo aktoriaus vardą ir pavardę kaip stringus.
# Sukurti trečią kintamąjį ir jam priskirti stringą, sudarytą iš trijų paskutinių vardo ir pavardės kintamųjų raidžių.
# Jį atspausdinti.

name = 'Angelina'
sur_name = 'Jolie'
c = name[-3:] + sur_name[-3:]
print(c)

#Sukurti kintamąjį su stringu: "An American in Paris".
# Jame vis`as “a” (didžiąsias ir mažąsias) pakeisti žvaigždutėm “*”.
# Rezultatą atspausdinti.
#pirmas replace("a", "*") → pakeičia visas mažąsias a
#antras replace("A", "*") → pakeičia visas didžiąsias A

a = "An American in Paris"
a = a.replace('a' , '*').replace('A', '*')
print(a)

#Sukurti kintamąjį su stringu: "An American in Paris".
# Jame ištrinti visas balses. Rezultatą atspausdinti.
# Kodą pakartoti su stringais: "Breakfast at Tiffany's", "2001: A Space Odyssey" ir "It's a Wonderful Life".
text = "An American in Paris"
text = text.upper()
text = text.lower()
text = text.replace('a','')
text = text.replace('e','')
text = text.replace('i', '')
text = text.replace('o', '')
text = text.replace('u', '')
print(text)

#"Breakfast at Tiffany's"

text = "Breakfast at Tiffany's"
text = text.replace('a','').replace('A','')
text = text.replace('e','').replace('E','')
text = text.replace('i', '').replace('I','')
text = text.replace('o', '').replace('O','')
text = text.replace('u', '').replace('U','')
print(text)

#"2001: A Space Odyssey" ir "It's a Wonderful Life".

import re

text =  "2001: A Space Odyssey"
result = re.sub('[aeiou]', '', text, flags=re.I)
print(result)

#"It's a Wonderful Life".
text = "It's a Wonderful Life"
result = re.sub('[aeiou]', '', text, flags=re.I)
print(result)


#result = re.sub('[aeiou]', '', text, flags=re.I)
#print(result)


#Stringe, kurį generuoja toks kodas: starWars = "Star Wars: Episode " + (" " * random.randint(1, 9)) + str(random.randint(1, 7))
# + " - A New Hope" Surasti ir atspausdinti epizodo numerį.
#starWars = "Star Wars: Episode " + (" " * random.randint(1, 9)) + str(random.randint(1, 7)) + " - A New Hope"

import random
film = "Star Wars: Episode " + (" " * random.randint(1, 9)) + str(random.randint(1, 7)) + " - A New Hope"
print(film)
print(len(film))
film = film.split(" Episode ")
print(film)
film[1] = film[1].split(" - A New Hope")
print(film[1])
episode = film[1][0].strip()
print(episode)

#"  hello  apple  ".strip()
#'hello  apple'

#my_handle(self):
   # sentence = ' hello  apple  '
   # sentence.strip()



#txt = "hello, my name is Peter, I am 26 years old"
#x = txt.split(", ")
#print(x

#user_input = "Deborah Lopez 30"
#>>> user_data = user_input.split()
#>>> user_data
#['Deborah', 'Lopez', '30']
#>>> name, surname, age = user_data
#>>> print(f"Welcome {name}! You're {age} years old.")
#Welcome Deborah! You're 30 years old.

#Sukurk stringą su žodžiu.
 #Atspausdink „Sutampa“, jei pirmoji ir paskutinė raidė vienoda (naudok word[0] ir word[-1]), kitaip „Nesutampa“.

text = 'sniegas'
print(text)
c =


