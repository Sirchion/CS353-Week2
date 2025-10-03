def reverse_function(word):
    return word[::-1]

def reverse_mirror_function(word):
    new_word = word + word[::-1]
    return new_word

def remove_letter_function(word, letter):
    return word.replace(letter, "")

def is_palindrome_function(word):
    if word == reverse_function(word):
        return True
    else:
        return False

def count_substring_function(word, substring):
    return word.count(substring)

def remove_first_substring_function(word, substring):
    return word.replace(substring, "", 1)