'''
1 -- snake
-1 -- water 
0 -- gun

'''
import random
computer = random.randint(-1,1)
you = input('enter your choice :')
dictu = {'s' : 1,'g' : 0,'w' : -1}
yc = dictu[you]

def choice(userchoice , computerchoice):
    if userchoice == computerchoice :
        print('You tied !')
    elif (userchoice == 1 and computerchoice == -1) :
        print('you win !')
    elif (userchoice == -1 and computerchoice == 1) :
        print('you lost !')

    elif (userchoice == -1 and computerchoice == 0) :
        print('you win !')
    
    elif (userchoice == 0 and computerchoice == 1):
        print('you win !')

    elif (userchoice == 1 and computerchoice == 0) :
        print('you lost !')

    elif (userchoice == 0 and computerchoice == -1) :
        print('you lost !')
choice(yc, computer)
l = list(dictu.values())

def computerchoice(cc,l):
    for i in range(len(l)):
        if cc == l[i]:
            if(l[i] == 1):
                print('s')
            elif(l[i] == 0):
                print('g')
            elif(l[i] == -1):
                print('w')


computerchoice(computer,l)