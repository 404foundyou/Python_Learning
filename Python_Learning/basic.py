dimension = input("k(kg) or l(lbs) : ")
if dimension == 'k' :
    kg = float(input('Enter Weight in Kg: '))
    print(kg*2.20462,' Lbs')
elif dimension == 'l':
    lbs = float(input('Enter Weight in lbs: '))
    print(lbs/2.20462,' Kg')
