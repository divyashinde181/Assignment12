#accepts one character and checks whether it is vowel or consonant
character=input("Enter a Character:")

if character.lower() in "aeiou":
    print("it is a vowel")
else:
    print("it is consonant")