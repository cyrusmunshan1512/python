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