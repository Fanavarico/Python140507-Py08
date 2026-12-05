"""
In The Name of GOD
Created on Fri Dec  4 10:20:54 2026

@author: Ali Pilehvar Meibody

L8


"""



'''
Python fundementals yad gereftim

1- Python built in functions -----
print() input() len() type()

#https://docs.python.org/3/builtins/functions.html


abs() --> ghadre motlagh
all() any() --> if ha

int() float(10) complex() bool()
str() list() tuple() set() dict()

max() min() sum() pow()
10**2   pow(10,2)

** --> yek negah bendaz
zip()  enumerate()




2- Keywords 

    2.1. Conditional statement 
        2.1.1. Just if --> catch konim *rahzan
        2.1.2. If else --> do rahi
        2.1.3. if elif elif .. ---> DO RAHI HAYE TOO DAR TOO
                    range..... score 18-20 
                    multiple selection 
    
    2.2. Loops 
        2.2.1 For loop --> static repeat
                            dynamic repeat
                            iteration --> if else (access action)
                            pass, break , continiue
        2.2.2. While loop --> ta zamani k shart Tryue hast
            while ....
            
            while True 
            
            
    2.3. Functions --> def
    
    def name(vorodi,vordo)

3- Variables ----

    3.1. Numbers (int,float,complex)
    3.2. Boool (True, FALSE)
    3.3. String (str) [index] str.function() .lower() 
            khoroji midadan emal nemishodan
            
    3.4. Iterables --> multiple values inside one variable
        3.4.1. List : ordered, changaable, allow duplicated
        3.4.2. Tuple : liste bedone change (DB)
        3.4.3. Set : no order, no change, no duplicated -> majmoe riazi
        3.4.4. Dictionary --> information
        
        


'''


#==========================
#==========================
#==========================
#==========================

'''

Vorodi ,-----> BOX ---> Khorojhi 


chandin vorodi, khoroji



define mikoni (1)
call mikoni (2) seda mizni estefade mikoni
''' 


def add(numb1,numb2):
    result = numb1 + numb2
    return result


#return -->  vaghty call konim tabe --> zarf

zarf = add(10,20) #positional

zarf = add(numb1=10,numb2=20) #keyword


#variable haye dakhele tabe --> local hastan
#fght toye tabetarif mishan, zarf haye movagahti hastan
#Biron az tabe nmitoni seda bzni

#print(result)


#default ro goftimn

#shoma bayad  vorodi dari --> 2 ,3ta
#Bayad hamon andaze --> vorodi bdi b tabe

def add(numb1,numb2):
    pass 


add(10,20)
add(numb1=10,numb2=20)

#add(10,20,30) #error
#add(10) #error


#eb nadare yedone bde, age dovomio bndad
#Pish farz ino bzar --> default
def add(numb1,numb2=100):
    result = numb1 + numb2
    return result


zaf= add(10,20)
zaf= add(10) #numb2=100 migire



def add_multiply(numb1,numb2=100):
    result1 = numb1 + numb2
    result2 = numb1 * numb2

    return result1 , result2


zarf = add_multiply(10,20)
print(type(zarf)) #tuple

#adade aval --> zarf[0]    
#zarf[1]

zarf1 , zarf2  = add_multiply(10,20)


'''
esm ha moshakahs clear bashe
esme variable ha khana bashe
docstring bezarid tozih bedid kamel baraye tabe hata chandin khat
type hint bezariod



'''

def add_multiply(numb1:int,numb2=100):
    '''
    This function is used to .....
    ....
    ....
    '''
    
    result1 = numb1 + numb2
    result2 = numb1 * numb2

    return result1 , result2



add_multiply()

help(add_multiply)

'''
Help on function add_multiply in module __main__:

add_multiply(numb1: int, numb2=100)
    This function is used to .....
    ....
    ....

'''


#===========================
#===========================
#===========================


'''

Package Ha ---->

man alan daram koja code miznm



L8 --> desktop/


jaei k run mishe code motefavete ba mhaale zakhireye code



age joftesh yeja bashe --> desktop/







'''

#save('yechizi')


'''
pwd
Out[5]: '/Users/apm'


baraye taghir --->

bala samte rast   /desktop

---> cd desktop



pwd
Out[6]: '/Users/apm/Desktop'


save('excell') -->deskto



file i tooye desktop


file1.py --> calculator()
L8.py --> desktop


l8.py -->

from file1 import calculator

calculator(.....)


dota file darid --> sadegi


Python Package --> foldere madar misazid

project----
  |
  |---main.py  --> server run mishe 
  |--file.py .....
  |--folder/
      |---file.py



chera hame ye yek package ya yek app 
dakhele yek file nemirizim va neminevisim??

1- Toole ziade tavabe va code baes mishe peyda krdne tavabe sakht bashe
2 - debugging --> yani moshjkele codeto peyda koni
3 - Easy development --> tose e rahat tare 


Package/
  |
  |main.py -->
  |file1.py 
  |file2.py
  |folder/
  |payment/
      deposit.py
  |users/
     |file
     
     
file ha --> Functions and class and variable


/payment --> payment.py -->
                    deposit()
                    show_balance()
                    withdra()



Server ---> chie ? 
dastresi peyda mikoni --> 
ba yekseri service --> unicorn , gunicorn -->
yek file e python bere roo run --> 2,3 sal 


main.py --> goosh mide --> be request 

main.py --> listen --> request

        payement --> main.py 
        signup --->
        login--->
        kharid -->
        felan -->
       
distribute --> taghsim mikone

paymeent --> folder payement / payment.py 
signup --> folder users/ signup.py -->
        
        
        
GPT -->
    signup-->
    login--->
    login 2 factor --> 
    forget password-->
    payment -->
    
    conversation--> 
    soal -->
    tasvir besaz --> 
    



--->main.py---->

file e kenarete
folder kenarete

from file import function

from folder.file import function
from payement.payment_handller import deposit






tooye file haye dige joz main.py --> mohem nistan kojan
shoma import ro az main.py bokonid



package o import ha bood


2 ta mesal bezaram


2 ta project

project1 ------
project2 ------



python main.py --> 


'''

from file1 import add


'''
def add(numb1,numb2):
    result = numb1 + numb2
    return result



if __name__=='__main__':
    print('salam')


'''



#tabe ei minevisid -->< akharin nokteye tabe ast
#error handling daste shomast
#shoma tabe haton bayad error bedan

def deposit(balance,amount):
    
    if amount<0:
        raise ValueError('meghdar nemitavand manfi bashad')
        
        
        
        
    new_balance = balance + amount
    return new_balance 




zarf = deposit(10000,40000)

#https://docs.python.org/3/builtins/exceptions.html

deposit(10000,-10)

'''
Traceback (most recent call last):

  Cell In[35], line 1
    deposit(10000,-10)

  Cell In[34], line 4 in deposit
    raise ValueError('meghdar nemitavand manfi bashad')

ValueError: meghdar nemitavand manfi bashad

'''

def bardasht(balance,amount):
    if amount<0:
        raise ValueError('meghdar nemitavanad manfi bashad')
    
    #if type(balance)==str
    if isinstance(balance,str):
        raise TypeError('balance bayad adad bashe')

    if isinstance(amount, str):
        raise TypeError('amount bayad adad bashe')
        
        
    if amount>balance:
        raise ValueError('mojodi kafi nemibashad')
       
        
    new_balance = balance - amount 
    return new_balance


'''
1- syntax error --> 
if a======10:

developer --> bayad okeyesh krd


2- exceptions --> type error , 


'''



'''
device (dastgah ) shomare meli unique --> ip


server --> laptob --> finland --> 2gb ,..... --> ip dare --> 68.3223.323232.
server --> 68.3223.323232.
laoptab --> 108.233.322.3232


server --> appio ovordm bala -> plutus ovord bala

listene goosh mide 


damane - Domain --> 
    .com --> commersial 
    .net --> network
    .ai --> 
    .ir 


getplutus.com --> ip im
snap --> ip

Browser (safari,chrome,....) yek app e
k yek hjaei dare --> url 

url--> getplutus --> 

chrome --> DNS RESOLVER ->ip --> serveram 

chrome --> request

server eman --> file javascript,html.p. -->codan

chrome --> render --> 


login --> useername, password

dokme --> submit (signup )



backend --->

    endpoint --> /dashboard
                /login
                
        request --> distribute 
        
    service --> tabe hamon toshan



'''


'''
endpoint haneveshte mishe??


    main.py --> roo run mibashad
    
    main.py -->
    
    


1- Monolothic --> yekparche az bala b
script


2- Function based --> 



main.py --> script --> yejash error bokhore

main.py --> bayad joloye error haro begirim

try except --> concept

'''



#----main.py

number = int(input('number1:'))
new = 10/number 
print(new)

#main.py --> hamishe roo rune



#yek rah

number = int(input('number1:'))
if number==0:
    print('0 nmitavanad bashad')
else:
    new = 10/number 
    print(new)




#try except


try:
    number = int(input('number1:'))
    new = 10/number 
    print(new)
except Exception:
    print('khataei rokh dade ast')
    
    


#baraye har error yek khtaaei chap koni


try:
    number = int(input('number1:'))
    new = 10/number 
    print(new)
except ValueError:
    print('adad vared konid')
    
except ZeroDivisionError:
    print('number nemitavand 0 bashad')
    
except Exception:
    print('unexpected error ')
    
  
    
  
    



try:
    number = int(input('number1:'))
    new = 10/number 
    print(new)
except ValueError:
    print('adad vared konid')
    
except ZeroDivisionError:
    print('number nemitavand 0 bashad')
    
except Exception as e:
    print('unexpected error ')
    #telegram.sent(e)

    
'''

1- Har tabe atoon --> raise error 
tabe ha bayad errror pas bdn


2- file main.py ke a ztavabe estefade mikone
scripte ---> choon hamishe roo run
hichvaght az raaise estefade nmikone

try except


try:
    codet
except Valuerror


except Exception:



'''
    





try:
    number = int(input('number1:'))
    new = 10/number 
    print(new)
except Exception as e:
    print('unexpected error ')
    #telegram.sent(e)
else:
    print('salam')
    
    
'''
number1:0
unexpected error 



number1:10
1.0
salam
'''



'''

def taghsim(numb1,numb2):

    

def deposit(balance,amount):
    if amount<0:
        raise ManfiAmount('....')



main.py


try:
    balance = az backend db
    amount = user (fronted)
    
    deposit(balance,amount)
except ManfiAmount:
    print(/.....)
    
    
'''

try:
    number = int(input('number1:'))
    new = 10/number 
    print(new)
except Exception as e:
    print('unexpected error ')
    #telegram.sent(e)
else: #agar error nakhor
    print('salam')
finally: #ch error bokhore ch nakhore
    print('khodafez')
    
    
 
    
'''
1--> Python packages (libraries)

2---> file maangement --> 1 saat

3--> class object oriented 

-- Python offciially tamome

13 jalase --> python

sql --> zabane (database)
microservices --> fronted/backend




Package besazim --> folder --> file 
file --> function

--> agar yekseri afrad (developer,)
organziation , company --->

koli tabe besazan dar yek field -->
dar ekhtiare ma  bezaran

sorate develop kheyli bala mire

az aval charkh ro besazam
mashin hast, taghirat bdm 

--> donyhaye barname nevisi --->
az tavabeye digaran estefade konid


shabake asabi masnoei  Artificial neural network (ANN)
az maghz elham gerefte --> laye az neuron ha hasto
amari riazi --> yadgiri -->
memari (architecture) az aval codee bznid
amadas --> esteafde konid call()



Package , Library --->
standard python library
External python library



standard python library --> pythone shoma
hamin alan dare in ketabkhone ha




External --> python nadare -->
organziation , ketabkhone sakhtan

download install konid bad estefad

numpy --> mohasebat --> array araye 

scipy , sympy --> 

matplotlib  --> rasm

pandas -> kar ba data --> data analysi

sklearn --> machine learning

tensorflow , pytorch --> Deep learning




'''

#from sklearn.svm import SVR 

#support vector regression
#model = SVR()
#model.fit(data)
#model.predict([10,17,23,434])

#y=2*x


#============================
#============================
#============================
#math ---> riazi
'''
raveshe aval-------
import library

library.function()



raveshe dovom-----
from library import function

function()



from library import function,f2,f3


from library import *


raveshe sevom-----
from library import function as f
f()

'''

import math 

#import sklearn
#from sklearn.svm import SVR

#yekbar --> balaye code hamishe import
import math 


#variable --> motaghayer
math.pi #Out[44]: 3.141592653589793
math.e #Out[45]: 2.718281828459045


#tavabe --> function
#10**2
#pow(10,2)
#math.pow(10,2)

'''
package math

def pow(numb1,numb2):
    result = numb1**numb2
    return result

'''

math.sqrt(100) #Out[46]: 10.0


#-------------

#gerd koni -->


a = 10.16
math.floor(a) #Out[47]: 10
math.ceil(a) #Out[48]: 11


math.trunc(10.43443) #Out[55]: 10

#------------------------
round(a) #Out[49]: 10
round(10.5) #Out[50]: 10
round(10.6) #Out[51]: 11

#------------------------

abs(-10) #10

math.fabs(-10) #Out[53]: 10.0


math.factorial(5) #Out[54]: 120
#5*4*3*2*1


#-----------------
#log --> bar paye e E --> LN
math.log(100) #Out[56]: 4.605170185988092

math.log(8,2) #Out[57]: 3.0

'''
def log(adad,paye=2.177(e)):
    pass

'''
math.log10(100) #Out[58]: 2.0

math.log2(8) #Out[59]: 3.0



#e** x

math.exp(10)
#Out[60]: 22026.465794806718


#------mosalasati


a = math.radians()  #radi
#zavie beshe


math.sin(a)
math.cos(a)
math.cosh(a)
math.sinh(a)

math.tan(a)


#fasele oghlidoosi --> 
#a , b  ---> 
#a--> [10,4]
#b--> [5,2]

#(x-x)**2 + (y-y)**2

#math.dist(a,b)



#-------------------
#-------------------
#----- RANDOM  
#-------------------
#-------------------
import random 

#azinja fght minevsim -> khoroji
#jolosh zarf 

#float beyne 0 ta 1
random.random() #Out[61]: 0.6891314496361637
random.random() #Out[79]: 0.26660821907172416

#from c.python.lib.random

#integer beyne ye baze ei

random.randint(10,20) #Out[80]: 12


users=['ali','vahid','hamid','mohsen','asal','zahra','fateme']

index=random.randint(0,7)

barande = users[index]
print(barande) #hamid




for i in range(0,5):
    tas = random.randint(1,6)
    print(tas)
'''
2
6
3
3
3
'''
    

#beyne yek baze --> adade inteegr vardarim

#10 --> 20 --> 10 12 17 18 19 --> dshanse yeki daran

#-----yek adade float beyne yek baze vardaram

#Uniform ------
random.uniform(10,20)
#Out[86]: 11.807063035119036


random.uniform(10,30)
#Out[87]: 12.497625803683711
'''
random.uniform(10,30)
Out[88]: 25.75076631224815

random.uniform(10,30)
Out[89]: 13.183581321975211

random.uniform(10,30)
Out[90]: 17.970784392143596

random.uniform(10,30)
Out[91]: 25.13894573518348

random.uniform(10,30)
Out[92]: 19.33962219941396

random.uniform(10,30)
Out[93]: 21.894496475072216

random.uniform(10,30)
Out[94]: 16.96896818259087

random.uniform(10,30)
Out[95]: 23.638443570509565

random.uniform(10,30)
Out[96]: 16.199308384462967

random.uniform(10,30)
Out[97]: 10.442778715044795
'''

#Normal (gaussian)-----

random.gauss(25,2)

#Out[98]: 26.306200068375063



#----------
#az yek list entekhab konim 
users=['ali','vahid','hamid','mohsen','asal','zahra','fateme']


random.choice(users) #Out[121]: 'hamid'

users=['ali','vahid','hamid']
random.choices(users,weights=[10,1,1],k=1)




users=['ali','vahid','hamid']
new= random.shuffle(users)

random.shuffle()

help(random.shuffle)
'''
Help on method shuffle in module random:

shuffle(x, random=None) method of random.Random instance
    Shuffle list x in place, and return None.
    
    Optional argument random is a 0-argument function returning a
    random float in [0.0, 1.0); if it is the default None, the
    standard random.random will be used.
'''
print(new)



users=['ali','vahid','hamid']
random.shuffle(users)
print(users) 
#['vahid', 'ali', 'hamid']




#random --> ek adad random entekhab bshe oonlahze

#dafe badi zdmsh ? reproducivility  tekrarpaziri

#default




#seed

random.seed(42)


random.randint(10,20)


#------------------------------------------
#------------------------------------------
#------------------------------------------
#------------------------------------------
#----- datetime

import datetime 


datetime.datetime.now() #Out[151]: datetime.datetime(2026, 12, 4, 13, 46, 26, 314651)

zarf = datetime.datetime.now()


print(zarf) #2026-12-04 13:46:50.013276

print(type(zarf))
#<class 'datetime.datetime'>

zarf = datetime.date.today()
print(zarf) #2026-12-04

now = datetime.datetime.now()  #mirizish too zatf

#az dele zarf mikeshi biron
now.year #2026
now.month
now.day

now.hour
now.minute
now.second



#payment()
#ersal()
#zarf = datetime.datetime.now()
#save(zarf)



#custom date
birthday = datetime.date(2000,10,2)

print(type(birthday)) #<class 'datetime.date'>

birthday.year #Out[160]: 2000


today = datetime.date.today()




diff = today - birthday

print(diff) #9559 days, 0:00:00


#ezafe krdn
today = datetime.date.today()
future = today + datetime.timedelta(days=10)



now = datetime.datetime.now()

now.strftime('%Y/%m/%d') #Out[165]: '2026/12/04'


now.strftime('%Y----%m------%d') #Out[166]: '2026----12------04'




zarf = datetime.datetime.strptime('2026-09-09','%Y-%m-%d')
 
print(zarf) #2026-09-09 00:00:00
print(type(zarf)) #<class 'datetime.datetime'>


zarf.year #Out[170]: 2026



#------------------------------
#------------------------------

import time

time.sleep(2)




import time
for i in range(0,5):
    print('salam')
    time.sleep(2)
    
    
    
    
    
'''


Takalif ---------


'''
    
    
