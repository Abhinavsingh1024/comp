import re

def get_tokens(source_string):
    regex_patterns = [
        ('NUM', r'\d+'), 
        ('OPERATOR', r'[+\-*/]'), 
        ('VAR', r'[a-zA-Z_]\w*')
    ]
    
    # Building the compiled regex pattern using f-strings
    compiled_regex = '|'.join(f'(?P<{name}>{pattern})' for name, pattern in regex_patterns)
    
    result_list = []
    match_objects = re.finditer(compiled_regex, source_string)
    
    # Iterating through matches to build the final list
    for match in match_objects:
        result_list.append((match.lastgroup, match.group()))
        
    return result_list

if __name__ == '__main__':
    print(get_tokens("result = 100 + 50"))