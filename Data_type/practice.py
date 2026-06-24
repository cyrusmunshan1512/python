ho = "abcdefghijklmnopqrstuvwxyz"
print(ho[::-1])
print(ho[2:8+1])

print(len(ho))
print("")
print("ho = uppercase: " + ho.upper())
print("")
print("ho = lowercase: " + ho.lower())
print("")
print("ho = title: " + ho.title())
print("")
print("ho = swapcase: " + ho.swapcase())


ko = 100.5
print("ko = int(ko): " + str(int(ko)))
print("Value of ko is: " ,  ko)
print ("Data type of ko is: " , type(ko))

is_Student = True
print("value of is_Student is: " , is_Student)
print ("Data type of is_Student is: " , type(is_Student))

lo = "HeloWorld"
print(lo[1:6+1])
print(lo[0:5])
print(lo[:])

birthdate = input("Enter your birthdate: ")
print("Your birthdate is: " , birthdate)

jo  = -100
jo = float(jo)
print("Value of jo is: " , jo)
print("Data type of jo is: " , type(jo))

uo  = "Hello"
str  = "World"
print("uo + str = ", uo + str)
print("uo * 3 = ", uo * 3)

Name = "Alice"
print("Name * 10 = ", Name * 10)
print("Value of Name is: " , Name)
print("Data type of Name is: " , type(Name))

st  = "coding"
print(st[::2])
print(st[::-1])
print(st[1:4+1])


amt_ = input("Enter your amount: ")
amt_ = int(amt_)


note_100    = amt_ // 100
amt_left = amt_ % 100
note_50     = amt_left // 50
amt_left = amt_left % 50
note_20= amt_left // 20
amt_left = amt_left % 20
note_10 = amt_left // 10


print("Number of 100 notes: ", note_100)
print("Number of 50 notes: ", note_50)
print("Number of 20 notes: ", note_20)
print("Number of 10 notes: ", note_10)

amt_ = input("Enter your amount: ")
amt_ = int(amt_)        
note_100    = amt_ // 100
amt_left = amt_ % 100
note_50     = amt_left // 50
amt_left = amt_left % 50
note_20= amt_left // 20
amt_left = amt_left % 20
note_10 = amt_left // 10
print("Number of 100 notes: ", note_100)
print("Number of 50 notes: ", note_50)
print("Number of 20 notes: ", note_20)
print("Number of 10 notes: ", note_10)

amt_ = input("Enter your amount: ")
amt_ = int(amt_)
note_500    = amt_ // 500
amt_left = amt_ % 500
note_100     = amt_left // 100
amt_left = amt_left % 100
note_50= amt_left // 50
amt_left = amt_left % 50
note_20 = amt_left // 20
print("Number of 500 notes: ", note_500)
print("Number of 100 notes: ", note_100)
print("Number of 50 notes: ", note_50)
print("Number of 20 notes: ", note_20)
print("Number of 10 notes: ", note_10)

amt_ = input("Enter your amount: ")
amt_ = int(amt_)
note_500    = amt_ // 500
amt_left = amt_ % 500
note_100     = amt_left // 100
amt_left = amt_left % 100
note_50= amt_left // 50
amt_left = amt_left % 50
note_20 = amt_left // 20
amt_left = amt_left % 20
note_10 = amt_left // 10
amt_left = amt_left % 10
note_5 = amt_left // 5

print("Number of 500 notes: ", note_500)
print("Number of 100 notes: ", note_100)
print("Number of 50 notes: ", note_50)
print("Number of 20 notes: ", note_20)
print("Number of 10 notes: ", note_10)
print("Number of 5 notes: ", note_5)

print("Square root of 25 is:", 25 ** 0.5)
print("Square root of 16 is:", 16 ** 0.5)
print("Square root of 9 is:", 9 ** 0.5)
print("Square root of 4 is:", 4 ** 0.5) 

amt_ = input("Enter your amount: ")
amt_ = int(amt_)
note_500    = amt_ // 500
amt_left = amt_ % 500
note_100     = amt_left // 100
amt_left = amt_left % 100
note_50= amt_left // 50
amt_left = amt_left % 50
note_20 = amt_left // 20
amt_left = amt_left % 20
note_10 = amt_left // 10
amt_left = amt_left % 10
note_5 = amt_left // 5
print("Number of 500 notes: ", note_500)
print("Number of 100 notes: ", note_100)
print("Number of 50 notes: ", note_50)
print("Number of 20 notes: ", note_20)
print("Number of 10 notes: ", note_10)
print("Number of 5 notes: ", note_5)

try:
    amt_ = input("Enter your amount: ")
    amt_ = int(amt_)
    note_500    = amt_ // 500
    amt_left = amt_ % 500
    note_100     = amt_left // 100
    amt_left = amt_left % 100
    note_50= amt_left // 50
    amt_left = amt_left % 50
    note_20 = amt_left // 20
    amt_left = amt_left % 20
    note_10 = amt_left // 10
    amt_left = amt_left % 10
    note_5 = amt_left // 5
    print("Number of 500 notes: ", note_500)
    print("Number of 100 notes: ", note_100)
    print("Number of 50 notes: ", note_50)
    print("Number of 20 notes: ", note_20)
    print("Number of 10 notes: ", note_10)
    print("Number of 5 notes: ", note_5)
except ValueError:
    print("Please enter a valid integer amount.")

    vir = input("Enter your name: ")
    print("Your name is: " , vir)   