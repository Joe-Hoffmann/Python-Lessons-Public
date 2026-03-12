alphabet = ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]
direction = input("Type 'encode' to encrypt, type 'decode' to decrypt: ").lower()
text = input("Enter your message: \n").lower()
shift = int(input("Enter the shift number: \n"))

def caeser(word, shift, direction):
    output = ""
    if direction == "decode":
            shift *= -1
    for p in word:
        if p not in alphabet:
             output += p
        else:
            cipher = alphabet.index(p) + shift
            cipher %= len(alphabet) #basically loops for you, position letter + shift ex. z(25) + shift (4) = 29 % 26 = position 3 or D 
            output += alphabet[cipher]
    print(f"Here is your {direction}d result: {output}")

caeser(text, shift, direction)