# I didnt know the exact way how to do it so i did it the way i thought of it  instead
print('Digit counter')
print('Type in any number and it will give you the number of digits the number has ')
num = int(input('enter a number :- '))
ActualValue = num
digitCount = 0

while num > 1  :
    num /= 10
    digitCount += 1
    


print( '\n Number : ' ,ActualValue, '\n Number of Digits : '+ str(digitCount) )

