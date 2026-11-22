"""

In The Name of God
Created on Fri Nov 20 10:27:02 2026

@author: Ali Pilehvar Meibody


L6


"""


'''
3 ghesmat python ro taghsim mikardim



1- Python buiklt in function 
print() input() len() type() ....

2- Keywords --> banafsh --> logico taghir bedim

shorot , shart mishe --> conditional statement

    2.1. Conditional statement
    
        2.1.1. Just if --> fght catch --> rahzan
        true --> anjam bde , false --> kari ndre 
            if shart:
                dastooor
                
            shart --> True False
            
        2.1.2. If else --> do rahi darim
        
            true --> yechizi
            false --> yechize 
            
                if shart:
                    agar true
                else:
                    agar false
        
        2.1.3. If elif elif .. else -->
                Multiple selection --> jam , tafrigh ,...
                Range --> scoree -> 0-10 F 10-14 C .....
                
                if shart:
                    aval
                elif shart2:
                    aval
                else:
                    .....
                    
                    
        and  , or  
        all() , any()
        
        
    2.2. Loops --> halghe ha
    
        2.2.1. For loops
        
                tekrar --->
                variable dakhele yek baze dastore zir ro ejra kon
                
                (azinja bia paen ---->)
                
                for shomarande in iterable (list,tuple,dictionary) ,range:
                    dastoor
                    dstoorat
                    
                static repeat
                dynamic repeat 
                iteration --> if ,else --> access
                            actiuon --> print, count, .append()
                            
                pass, continiue, break
            
            
        2.2.2. While
        
                conditional loop --> ta zamani ke Shart True bashge 
                
                
                2.2.2.1. While shartt
                bironesh chizi migrfti , while shart --> baraye kasani k mikhahid barash tekrar bshe
                
                
                while true ---> hamechio dakheklsh minevshti--> rahe khjoroj
                midadi b onaei k nabayd tewkrar mishodan --> if break
            
        
    2.3. Functions (DEF)
        




3- Variables --->
    3.1. Numbers (int,float,complex)
        arithemtic operation = ** * / - +
        comparisonal operation --> == != > >= < <=
        
    3.2. Boolean (True , False)


    3.3. String --> reshte eu az character ha --> ' '
        zarf[index]
        zarf[start:end+1]  slicing
        
        str fucntions ---> variable.function()
        
        .lower() .upper()
        
        emal nemsihodan, khoroji midadan
        new_variable = variabel.fucntion()
        
        
    3.4. Iterable (multiple values in one variable)
        3.4.1. List --> order (index) , changable, allow duplicated
        
            a = [dssd,dssddssd]
            a[index]
            
            a[index]=new_element
            
            list functions
            .append()  .insert() .clear()
            khoroji nemidadan, emal mishodan
            
            zarf.append() 
        
        3.4.2. Tuple --> order (index) , unchangable, allow duplciatd
        
            listie k changable nist
        
            a = (dds,sdddds,ds)
            a[index]
            
            a[inddex] = neew_element -> error
            
            b = list(a) -->taghir --> a= tuple(b)
            
            
        3.4.3. Set --> no order (index) ,unchanagbale, no duplicated
            majmoe haye riazi
            a={,..}
            
            interesection() difference()
            
        
        3.4.4. Dictionary --> information
        
            index value
            ..    ..
            
            
            key value
            ... ...
            
            a = {key1:value1  , key2:value2}
            
            a[key1]
            a.get(key1)
            
            
'''


for i in [1,2,3,4,5]:
    print('salam')
    
'''
i --> 1,2,3,4,5, har dafe --> ejra kon dastoro --> print(salam)

i=1 --> print(salam) -->salam
i=2
...
i=5 



static repeat --> dastoor ya dastoorat sabet hastan

dynamic repeat --> dakhele dastor az shomarande estefade mikonim




'''


for i in [1,2,3,4,5]:
    print(i)
    
'''
i=1 --> print(i) --> print(1)-->1
i=2 -->print(i) --> print(2)-->2


'''

for i in ['reza','hamid' ,'']:
    print(i)
    
#yek iterable bashe

for user in ['reza','hamid' ,'']:
    print(i)


#1ta 100 ---> range(start,end,step)


# . --> dota mani dare too kole python
#1---> ashar --> float 
#2---> tabe haye dakhelie yek class str ,  zarf.lower()
#3--? folder/.py    users/  manage_user.py   import users.manage_users --> 



# , --> 
#1-->joda konande too iterables -> list,tupl,set,dictionaruy
#2--> tavabe ha --> vorodi bedid beyneshon comma fasele

print('man hastam',100)
range(0,100)




#iteration --> va rrresi

#dakhele yek list (iterable)--> if , else estefade koni



users=['ali','vahid','hamid','reza']

for user in users:
    if user[0]=='a': #access
        print(user) #action


#shomaresh

count = 0 
for user in users:
    if user[0]=='a': #access
        #print(user) #action
        count = count +1
        #count +=1



#jodash koni

mylist=[]
for user in users:
    if user[0]=='a': #access
        #print(user) #action
        #count = count +1
        #count +=1 
        mylist.append(user)



#pass , continiue , break



#for dashtim ---> 

#static repeat, dynamic repeeat , iteration 


#---> 

#tamrin 9 --> listi 
#yek adad az karbar daryaft konid , 
#barresi konid dar list vojod darad ya na



numbers= [4,9,15,23,42,56,71]

user_number  = int(input('yejk adad begoo:'))

for number in numbers:
    if number==user_number:#access
        #print(number)
        print('peyda shod')
        
    
    

#ta inja --> age adadi k too liste bdi --> peyda shiod

#moshkel --> 


#step baalatr --> age nabod chi??


numbers= [4,9,15,23,42,56,71]

user_number  = int(input('yejk adad begoo:'))

for number in numbers:
    if number==user_number:#access
        #print(number)
        print('peyda shod')
        
    else:
        print('nabood')


#bia beshmoaram bbinm inja hast ya nist badesh handle


numbers= [4,9,15,23,42,56,71]

user_number  = int(input('yejk adad begoo:'))
count = 0 
for number in numbers:
    if number==user_number:#access
        count = count + 1 
        #count +=1


if count==0:
    print('peyda nashod')
else:
    print('peyda shod')
    
    

#count = 0 ---> peyda nashod 
#>0 --> peyda shod
    






numbers= [4,9,15,23,42,56,71]

user_number  = int(input('yejk adad begoo:'))
count = 0 
for number in numbers:
    if number==user_number:#access
        count = count + 1 
        #count +=1


if count==0:
    print('peyda nashod')
else:
    print('peyda shod')
    print(user_number)
    
    
    
    
#==========================
#==========================
#==========================


numbers= [4,9,15,23,42,56,71]

user_number  = int(input('yejk adad begoo:'))
count = 0 
for number in numbers:
    if number==user_number:#access
        break 
        #count +=1
    count =count + 1



if count==len(numbers):
    print('peyda nashod')
    
else:
    print('peyda shod')
    
    

    
#==========================
#==========================
#==========================
#==========================

#while -->

#for --> loop -->
#static loop , dynamic looop , iteration 


#conditional looop nadarim --> ta zamani k ... edame bede looopo

#ta zamani k user nazade yes hey azash bepors 

#for i in range(0,)
'''
for i in range(0,binahayat):
    answer = input('taeid mikonid?:')
    if answer=='yes':
        break

'''

#naghse for loops -> hamin --> while 

#while --> baraye rafe in moshkel bood -->
#mesle yek for amal kone 

#for --> while bokone  + inkar

#static repat,dynamic repeat , iteration --> for
#conditional loop --> while (static,dynamic,iteration mishe anjam dad)



#dastooro yad begir
'''
sakhtar


while shart:
    dastooor
    

ta zamani k shart true hast dastoor ro ejra kon




'''


'''
sen = int(input('senet cheghadre?:'))

while sen>18:
    print('salam')
'''

#aval vorodi gate --> shart True --> miofte too loop

#sen = 12 --> hichvaght hichi ejra nmishe skip
#sen = 20 --> vorod mikone ? --> print('salam')
#barmigarde b shart sen>18  -->true --> print(salam)
#barmigrde -->

#hichjore shart mishkane ? na -> endless loop --> sharte ekhtetam dashte bashid



'''


while shart:
    dastoooor
    
    
    
1---> yek kari koni --> sharte vorod dashte bashi

2---> yek kari koni --> sharte khoroj dashte bashi


'''

#karbord --> standard


answer = input('taeid mikonid?:')

#ta zamani k javabe user yes nabod -> hey bepors

while answer!='yes':
    answer = input('taeid mikonid?:')


print('taeid shod')


#yes --->while answer!='yes': -->answer!='yes'-->false --> na


#no , hgshjgdadjhg --> answer!='yes' --> true --> answer = input('taeid mikonid?:')

#answer!='yes' --> True --> 


#mishkone loopo? --> yes 

    



'''
taeid mikonid?:no
taeid mikonid?:noooooo
taeid mikonid?:dsjh
taeid mikonid?:cdss
taeid mikonid?:cdssdczx
taeid mikonid?:dfcxcx
taeid mikonid?:dfccx
taeid mikonid?:ccxxc
taeid mikonid?:cdxxcc
taeid mikonid?:yes
taeid shod
'''




for i in range(0,10):
    print('salam')
    
    





#---------------

while i<10:
    print('salam')


#1---> tarif konid variable haye dakheel sharto
#i is not defined 

#for i in range(0,10) --> i =0 ,..........

#while i<10 --> i chie??

#aval i ro tarif konid


i=0
while i>10:
    print('salam')
    
    
#while i>10 --> i=0 -> i>10 --> false -> vared nmsihe

#2-->gate e avali true bshe -> hsarte vorod bahs


i=0
while i<10:
    print('salam')


#ta abad i<10 
#ednless loop

#3---> sharte ekhtetam, kokmak be ekhtemame loop

i=0
while i<10:
    print('salam')
    i  = i + 1
    
    
#0 ta 9 >>>
#i=0 --> tarif shiodd
#i<10 --> True --> vared mishe
#print('salam') i=0+1=1

#i<10 -> 1<10 --> True ->vared
#print('ssalam)--> i = 2


#i<10 -> 2<10 --> True ->vared
#print('ssalam)--> i = 3


#i<10 -> 3<10 --> True ->vared
#print('ssalam)--> i = 4


#i<10 -> 4<10 --> True ->vared
#print('ssalam)--> i = 5


#i<10 -> 5<10 --> True ->vared
#print('ssalam)--> i = 6

#i<10 -> 6<10 --> True ->vared
#print('ssalam)--> i = 7

#i<10 -> 7<10 --> True ->vared
#print('ssalam)--> i = 8

#i<10 -> 8<10 --> True ->vared
#print('ssalam)--> i = 9

#i<10 --> 9<10 --> true --> vared
#print(salam) --> i = 9+1 = 10

#i<10 --> 10<10 --> FALSE --> mishkone -> endless loop



i=0
while i<10:
    print('salam')
    i  = i + 1
'''
ta zamani k i<10 hast print(salam) i=i+1


'''
    
 
for i in range(0,10,1):
    print('salam')
'''
i --> 0 1 2 3 4 5 6 7 8 9 
done done print salam

'''
    


#static repeat
i=0
while i<10:
    print('salam')
    i  = i + 1
 
    
#dynamix repeat
i=0
while i<10:
    print(i)
    i  = i + 1
    
    
    
#cobditional loop

answer = input('aya taeid ?:')
while answer!='yes':
    answer = input('aya taeid ?:')





#-----------------------------
#while True ---> 

#while True : 

#1->hamishe varede in loop mishe --> baraye hame
#coda ha varede in loop mishe

#endless loop shart True i ro zid kon, inputo yes 
#too delsh --> break


'''
while True:
    answer = input('aya taeid mikonid?:')
'''
#in ro ejra konm -> hamishe soal miiporese


while True:
    answer = input('aya taeid mikonid?:')
    if answer=='yes':
        break




'''

----------------
tamrine 20 --> daryafte adade motabar
barname ei benevisid az karbar yek adad beyne 1 ta 100 begirad

agar adad kharej az in range bood barname doabre az karbar
adad begire , ta zamani edame bede ke yek adade motabar bede 
(1-100) namayesh bede

----------------

tamrine 22--> ramze oboord
password = 'python123'  az useer begiirid
ta zamani k eshtebah zade --> hey begirid 
age doros zad --> login successfull
----------------

23 -->  Mahdoodiate tedad talash baraye vorood -->
password = admin123
karbar 3 bar forsat dare , 
ag doros bood --> access granteed
age eshtebah bood --> tedad forsat baghimande neshon bde
age har se ta eshtebah bood --> accoutn lkocked

'''



#step1 --> farsi ba khodam harf miznm


#mikham az taraf --> adad begiram 

#byen 1 ta 100 bashe --> okeye , age na --> dobare begir


number = int(input('number:'))

if number<1 or number>100:
    number = int(input('number:'))
else:
    print('awlie')
    print(number)
    


#tekrar --> halgheye conditional --> 

#True -->code bad az whiel true 


while True:
    number = int(input('number:'))
    
    if number>1 and number<100:
        print(number)
        break

    





while True:
    number = int(input('number:'))
    
    if number>1 and number<100:
        print(number)
        break
    else:
        print('khata')

    



#gheyre True


number = int(input('number:'))
#while sharte vordoi --> bian too looop
#kia mikhay bian too looop
#kia mikhay hey azashon soal bshe ? -> onaei k eshtebah migan
#< 1   >100  Ya

while number<1 or number>100:
    number = int(input('number:'))

print(number)


    

'''
tamrine 22--> ramze oboord
password = 'python123'  az useer begiirid
ta zamani k eshtebah zade --> hey begirid 
age doros zad --> login successfull

'''


#------while true

#dakhele True begir hamechio -->hamishe ejra

admin_password = 'python123'

while True:
    user_password  = input('password:')
    
    if user_password==admin_password:
        print('login successfully')
        break



#frghi ndre

admin_password = 'python123'

while True:
    user_password  = input('password:')
    
    if user_password==admin_password:
        break


print('login successfully')




#==========================

admin_password = 'python123'

while True:
    user_password  = input('password:')
    
    if user_password==admin_password:
        print('login successfully')
        break
    else:
        print('wrong password!')





#==========================

admin_password = 'python123'
user_password  = input('password:')


#gir bendazam? --> kasaei k password eshtebah hast baya dgir bioftn
#sharteshon True beshe

while user_password!=admin_password:
    user_password  = input('password:')
    
    
print('login successfully')




#=================================================
#=================================================
#=================================================


admin_password = 'python123'
user_password  = input('password:')

while user_password!=admin_password:
    print('wrong password!')
    user_password  = input('password:')
    
    
print('login successfully')




#=================================================
#sabte nam --> password , confirm password --> ta zamnai yeksan nabahse --> hey eshtebahe


password = input('password:')
confirm_password =  input('confirm password:')

while password!=confirm_password:
    print('password and confirm password is not same')
    password = input('password:')
    confirm_password =  input('confirm password:')


print('sign up succefully')








while True:
    password = input('password:')
    confirm_password =  input('confirm password:')
    
    if password==confirm_password:
        print('sign up succefully')
        break
    else:
        print('wrong ')



'''
23 -->  Mahdoodiate tedad talash baraye vorood -->
password = admin123
karbar 3 bar forsat dare , 
ag doros bood --> access granteed
age eshtebah bood --> tedad forsat baghimande neshon bde
age har se ta eshtebah bood --> accoutn lkocked

'''

admin_password ='admin123'
count = 0 
while True:
    if count>=3:
        print('account locked')
        break
        
    else:
        user_password = input('password:')
        
        if user_password==admin_password:
            print('login successfully')
            #count = 0
            break
        else:
            count = count + 1
            print('wrong password')
            print('tedade baghimonde:',3-count)
    






admin_password ='admin123'
max_count = 3
while True:
    if max_count==0:
        print('account locked')
        break
        
    else:
        user_password = input('password:')
        
        if user_password==admin_password:
            print('login successfully')
            #count = 0
            break
        else:
            max_count = max_count - 1
            print('wrong password')
            print('tedade baghimonde:',max_count)
    





#-------

admin_password ='admin123'
count = 0

while count<3:
    user_password = input('password:')
    
    if user_password==admin_password:
        #print('succefful')
        break
    else:
        count = count + 1 
        print('tedade baghimande:',3-count)
    
    


if count>=3:
    print('account lcoked')
else:
    print('succefful')
    
    
    
    
    
    
    





admin_password ='admin123'
count = 0

max_limitation_password = 3


while count<max_limitation_password:
    user_password = input('password:')
    
    if user_password==admin_password:
        #print('succefful')
        break
    else:
        count = count + 1
        print('tedade baghimande:',max_limitation_password-count)
         

            
    
if count>=max_limitation_password:
    print('account lcoked')
else:
    print('succefful')
    
    


#-------------

admin_password ='admin123'
count = 0
max_limitation_password = 3

while count<max_limitation_password:
    user_password = input('password:')
    
    if user_password==admin_password:
        #print('succefful')
        break
    else:
        count = count + 1
        if max_limitation_password>count:
            print('tedade baghimande:',max_limitation_password-count)
            

    
if count>=max_limitation_password:
    print('account lcoked')
else:
    print('succefful')
    
    
#12:45

#===============================
#===============================
#===============================
#===============================
#===============================
#===============================
#===============================
#===============================
#===============================
#===============================
#===============================


#1----> jologiri az tekrar


#gahi yek kar ro anjam middid --> 4,5 khat code hast

#In akr ro ziad tekrar mikonid --> har dafe 5 khato benevisam


#5 khat --> capsule --> sedash konm??




#2-----> flexible --> monatef bodane karhaei k mikonam
#5 , 10 , 100 khat minevisam -> ghesmat haeish frgh dre -> 
#max --> 3 
#8 khat code bod

#3 ta nahayat

#5 nahayat bashe

#capsule --> check_password(3)    check_password(5)





#ghavihast

password = input('password:')


if len(password)<8:
    print('kotah')
elif password.isalpha():
    print('adad nadare')
elif password.isdigit():
    print('horod nadare')
elif password.islower() or password.isupper():
    print('ham kochik ham bozorg nis')
else:
    print('Password morede ghaboole')
    
    
#app --> 1000 khat code --> 5 bar niaz drm check konm


#BOX --> sedash konm

#check_password(password)


#4 ,5 --> 100 khat

#3-->easy debugging and development
 
#error dashtim -->  8 ja parakande too code neveshte basham
#har 8 ghesmato ytaghir bdm

#8 --> check_password() --



'''
Karborde tabe (function)



1---> definition --> besazi tabe 

2---> call , farakhani, use






----------1 function definition -------------------
name --> ghavanin --> known() , adad , character bjoz _ , case sebsetive Func func
#lower() upper()  print() --> () tabe --> parantez tabe mide??


#tabe -->

VCorodii -----> BOX ---> khoroji

() e tavabe --> yek gate e hast k vorodi migire 


def name(vorod1):
    #body
    karam loigicam 
    



'''

#password ---> BOX --->

def check_password(password):
    
    if len(password)<8:
        print('kotah')
    elif password.isalpha():
        print('adad nadare')
    elif password.isdigit():
        print('horod nadare')
    elif password.islower() or password.isupper():
        print('ham kochik ham bozorg nis')
    else:
        print('Password morede ghaboole')
    

    
    
#hich etefaghi nmiofte -_> ejra nmishe , loigic 

#yek tabe misaze bename check_password(password) --> 

#zarf = .....
    
    
    
    



#passsword --> input , frontend , api ,..excell ,....
#2--> call
#check_password(password)
    
password = 'salam'
#checking_password(password) #NameError: name 'checking_password' is not defined

check_password(password,100)
#TypeError: check_password() takes 1 positional argument but 2 were given

check_password()
#TypeError: check_password() missing 1 required positional argument: 'password'


check_password('salam') #kotah



#=======================================


# a , b ---> BOX ---> c

def add(numb1,numb2): #parameter
    result = numb1 + numb2
    print(result)
    



add(10) #TypeError: add() missing 1 required positional argument: 'numb2'
add(10,20,30) #TypeError: add() takes 2 positional arguments but 3 were given

add(10,20) #30   positional argument

#argument
add(numb1=10 , numb2=20) #30   keyword argument




#============================
#============================
#============================
'''
Ta inja fhmidim  tabe--> yekc hzii hast voirodi --> box --> khoroji mide

yek bar bayad define beshe


def name(vorodi,vor2,....):
    body
    
    
dakhele body --> dastoorat

*yekbar bayad define beshe badesh fght cal kon

call 
name(be tedade vorodi )



4  dast taghsim mishavand





1- Vorodi dare , khoroji nadare


2- vorodi dare, khoroji dare 


3-vorodi nadare , khoroji nadare


4-vorodi nadare, khoroji dare

'''


#1--vorodi dare khoroji nadaree

def add(numb1,numb2):
    result = numb1 + numb2 
    print(result)
    
    
    
add(numb1=10 , numb2=20) #30
#add(10,20)


#print be manie khoroji nist
#30 -->dastoor print kon

zarf = add(numb1=10 , numb2=20)

print(zarf) #None


#2-- vordoi dare khoroji dare

def add(numb1 , numb2):
    result = numb1 + numb2 
    #print(result)
    return result



zarf = add(10,20)

print(zarf) #30





def add(numb1 , numb2):
    result = numb1 + numb2 
    print(result)
    return result


zarf = add(10,20)




#3-vorodi nadare khoroji nadare



def welcome():
    print('salam')
    
    

welcome() #salam



def welcome():
    print('bename khoda....')
    
    print('salam arz shod khedmate tam,ame moshatarian.....')
    
    
    print('......')
    
    
    
welcome() 




#4-vorodi nadare, khoroji dare


def pi():
    return 3.14

a = pi()





pi=3.14

a=pi
    

#===================================
#===================================
#===================================
#===================================

def add(numb1,numb2):
    result = numb1 + numb2
    return result
    print('salam')
    

zarf = add(10,20)







def add(numb1,numb2):
    result = numb1 + numb2
    return result



zarf = add(10,20)
'''


def add(numb1,numb2):
    result = numb1 + numb2
    return result



zarf = add(10,20)

30 ? -> zarf

'''

add(10,20)
#Out[38]: 30




len('salam') #Out[39]: 5

a=len('salam')
print(a) #5


print(len('salam')) #5








def tafrigh(numb1,numb2):
    result = numb1 - numb2 
    return result 



def taghsim(numb1,numb2):

    result = numb1/numb2
    return result

zarf = taghsim(10,0)

'''
Traceback (most recent call last):

  Cell In[42], line 6
    zarf = taghsim(10,0)

  Cell In[42], line 3 in taghsim
    result = numb1/numb2

ZeroDivisionError: division by zero
'''




def taghsim(numb1,numb2):
    if numb2==0:
        print('nemishavad')
        return None 
        
    
    result = numb1/numb2
    return result



zarf = taghsim(10,20)
#zarf = 0.5

zarf = taghsim(10,0) #nemishavad
print(zarf) #None



def taghsim(numb1,numb2):
    if numb2==0:
        print('nemishavad')
        #return None 
    else:     
        result = numb1/numb2
        return result




#fuhnction essential



#calculator(numb1,numb2,operation)
#operation--> jam --> jameshon kone khoroji resulto
#tafrigh , taghsim , ... 

#jam tafrigh taghsim zarb --> returnNone


'''

esme tabe chie , vorodi khorijisho moshakahasmikonm 
shoro b code nevisi


calculator(numb1,numb2,operation)

v1,v2,v3 ---> BOX ---> O1


'''


#def calculator(a,b,c)



def calculator(numb1,numb2,operation):
    if operation == '+':
        result = numb1 + numb2 
        return result 
    
    elif operation =='-' or operation=='tafrigh':
        result = numb1 - numb2 
        return result 
    
    elif operation =='*':
        return numb1 * numb2
    
    elif operation=='/' :
        if numb2==0:
            print('adade dovom nemitavand 0 bashad')
            return None 
        else:
            result = numb1 / numb2 
            return result 
        
    else:
        print('Invalid operation , amaliate na motabar')
        return None
        
    
    
#positional arguments
zarf = calculator(10,20,'+')
print(zarf) #30


#keyword arguments
zarf = calculator(numb1=10 , numb2=20 , operation='+')
print(zarf)





#
a= int(input('numbere1:'))
b=int(input('numbere 2 :'))
c= input('operation:')

zarf = calculator(numb1=a , numb2 = b ,operation =c)





#def exampel(a):
    #for i in a :
    




#exampel(10)
#exampel('ds')


#ezample([10,20,30,40])


myusers=['ali','reza','hamid','hamid']

zarf = len(myusers)
print(zarf) #4


def my_len(zarf):
    count = 0 
    for i in zarf:
        count = count + 1
    
    return count 
    
     
zarf = my_len(myusers)
    
zarf = my_len(['ali','reza','hamid','hamid'])

print(zarf) #4




sum([10,20,30,40]) #Out[53]: 100



def my_sum(my_list):
    total = 0 
    for i in my_list:
        total = total + i
        
    return total



zarf  = my_sum([10,20,30,40])
print(zarf) #100





'''
25,26 soal bood 



L5  -->



L6 --> 
esm(vorodi)


'''


'''

tamrine 5 --> liste zir ro dar nazar bgirid

numbers = [12,7,25,18]

fghr adade zoj ro chap konid (namayesh)




zoj_namayesh(list):
    

'''



numbers = [12,7,25,18]
for number in numbers:
    if number%2==0:
        print(number)
    
    
    
    
    
    
    
def zoj_namayesh(my_list):
    for number in my_list:
        if number%2==0:
            print(number)
        

zoj_namayesh([10,20,30,32,33,67])

zoj_namayesh([12,7,25,18])




'''
1--> har tabe chanta vorodi  khoroji (khorji dare ya nadare)

2--> tabe minevisid --> ag moshkel -> bedone tabasho benevsi
--> tabe

3--> dakheel tabe --> input bzari




'''




def begir():
    
    sen = input('sen:')





begir()






def check_password():
    while True:
        password = input('password:')
        
        if password =='admin1234':
            print('login succeffulyy')
            #break 
            return 







