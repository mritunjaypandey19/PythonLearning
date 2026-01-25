word = "Python is powerful and fun learning"
def reverse_sentence(sentence):
    words = sentence.split()
    reversed_words = words[::-1]
    reversed_sentence = ' '.join(reversed_words)
    return reversed_sentence

reversed_word = reverse_sentence(word)
print("Reversed sentence:", reversed_word)


word = "Python is powerful"

# Split the sentence into words
words = word.split()

# Reverse each word and join them back
output = " ".join([w[::-1] for w in words])

print(output) #nohtyP si lufrewop


def rev_words(sent):
    wrd=sent.split()
    opt=' '.join([w[::-1] for w in wrd])
    return opt 

print(rev_words("Python is fun")) #nohtyP si nuf


def rev_sent(sent):
    wrd=sent.split()
    rev_wrd=wrd[::-1]
    opt=' '.join([w for w in rev_wrd])
    return opt

print(rev_sent("Python is fun")) #fun is Python