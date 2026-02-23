import tiktoken

enc = tiktoken.get_encoding("cl100k_base")

text = "ENTER YOUR PROMPT HERE."
tokens = len(enc.encode(text))

# First way to estimate
print("Number of tokens needed:",tokens)

# Second way to estimate
characters = len(text)                                #How many characters? 
print("Number of tokens needed:",characters/4)        #Roughly every 4 characters = 1 token