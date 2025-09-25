def caesar_encrypt(text, shift):
    result = ""
    for ch in text:
        if ch.isalpha():
            