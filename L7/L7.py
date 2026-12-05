"""
In The Name of GOD

Created on Fri Nov 27 10:28:00 2026

@author: apm


L7
"""
'''
Tavabe (Functions) -->


Vorodi (input) ---> BOX ---> Khoroji (Output)


** name function , name variable rules 


definition

def name(vorod1,voirdo2,):
    function body 
    **tamame mabahes
    #Khoroji ndre -> NOne
    return ....


call 
name(dssd,dsdsd)



'''



def add(numb1,numb2):
    result = numb1  + numb2
    return result 


zarf = add(10,20)
zarf = add(numb1=10,numb2=20)
'''
zarf --> ok

add( -->chenin tabe ei tarif shdoe
chanta vorodi migire
chanta vorodi mogheye call ddim beesh
agar match bood --> vorodi haro mide be tabe
mire too tabe anjam mide
be return berese --> barmigrde jaei k bod
zarf = adade ke return shode

'''


#------Chanta Tabe------

for i in range(1,51):
    if i%2!=0:
        print(i)
      


for i in range(1,51,2):
    print(i)
    




#capsule -->seda mikonm in dokhat rn bshe


#halghe_ta_50



def halghe_ta_50():
    for i in range(1,51,2):
        print(i)
    



halghe_ta_50()    


zarf = halghe_ta_50()    

#ham anjammishe tabe
print(zarf) #None


 
def fard_ha_ta(end):
    for i in range(1,end,2):
        print(i)


fard_ha_ta(51)

fard_ha_ta(10)


a= int(input('end:'))
fard_ha_ta(a)





def fard_ha_ta():
    end = int(input('end:'))
    
    for i in range(1,end,2):
        print(i)



fard_ha_ta()



#do vorodi --> start , end -->


def fard(start,end):
    for i in range(start,end,2):
        print(i)
        
#print mikone

#soal besorate khas --> pas bde

def fard(start,end):
    for i in range(start,end,2):
        return i 
        
      
zarf = fard(1,50)
        
#zarf --> 1 ta return did bargasht

def fard(start,end):
    my_list =[]
    for i in range(start,end,2):
        my_list.append(i)
        
    return  my_list


        
zarf = fard(1,50)     


print(zarf)
#[1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31, 33, 35, 37, 39, 41, 43, 45, 47, 49]


#khoroji --> list ham bashe --> yek khorojhi hesab mishe







#Ijade liste jadid 
#tamrine 7 --> 

#tabe ei darim 

'''

 list ---> box ----> list

'''
def squared_converter(numbers):
    new_list=[]
    for numb in numbers:
        new_list.append(numb**2)
    return new_list

#**** 4 ta vorodi nadadam be tabe ha
#yedone list dadam

zarf = squared_converter([1,2,3,4])

#squared_converter()

zarf = squared_converter(numbers = [1,2,3,4])


a = [1,2,3,4]
zarf = squared_converter(a)

a = [1,2,3,4]
zarf = squared_converter(numbers = a)




#iteration


#yek tabe benvis , 
#esmi az user hat bashe

#A) onaei k a shoro mishe esmeshon print kon


#B) tedade onaei k ba a shoro mishe ro bargardon


#C) yek listi az esme onaei k esmeshon ba a shoro ro 

'''

 Listi az users --> BOX --> A,B,C

'''

#A--->

'''

 Listi az users --> BOX --> print

'''


def print_a_name(names):
    
    for name in names:
        if name[0].lower()=='a':
            print(name)


print_a_name(names=['ali','vahid','hamid','asal'])




#B
'''

 Listi az users --> BOX --> count

'''
def count_a_name(names):
    count = 0
    for name in names:
        if name[0].lower()=='a':
            count = count + 1
            
    return count




zarf = count_a_name(['ali','vahid','hamid','asal'])

print(zarf) #2



#C
'''

 Listi az users --> BOX --> Listi az user haei bde a hastan

'''

def return_a_names(names):
    a_list=[]
    for name in names:
        if name[0].lower()=='a':
            a_list.append(name)
            
    return a_list


zarf = return_a_names(['ali','ahmad','mohammad'])

print(zarf) #['ali', 'ahmad']





#----------------------------
#----------------------------
#----------------------------



#listi darim az tuple ha
#masal log --> 

#logging
#logging.info('')


#Listi az tuple ha hast


logs = [ ('ali','12344','active'),
        ('hamid','32326','active'),
        ('reza','22222','blocked')]


#[10,20,30]
#[(),(),()]

#beshmoram chanta useram blockan

for log in logs:
    print(log)
    print('-----')

'''
('ali', '12344', 'active')
-----
('hamid', '32326', 'active')
-----
('reza', '22222', 'blocked')
-----
'''


logs = [ ('ali','12344','active'),
        ('hamid','32326','active'),
        ('reza','22222','blocked')]


for log in logs:
    print(log[0])
    
'''
log=('ali','12344','active')
dastoro ejra kon --> print(log[0])
print(ali) -->ali

loge badi --> hamid

lgoe

'''  
    


logs = [ ('ali','12344','active'),
        ('hamid','32326','active'),
        ('reza','22222','blocked')]


for log in logs:
    print(log[2])
    
'''
active
active
blocked
'''



logs = [ ('ali','12344','active'),
        ('hamid','32326','active'),
        ('reza','22222','blocked')]

count = 0 
for log in logs:
    if log[2]=='blocked':
        count = count + 1


print(count) #1



#tabe daram k log haro k listi az tuple ha hast
#daryaft kone va coutn kone

def count_blocked_in_logs(logs):
    count = 0 
    for log in logs:
        if log[2]=='blocked':
            count = count + 1
    return count
    


logs = [ ('ali','12344','active'),
        ('hamid','32326','active'),
        ('reza','22222','blocked')]

zarf = count_blocked_in_logs(logs)
    

a = [ ('ahmad','12344','active'),
        ('mohammad','32326','active'),
        ('reza','22222','blocked')]

zarf = count_blocked_in_logs(a)



#-----------------------
#------------------------

zarf = len([10,20,30,40])



len('ali') #Out[35]: 3


def my_len(my_list):
    count = 0 
    for numb in my_list:
        count = count + 1
        
    return count


my_len('ali') #Out[37]: 3

my_len(['ali']) #Out[38]: 1





#yedonas ye list --> jamesho mide
zarf= sum([10,20,30,40])
print(zarf) #100



#tabe ye dakheli ->  built in functin

def my_sum(my_list):
    total = 0 
    for numb in my_list:
        total = total + numb
    
    return total
        


zarf =my_sum([10,20,30,40])
print(zarf) #100



#------miangin------------


def mean(my_list):
    total = 0
    for numb in my_list:
        total = total + numb 
        
    count = 0 
    for numb in my_list:
        count = count + 1
        
    #mean
    mean_ = total / count 
    return mean_
        

def mean(my_list):
    total = 0
    count = 0 
    for numb in my_list:
        total = total + numb 
        count = count + 1

    #mean
    mean_ = total / count 
    return mean_




def mean(my_list):
    total = my_sum(my_list)
    count = my_len(my_list)
    my_mean = total / count 
    return my_mean




#------------------------

zarf = max([10,20,100,30,40])
print(zarf) #100



def my_max(my_list):
    max_numb = my_list[0]
    for numb in my_list:
        if numb>max_numb:
            max_numb = numb
            
    return max_numb


zarf = my_max([10,20,100,30,40])
print(zarf) #100





def my_min(my_list):
    min_numb = my_list[0]
    for numb in my_list:
        if numb<min_numb:
            min_numb = numb
            
    return min_numb




'''

users(list) ---> Box ---> name(str)




aval baayd berimt oo list
baraye har done element tedadesho bdast biarim

ali 6
vahid 
reza 2




{'ali':7 , 
 'vahid':4,
 }

bdesh beyne ina oni k countesh bishtrine -->
frequest
'''


def find_frequent(users):
    user_dict={}
    
    #marhale
    for user in users:
        if user in user_dict:
            user_dict[user] =user_dict[user] +1
            
        else:
            user_dict[user]=1
            
    #yek dictionary shabihe
    #{ali:5 , vahid:}
    max_value = 0
    for key,value in user_dict.items():
        if value>max_value:
            max_value=value
            max_person = key
    
    return max_person
            
        
    

#11:30



zarf = find_frequent(['ali','ali','ali','vahid','vahid','reza'])

print(zarf) #ali



#==================
#==================
#==================
#==================
#==================
#==================

def add_tafrigh(numb1,numb2):
    
    jam = numb1 + numb2 
    tafrigh = numb1 - numb2
    
    return jam 


zarf = add_tafrigh(10,20)
print(zarf) #30



def add_tafrigh(numb1,numb2):
    
    jam = numb1 + numb2 
    tafrigh = numb1 - numb2
    
    return tafrigh 


zarf = add_tafrigh(10,20)
print(zarf) #-10



def add_tafrigh(numb1,numb2):
    
    jam = numb1 + numb2 
    tafrigh = numb1 - numb2
    
    return jam,tafrigh


zarf = add_tafrigh(10,20)
print(type(zarf)) #<class 'tuple'>


#tuple --> unpack 

zarf = (10,20,30)


a , b , c = zarf 

#a=10 , b=20 , c=30



zarf = add_tafrigh(10,20)
print(type(zarf)) #<class 'tuple'>

#zarf[0]
#zarf[1]






zarf1,zarf2 = add_tafrigh(10,20)

print(zarf1) #30
print(zarf2) #-10




#=============================
#=============================
#=============================
#=============================
#mass --> jerm
#acceleration --> shetab


#Force = Masss * Aceleration

# F = M*A

def newton_force(mass, acceleration):
    force = mass * acceleration 
    return force
    



def newton_force(m, a):
    f = m * a 
    return f
    
force = newton_force(5,12)
print(force) #60



force = newton_force(5)
#TypeError: newton_force() missing 1 required positional argument: 'a




#agha age dota vorodi dad k ok hamechi okeye
#age fght mass ro dad, nmanzoresh ine shetab --> shetabe geraneshe-> 9.8


def newton_force(m, a=9.8):
    f = m * a 
    return f



f = newton_force(10,20) #mass = 10 , a = 20

print(f)  #200


f = newton_force(10)  #error nmide 
print(f) #98.0



#argument -> optional, default dare

#default --> akharin argumentha





#------------------------------
#------------------------------
#------------------------------

#Global, Local


def add(numb1,numb2):
    result = numb1 + numb2
    return result 



zarf = add(numb1=10,numb2=20)

print(zarf) #30
    
#print(result) #NameError: name 'result' is not defined
#print(numb1) #NameError: name 'numb1' is not defined
#print(numb2) #NameError: name 'numb2' is not defined



zarf = add(numb1=10,numb2=20)
zarf = add(10,20)


#tabe miasd yekseri zarfe movaghat misaze (temporary)
#zqrfe movagaht result = numb1 + numb2 -->
#return megdhare dakhele result

#return zarfaro mishkone pak mikone

#age zarfe ta alan tarif nshdoe bod --> hazfesh mikone --> not defined
#age zarfe b adade ghablish 

#variable fucntion -> Local --> mahali
#Global --> sarasari 




numb1=40000

zarf = add(numb1=100,numb2=200)

print(zarf) #300
print(numb1) #40000
#print(numb2)
#print(result)





def add(numb1,numb2):
    global result  #agha in zarf movaghati nis , nashkon
    result = numb1 + numb2
    return result 


zarf = add(10,20)

print(result) #30




#===============================
#===============================
#===============================
#===============================

def test(a,b,c,d):
    z = a+ b + c + d
    return z



zarf = test(a=10,b=20,c=30,d=40) #keyword arguments
zarf = test(10,20,30,40) #positional arguments


#postional -> hosele nadari --> adad mizare, khode function --> tartib inja moheme






zarf = test(a=10,c=30,b=20,d=40) #keyword arguments
#tartib mohem nist



#man vaghty tabe msiazam 


def test(a,b,c,d):
    z = a+ b + c + d
    return z

zarf = test(a=10,b=20,c=30,d=40) #keyword arguments
zarf = test(10,20,30,40) #positional argument




def test(*,a,b,c,d):
    z = a+ b + c + d
    return z


zarf = test(a=10,b=20,c=30,d=40) #Ok
zarf = test(10,20,30,40) #TypeError: test() takes 0 positional arguments but 4 were given

#bad az star hamechi mitone keywordi fght bashe





def test(a,b,c,d,/):
    z = a+ b + c + d
    return z
    

zarf = test(a=10,b=20,c=30,d=40)  #TypeError: test() got some positional-only arguments passed as keyword arguments: 'a, b, c, d'
zarf = test(10,20,30,40) #ok





def test(a,b,/,*,c,d):
    z = a+ b + c + d
    return z


zarf = test(10,20,c=30,d=40)

zarf = test(10,20,d=40 , c=30)




#def verify_signup(name,email,phone,password,confirm_password:
    #if password==confirm_password:
    #    pass
    #else:
    #    return Error



#===============================
#===============================
#===============================
#===============================
def my_sum(my_list):
    total = 0 
    for numb in my_list:
        total  = total + numb 
    return total

a=[10,20,30,40]
zarf = my_sum(a)
zarf =my_sum(my_list=a)    



zarf = my_sum([10,20,30,40])
zarf =my_sum(my_list=[10,20,30,40])    


#dar har 4 halat --> tabeye man --> 1 done vorodi migire




zarf = my_sum(10,20,30,40)
#10  20  30  40  -> 4 vorodi



def my_sum(*vorodi):
    print(type(vorodi))

    
    
my_sum(10,20,30,40,50,60,70)  #<class 'tuple'>
my_sum(10,20) 



#binahayt vorodi  migire mirize too tuple
#oni k jolosh * gozahstam

def my_sum(*vorodi):
    total=0
    for numb in vorodi:
        total = numb + total
    return total


my_sum(10,20,30,40) #Out[75]: 100
 
my_sum(10,20) #Out[76]: 30

    


def new_my_sum(a,b,*c):
    print('a:',a)
    print('b:',b)
    print('c:',c)
    
    
new_my_sum(10,20,30,40,50,60)

#a --> 10 
#b -->20
# c = (30,40,50,60)
    

#posotiional
#new_my_sum(10,20,30,40,50,60)



#*ARG --> * Arguments 


#------------------------
#------------------------
#**Kwargs



def my_sum(**vorodi):
    print(vorodi)
    
    print(type(vorodi))
    

#keyword argument begire -->

my_sum(a=10 , b=40 , c= 50 , salam = 100)


    
'''
{'a': 10, 'b': 40, 'c': 50, 'salam': 100}

<class 'dict'>

'''

my_sum(10 , 40 ,  50 ,100)
#TypeError: my_sum() takes 0 positional arguments but 4 were given



def sign_up(username,password ,**meta_data):
    if 'time' in meta_data:
        print(meta_data['time'])
        
        
        

sign_up(username='ali',password='1234',date='11 march',time='223332',hazine='333232')

sign_up()







#===============================
#===============================
#===============================
#===============================
'''
Tamiz nevisi -- Cleaning


esme tavabe ro --> 
def ...
    ejbara --> number shoro , _ ,.....
    dovom --> bayad esmesho yki mikhonebefahme chikar mikone


esme variable ha -->
    hamone -->
    ejbara 
    yechi bashe k user befahme vorodi man chi bzaram
    
    typeshp??? ---> type hint
    


'''


#type hint --> komake type --> ejbar nmikone --> komak mikone

int 
float
complex
str
bool
list
tuple
set
dict




def add_operation(number1:float,number2:float)->float:
    result = number1 + number2
    return result 


#add_operation() #Inja toizh ha dade mishe

#isinstance(chiz,noe) true false

def add_operation(number1:float,number2:float)->float:
    if isinstance(number1,float):
        result = number1 + number2
        return result 
    else:
        print('error')
        return None





#----akhar ziba nevisi --> docstring --> 
#doc -> documentation strin 
#--> mostandaate be soorate reshte ei

def add_operation(number1:float,number2:float)->float:
    '''
    This function is used for adding two number together 
    
    number1 : float : First number
    number2: float : second number
    
    output : Result : float : result of addition
    '''
    
    
    result = number1 + number2
    return result 




add_operation()

help(add_operation)

'''
help(add_operation)
Help on function add_operation in module __main__:

add_operation(number1: float, number2: float) -> float
    This function is used for adding two number together 
    
    number1 : float : First number
    number2: float : second number
    
    output : Result : float : result of addition
'''


#add_operation()



def add_operation(number1:float,number2:float):
    '''
    

    Parameters
    ----------
    number1 : float
        DESCRIPTION.
    number2 : float
        DESCRIPTION.

    Returns
    -------
    None.
    
    A2A --> Agent to agent
    '''
    pass



#emrooze --> docstring ha taheshon

#Agent readable : 
    #hoshe masnoe docstring besorati k fght agent mifhme
    #badan k shoamr  file agent ha , hoshe masnoei
    #audit , implement --> niazi kole tabe ro bkhonan
    
    #10 khat khondan kari konan befahman 
    #300 khat
    
    
    
    


#ma tavabe ei darim dar file haye dige

'''

----man hastam
    L7.py
    Functions.py --> calculagtor()
    
    

'''
    

#calculator() #NameError: name 'calculator' is not defined
    


#biaramesh inja az y file dige

#import mikonim 


'''
file l7 kojas? ---> users/apm/desktop/ l7.py 

l7 nvshtm k save kon yek excello  -->jaei k dare run moishe




koja run mishe? --> rast bala 


to khode console
pwd
Out[83]: '/Users/apm'



agar shoma bkhay b yk file brsi va ono az delesh fucntion 

dota file et yeja bashan 

bayad jaei k run mikoni code ro hamonjaei bashe k oon file e k function 



functions.py ? --> users/apm/desktop hast

run l7 --> users/apm  ---> users/apm/desktop

pwd
Out[84]: '/Users/apm/Desktop'

jaei k fucntions hast


'''

from fucntions import calculator , password_checker
#from functions import * 

from functions import calculator 


zarf = calculator(10,20,'jam')


print(zarf) #30



from functions import calculator as cal 

#mokhafaf --> cal

zarf = cal(10,20,'jam')



#numpy --> np 
#pandas --> pd
#matplotlib.pyplot --> plt

    

import functions

zarf = functions.calculator(10,20,'jam')

print(zarf)




#hardafe bekham estefade konm baayd import konm? na --> yekbar 


#functions.calculator()

from fucntion import calculator
from function2 import check_password 


#-----------------------
'''
(base) apm@APMs-MacBook-Pro desktop % touch functions.py
(base) apm@APMs-MacBook-Pro desktop % mkdir project1     
(base) apm@APMs-MacBook-Pro desktop % cd project1
(base) apm@APMs-MacBook-Pro project1 % touch main.py
(base) apm@APMs-MacBook-Pro project1 % touch file1.py
(base) apm@APMs-MacBook-Pro project1 % mkdir users
(base) apm@APMs-MacBook-Pro project1 % cd users
(base) apm@APMs-MacBook-Pro users % touch file2.py
(base) apm@APMs-MacBook-Pro users % cd ..



azionja boro file main.py ro  bbin


main.py 


(base) apm@APMs-MacBook-Pro users % cd ..
(base) apm@APMs-MacBook-Pro project1 % python main.py
30
(base) apm@APMs-MacBook-Pro project1 % python main.py
30
False


tooye main.py 

tooye file e kenaret e--> from file import fucnction

tooye folder yek file 

from folder.file import function

from folder.forlder.folder.file import function






file e projecte 2





2 ta task e import mizrm k ja biofte



Kholase



1-->age yek file e haminjori dari file e kenarish tabe bairi

joftesho bebar yeja , jaei ke run mishe
import kon



2--> package besaze -->  main.py  file   folder/


toye main.poy dastet baze


from file import ufnction
from folder.file import function
from folder.folder.folder.file import funciton



topoye file haye dige -->
address ro az hamon main.py midi

masalan //


#from file1 import add
#from file2 import add as add2 



'''






