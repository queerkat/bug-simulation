import tkinter as tk, tkinter.ttk as ttk, statistics as stats, random
#help function to print all of the functions in the program
def help():
    print("--------------------")
    print("ceaser(ciphertext), calculates the plaintext of a ceaser cipher, and prints it")
    print("printTable(2 dimensional array)")
    print("x = create2DArray(number of columns, number of rows, initial value (default 0)")
    print("x = index2D(2D array, search item)")
    print("x = randomCoords(2D array)")
    print("x = joinIntList(1D array, delimiter)")
    print("x = saveMyInput(type, prompt)")
    print("x = positiveNthRoot(input number, N)")
    print("x = everyNLetter(string, N)")
    print("x = evaluateQuadratic(coefficient of x^2, coefficient of x, constant, x)")
    print("x = flattenList(List)")
    print("x = alternate(n, shift=0)")
    print("--------------------")
    
#quickly make a 2D array
def create2DArray(column, row, initialVal=0):
    return [[initialVal] * column for i in range(row)]

def create3DArray(column, row, branch, initialVal=0):
    return [[[initialVal] * column for i in range(row)] for i in range(branch)]
#print a 2D array
def printTable(Arr):
    for i in range(len(Arr)):
        print(Arr[i])
#search through a 2D array
def index2D(Arr, goal):
    found = []
    for i in range(len(Arr)):
        for a in range(len(Arr)):
            if Arr[i][a] == goal:
                found.append([i, a])
    return found
#random cartesan coordinates
def randomCoords(Arr):
    temp = random.randint(0, len(Arr) - 1)
    return [temp, random.randint(0, len(Arr[temp]) - 1)]
#join a list of integers into a string
def joinIntList(delimiter, list):
    stringList = []
    for i in range(len(list)):
        stringList.append(str(list[i]))
    return delimiter.join(stringList)
#brute force a ceaser cipher
def ceaser(Str):
  dictionary = ("can have I please and but the be to of that not there hello dear")
  key = 0
  for key in range(26):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    partialOne=""
    partialTwo=""
    newAlphabet=""
    message = Str.lower()
    if key == 0:
      newAlphabet = alphabet
    elif key > 0:
      partialOne = alphabet[:key]
      partialTwo = alphabet[key:]
      newAlphabet = partialTwo + partialOne
    else:
      partialOne = alphabet[:(26 + key)]
      partialTwo = alphabet[(26 + key):]
      newAlphabet = partialTwo + partialOne
    encrypted=""
    for message_index in range(0,len(message)):
      if message[message_index] == " ":
        encrypted+= " "
      for alphabet_index in range(0,len(newAlphabet)):
        if message[message_index] == alphabet[alphabet_index]:
          encrypted+= newAlphabet[alphabet_index]
    print("----key: ", key, " ----")
    print(encrypted)
    key = key + 1
    Encryption_comp = set(encrypted.split())
    common_words = Encryption_comp & dictionary
    print(common_words)
#input validation
def saveMyInput(input_type, prompt):
    a = False
    while not a:
        x = input(prompt)
        if type(x) == input_type:
            a = True
            return x
#perfect cube roots (excercise)
def positiveNthRoot(integer, root):
    return abs(integer) ** (1/root)
#splits a string into its N letters (exercise)
def everyNLetter(my_string, N):
    return my_string[::N]
#solving a quadratic with X (excersise)
def evaluateQuadratic(a, b, c, x):
    return((a * (x ** 2)) + (b * x) + c)
#flatten a list with recursive sublists into one large list (exercise)
def flattenList(L):
    output = []
    for i in L:
        if type(i) == list:
            output.extend(flattenList(i))
        else:
            output.append(i)
    return output
#container, stack and queue classes (excercise)
class Container(object):
    def __init__(self):
        self.List = []
    def length(self):
        return len(self.List)
    def add(self, elem):
        self.List.append(elem)
class Stack(Container):
    def remove(self):
        return self.List.pop()
class Queue(Container):
    def remove(self):
        return self.List.pop(0)
#average of numbers using *args
def average(*args):
    total = 0
    for i in args:
        total += i
    return total/len(args)
#alternate between N numbers, needs to be initialised as a variable, then called with next
def alternate(n, shift=0):
    while True:
        for i in range(n):
            yield (i % n) + shift


class numberPad():
    def __init__(self, title="Inputted: "):
        self.window, self.num, self.typed = tk.Tk(), 0, ""
        #window configurations
        self.window.grid_columnconfigure((0, 1, 2), weight=1, uniform="column")
        self.output = 0
        self.title = title
    def __press(self, digit): 
        self.typed += str(digit); 
        self.num = int(self.typed); 
        self.displayedNumber.config(text=self.num)
    # keypad enter button
    def __clear(self):
        self.typed = ""; 
        self.num = 0
        self.displayedNumber.config(text=self.num)
    # keypad finish button
    def __finish(self):
        self.window.destroy()
        self.output = self.num
    def start(self):
        #initialise labels
        tk.Label(self.window, text=self.title).grid(column=0, row=0);
        self.displayedNumber = tk.Label(self.window, text=self.num)
        self.displayedNumber.grid(column=1, row=0);
        # keypad buttons from 0-9 initialisation
        for i in range(10): 
            ttk.Button(text=i, command=lambda d=i: self.__press(d)).grid(column=(i-1)%3 if i else 1, row=5+(i-1)//3 if i else 8)
        #final and enter button
        ttk.Button(text="Clear", command=self.__clear).grid(column=0, row=8); 
        ttk.Button(text="Enter", command=self.__finish).grid(column=2, row=8)
        #mainloop call
        self.window.mainloop()
