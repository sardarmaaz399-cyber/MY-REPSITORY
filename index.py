# CFG definition
# S -> a S b | ab

def leftmost_derivation(string):
    derivation = ["S"]
    current = "S"
    
    while current != string:
        if "S" in current:
            # always replace the leftmost S
            index = current.index("S")
            # choose the rule based on remaining string
            remaining = string[index:]
            if remaining.startswith("ab"):
                current = current[:index] + "ab" + current[index+1:]
            else:
                current = current[:index] + "aSb" + current[index+1:]
            derivation.append(current)
        else:
            break
    return derivation

def rightmost_derivation(string):
    derivation = ["S"]
    current = "S"
    
    while current != string:
        if "S" in current:
            # replace the rightmost S
            index = current.rindex("S")
            remaining = string[len(current[:index]):]
            if remaining.startswith("ab"):
                current = current[:index] + "ab" + current[index+1:]
            else:
                current = current[:index] + "aSb" + current[index+1:]
            derivation.append(current)
        else:
            break
    return derivation

# Test for string "aaabbb"
string = "aaabbb"
print("Leftmost derivation:")
for step in leftmost_derivation(string):
    print(step)

print("\nRightmost derivation:")
for step in rightmost_derivation(string):
    print(step)
