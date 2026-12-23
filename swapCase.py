def swap_case(s):
    userOutput = ""
    for i in s:
        if i.islower():
            userOutput += i.upper()
        else:
            userOutput += i.lower()
    return

# if __name__ == '__main__':
s = input()
result = swap_case(s)
print(result)