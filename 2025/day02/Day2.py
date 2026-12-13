from utils import read_input
input = read_input()
test = read_input('test.txt')
# Get text input and transform each ID's divided by commas into a list
def list(input):
    range = ""
    output = []
    for i in input:
        if i != ",":
            range +=i
        else:
            output.append(range)
            range = ""
    output.append(range)
    return output
# from a range get the first and last number
def numbers(range):
    num1 = ""
    num2 = ""
    flag = False
    for i in range:
        if i != "-" and not flag:
            num1 += i
        elif flag:
            num2 += i
        else:
            flag = True
            continue
    num1 = int(num1)
    num2 = int(num2)
    return num1,num2
#check if is invalid for part 1
def check_invalid_1(number):
    number = str(number)
    half = int(len(number)/2)
    return number[:half] == number[half:]
#sum up every invalid for part 1
def sum_invalid_1(input):
    num = list(input)
    sum = 0
    for i in num:
        (x , y) = numbers(i)
        for j in range(x,y+1):
            if check_invalid_1(j):
                sum += j
    return sum
#split a given number in number's of length leng
def split_in(input,leng):
    output = []
    n = ""
    for i in input:
        n += i
        if len(n) == leng:
            output.append(n)
            n = ""
    return output
#check if is invalid for part 2
def check_invalid_2(number):
    number = str(number)
    max_length = int(len(number) / 2)
    flag = False
    for i in range(1,max_length+1):
        if len(number)%i != 0:
            continue
        if flag:
            return flag
        current = number[:i]
        check = split_in(number,len(current))
        for i in check:
            if i != current:
                flag = False
                break
            else:
                flag = True

    return flag
#sum up invalids for part2
def sum_invalid_2(input):
    num = list(input)
    sum = 0
    for i in num:
        (x, y) = numbers(i)
        for j in range(x, y + 1):
            if check_invalid_2(j):
                sum += j
    return sum

print("List        : ",list(input))
print("Part 1 Test : ",sum_invalid_1(test))
print("Part 1      : ",sum_invalid_1(input))
print("Part 2 Test : ",sum_invalid_2(test))
print("Part 2      : ",sum_invalid_2(input))


