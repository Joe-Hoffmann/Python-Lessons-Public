MORSE_CODE_DICT = { 'A':'.-', 'B':'-...',
                    'C':'-.-.', 'D':'-..', 'E':'.',
                    'F':'..-.', 'G':'--.', 'H':'....',
                    'I':'..', 'J':'.---', 'K':'-.-',
                    'L':'.-..', 'M':'--', 'N':'-.',
                    'O':'---', 'P':'.--.', 'Q':'--.-',
                    'R':'.-.', 'S':'...', 'T':'-',
                    'U':'..-', 'V':'...-', 'W':'.--',
                    'X':'-..-', 'Y':'-.--', 'Z':'--..',
                    '1':'.----', '2':'..---', '3':'...--',
                    '4':'....-', '5':'.....', '6':'-....',
                    '7':'--...', '8':'---..', '9':'----.',
                    '0':'-----', ', ':'--..--', '.':'.-.-.-',
                    '?':'..--..', '/':'-..-.', '-':'-....-',
                    '(':'-.--.', ')':'-.--.-'}

def main():
    user_choice = input("Encrypt or Decrypt message or Quit?: ").lower()
    while user_choice != 'quit':
        if user_choice == 'encrypt':
            encrypt()
        elif user_choice == 'decrypt':
            decrypt()
        else:
            return
        user_choice = input("Encrypt or Decrypt message or Quit?: ").lower()

def encrypt():
    morse_code = ''
    text_to_convert = input('Enter the text you would like to convert: ').upper()
    for letter in text_to_convert:
        if letter != ' ':
            morse_code+= f'{MORSE_CODE_DICT[letter]} '
        else:
            morse_code+= ' '
    print(morse_code)

def decrypt():
    code_to_convert = input('Enter the code you would like to convert(Double space for spaces): ')
    decrypt_letters = code_to_convert.split(' ')
    decrypt_code = ''
    for letter in decrypt_letters:
        if letter != '':
            for key, value in MORSE_CODE_DICT.items():
                if value == letter:
                    decrypt_code+= key
        else:
            decrypt_code+= ' '
    print(decrypt_code)

main()