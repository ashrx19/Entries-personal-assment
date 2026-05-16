def palindrome_check(string):
    case=False
    if(string == string[::-1]):
        case=True
    return case
string="racecar"
print(palindrome_check(string))