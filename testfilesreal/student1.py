import re

def tokenize(code):
    rules = [
        ('NUMBER',   r'\d+'),
        ('OP',       r'[+\-*/]'),
        ('ID',       r'[a-zA-Z_]\w*')
    ]
    
    tok_regex = '|'.join('(?P<%s>%s)' % pair for pair in rules)
    tokens = []
    
    for mo in re.finditer(tok_regex, code):
        tokens.append((mo.lastgroup, mo.group()))
        
    return tokens

if __name__ == '__main__':
    sample = "result = 100 + 50"
    print(tokenize(sample))