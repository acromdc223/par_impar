word = input("ingresa una palabra").lower().strip()

voxal = ['a', 'e', 'i', 'o', 'u']

vowel_counter = 0

for char in word:
    if char in voxal:
        vowel_counter += 1
print (f"vocal: {vowel_counter}")