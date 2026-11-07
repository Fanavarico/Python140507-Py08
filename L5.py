"""
In The Name of GOD

Created on Fri Nov  6 09:55:36 2026

@author: Ali Pilehvar Meibody


L5





1- Python built in function
print() type() len() input() .....


2- Keywords ---> harmoghe ke bekhahim logice (manteghe) barnamaro
taghir bedim miaeim az keyword ha estefade mikonim



    2.1. Conditional Staatements --> dastoorate sharti
    
    
    
    
    
    2.2. Loop (halghe ha)


3- Variables (moteghayer),zarf

    3.1. Numbers (int,float,complex)
        arithemtic operation --> ** * / + - =
        comparisonal --> == != > >= < <=
    
    3.2. Boolean --> True False
    
    3.3. String --> reshte haei az character ha
    
        name ='sdsdjds372723'
        
        zarf[index]   index az 0
        
        slicing --> zarf[start:end+1:step]
        
        str functions --> zarf.function()
        
        emal nemishan , khorohji midan
        
        new_zarf = zarf.function()
        
        .lower() .upper() .title() .replace() .strip()
        .find() .count()
        .islower() .isupper() .isdigit() ...
        
    3.4. Iterables --> multiple values in one variable
    
        3.4.1. List --> order (index),changable, allow duplciated
            a = [10,20,30,40]
            a[index]
            slioce
            
            a[4]=2000
            
            list functions --> emal mishodan,khoroji nemidan
            
            zarf.append(ddsdds)
            
            
        3.4.2. Tuple --> order (index) , unchanagbale, allow duplicated
            DATABASE , FUCNTIONS
            
            a = (10,20,30)
            a=(10,)
            
            tuple functions 
            
        3.4.3. Set --> no order (index) , unchangable, no duplciatd
            a={10,20,30}
            seriue riaziat
            
            .intersection()
            .difference()
            
            
        3.4.4. Dictionary --> Informations
        
            a={key1:value  , key2: value}
            
            
            
            index value
            
            
            
            key value
            
            
"""


#======================
#======================
#======================
#======================
#======================
#======================


'''
Dastoorate sharti


print('salam')  hamishe ejra mishe

a = 10 


c = b + a


har dastor yek khat ya chandind khat hamish eejra mishe

age bekham shartish konnm --> hamishe ejra nshe , be yek
sharti vabaste bashe




2.1.1. Just if --> rahzan --> catch koni (begirish)


if shart:
    dastooor
    dastoorat....
    
    

if sen<18:
    print(.......)
    
    
    

        shart
        |
        |
     ---------
    True     False
    |         |
    dastoor   |
    |---------|
         |
         |
         
         

agar true beshe dastopr ejra mishe
age false beshe --> hichi 


    
    
2.1.2. If else --> dorahi 

age shod in kar 
age nashod oon kar


        shart
        |
        |
     ---------
    True     False
    |         |
 dastoor1    dastoor2
    |---------|
         |
         |
       
if shart:
    dastoor1
    dastooorat1
else:
    dastoor2
    dastoorat2
         



2.1.3. If elif ...--> 
multiple selections , Range
machine hesab --> age jam bod inka,r ag felan bod 
range ---> agar nomreh  byen 20 ta 18 --> , 18 - 16 -,,....




if shart1:
    dastooor1
    dastoorate1
elif shart2:
    dastooor2
    dastoorate3
elif shart3:
    ....
else:
    dastoor4




        shart1
        |
        |
     ---------
    True     False
    |         |
 dastoor1    shart2
    |        |
         ---------
        True     False
        |         |
        Dastor2   shart3
                  |
             ---------
            True     False(else)
            |         |
            dastor3   dastoor4
            
         |
         |
       


if haye too dar tooo
if shart1:
    if shart2:
        if shart3:
            ...
        else:
            
    else:
else:
    
    
    
    
shart --> True False



if shart -->


comparisonal --> == != > < <= >=
tavabe --> isdigit()
function ---> true false 


if --> bezarim --

if check mikone gozareye jolosh Truye hast ya false






AND or --->

age do shart dari

    
do shart hatman True bashan 

True True ----> shart1 and shart2


hadeagghal yeki , ya yedonash hata
True True
True False
False True


or




chandin shart --> 
shart --> list

all() --> hatman bayad hamashon satisfy --> true beshe
any() --> hadeghal yedonash


'''



'''
0---> agar , dorahi , dorah haye to dar too , jolo yechizio begiri
    range, chandin entekhab
    
    --> conditional statement
    
    
1---> bedonid az kodom bayad estefade konid



2---> chijori benevisi -> syntax, sakhtar



'''
#------------------------------
#--------L4 Taklif ------------
#------------------------------


#---------------0---------------------------
#agaro ama , check konam --> conditional statement --> dastorate shart

number = float(input('adad bede:'))

#dorahi 
#shart ---> true false

if number>=0:
    print('mosbat hast')
else:
    print('MANFI hast')
    
'''

        number>=0
        |
        |
     ---------
    True     False
    |         |
 mosbat    manfi
    |---------|
         |
         |
         
'''
    
#in ye raveshe dg
#-----------------------------
if number<0:
    print('manfi hast')
else:
    print('mosbat hast')
    
    
    
    
#-------------------------
#mosbat, manfi , 0 --> 3 halat
#2 rah

#if elif 
if number>0:
    print('mosbat')
elif number==0:
    print('0')
else:
    print('manfi')
    
    
    
 
    
if number==0:
    print('0')
elif number>0:
    print('mosbat')
else:
    print('manfi')
    

'''

        aya ba 0 barabari?
        |
        |
     ---------
    True     False (baraye kasani hast k 0 nistan)
    |         |
 0           bozorgtar az 0 i?
    |        |
         ---------
        True     False (else)
        |         |
        mosbat   manfi

            
'''


if number>=0:
    if number==0:
        print('0')
    else:
        print('mosbat')

else:
    print('manfi')

#0 --> dobar barresi mishe
#mosbat --> dobar bareshi
#Manfi --> 1 bar
#5 ta mohasebe







if number==0:
    print('0')
elif number>0:
    print('mosbat')
else:
    print('manfi')

#0 --> yekbar mohasebe
#manfio mosbat -> dobar mohasebe
#5 ta mohasebe




#if number==0 and number>0:
    



#----------------------------------
number = float(input('adad bede:'))
#dorahi 
#shart ---> true false

if number>=0:
    print('mosbat hast')
else:
    print('MANFI hast')
    
    
    
#dah --> strin --> float
#adade kham
raw_number = input('adad bede:')


if raw_number.isdigit():

    number = float(raw_number)
    #dorahi 
    #shart ---> true false
    
    if number>=0:
        print('mosbat hast')
    else:
        print('MANFI hast')
        
#agr bod (adad) -->floate sh-->check 
#agar nabod --> bikhial    
    
    
    



raw_number = input('adad bede:')

if raw_number.isdigit():

    number = float(raw_number)
    #dorahi 
    #shart ---> true false
    
    if number>=0:
        print('mosbat hast')
    else:
        print('MANFI hast')
        
else:
    print('shoma adad vared nakardid')





#isinstance(chizi,typi)

#if ...



#isdigit()


#10.2323 --> . 

#-11000 --> - 


#isalpha() --> 
#10salam




a=-1.5

#isinstance()
#isinstance(number,float)


a=10
isinstance(a,int) #Out[9]: True
 
isinstance(a,str) #Out[10]: False


#isinstance(chiz,float)



raw_number = input('adad bede:')

if raw_number.isdigit():
    number = float(raw_number)
    #dorahi 
    #shart ---> true false
    
    if number>=0:
        print('mosbat hast')
    else:
        print('MANFI hast')
    

elif raw_number[0] == '-' :
    clean_number= raw_number[1:]
    if '.' in clean_number:
        final_number = clean_number.replace('.','')
        
        if final_number.isdigit():
            number = float(raw_number)
            #dorahi 
            #shart ---> true false
            
            if number>=0:
                print('mosbat hast')
            else:
                print('MANFI hast')
                
elif '.' in raw_number:
    clean_number = raw_number.replace('.','')
    if clean_number.isdigit():
        if final_number.isdigit():
            number = float(raw_number)
            #dorahi 
            #shart ---> true false
            
            if number>=0:
                print('mosbat hast')
            else:
                print('MANFI hast')
                
else:
    print('adad vared nakardi')
        
    
    
    
            
#------





is_digit=False
raw_number = input('adad bede:')

if raw_number.isdigit():
    is_digit=True
elif raw_number[0] == '-' :
    clean_number= raw_number[1:]
    if '.' in clean_number:
        final_number = clean_number.replace('.','')
        
        if final_number.isdigit():
            is_digit=True
    
       
elif '.' in raw_number:
    clean_number = raw_number.replace('.','')
    if clean_number.isdigit():
        if final_number.isdigit():
            is_digit=True
                






#if is_digit==True:
    
if is_digit:
    number = float(raw_number)
    #dorahi 
    #shart ---> true false
    
    if number>=0:
        print('mosbat hast')
    else:
        print('MANFI hast')
    
    
    
    
    

    
  
    
  
    
#try:
#    raw_number = input('adad bede:')








#---------------------------------
#dorahi ---> if else


number = float(input('adad bede:'))


#zoj --> baghimandash b 2 --> 0 bshe

if number%2==0:
    print('zoj')
else:
    print('fard')
    
    
    
    



#----------------------
#mosbate zoj
#manfie zoj 

#mosbate fard
#manfie fard



number = float(input('adad bede:'))

if number >=0:
    #mosbata
    if number%2==0:
        print('zoje mosbat')
    else:
        print('farde mosbat')
    
else: #manfi
    if number%2==0:
        print('zoje manfi')
    
    else:
        print('farde manfi')
        
    









number = float(input('adad bede:'))

if number%2==0:
    #zoja
    if number>=0:
        print('zoje mosbat')
    else:
        print('zoje manfi')
     
else:
    #farda
    if number>=0:
        print('farde mosbat')
    else:
        print('farde manfi')
        
        
    




if number >=0:
    #mosbata
    if number%2==0:
        print('zoje mosbat')
    else:
        print('farde mosbat')
    
else: #manfi
    if number%2==0:
        print('zoje manfi')
    
    else:
        print('farde manfi')
        














'''
vorodi --> to form --> frontend --> jolosho begiri --> adad vared koni


do --> '


def --> re---> search mikone -> 

isdigit() --> adad hast ya nis --> seno , adadde sabet

float --> function






'''
















#hoshdare battry

battery_level = float(input('darsade battery ro begoo:'))

#barasye yeseri afrad --> yekseri afrad catch --> just if

if battery_level<=20 :
    print('be charger vasl sho')
    
    
print('barresi tamam shod')


'''

        battery<20
        |
        |
     ---------
    True     False
    |         |
    charger   |
    |---------|
         |
         |
     barresi tamam shod
         



darsade battery ro begoo:60
barresi tamam shod




darsade battery ro begoo:12
be charger vasl sho
barresi tamam shod


'''




#--->mojodie foroshagh

#mojodie mahsol ro begire
stock=float(input('mojodi:'))

if stock==0:
    print('mojod ast')
else:
    print('mojod nist')
    
    
#---------
#price --> 

#hazine mahsool 1 million --> raygan
#500 hezar ta 1 million --> 30 hezar
#kmstaraz az 500 --> 60 hezartoman


#range mikonim

price = float(input('price :'))

if price>1000000:
    print('raygan')
elif price>500000: # 1 million va 50000
    print('30 hezar')
else:
    print('60 hezar')





#-----------
price = float(input('price :'))

if price>1000000:
    print('raygan')
elif price>500000: # 1 million va 50000
    print('30 hezar')
elif price>0:
    print('60 hezar')
else:
    print('gheymat nemitavand manfi bashad')




#====================
#====================
#====================



price = float(input('price :'))

if price>1000000:
    final_price = price
    print(final_price)
elif price>500000: # 1 million va 50000
    final_price = price + 30000
    print(final_price)
elif price>0:
    final_price = price + 60000
    print(final_price)
else:
    print('gheymat nemitavand manfi bashad')






#====================
#====================
#====================
users=['ali','vahid','reza']
Moshtarak_pass = 'python123'

username = input('username:')
password = input('password:')


if username in users:
    if password == Moshtarak_pass:
        
        print('khosh omadid')
    else:
        print('password eshtebah hast')
    
    
    
else:
    print('karbar mojod nist')


#.env


#encrypt --> hash 

#[box] --> 256 

#ali 
#1234 



#1234 ---> djhsas87ayz3newy0a8s7dynx087aynsd87xynes8bt

#passwqord --> hash --> 


#======================
#======================
#======================
#======================

'''
agar kamtyarta az 8 charatcer --> rqamz kootahr

age fght adad --> ramz fght adad

agar fasele dasht --> ramz daraye fasele as


'''


password = input('password:')

if len(password)>8:
    if not password.isdigit():
        #if password.count(' ')==0:
        #if password.find(' ')==-1:
        if ' ' not in password:
            print('password ghabele ghabole')
            
        else:
            print('passworde shoma eshtebahe')
        
    else: #isdigit()
        print('shoma fght adad vared krdi')
        
else:
    print('password kootah hast')







if len(password)>8:
    if ' ' not in password:
        if not password.isdigit():
        #if password.count(' ')==0:
        #if password.find(' ')==-1:
            print('password ghabele ghabole')   
        else:
            print('passworde shoma fght adad')
    else: #isdigit()
        print('shoma fght space krdi') 
else:
    print('password kootah hast')



'''

doroste 

mayabesh --> joloye avalin error ro migire , 

hame error haro neshon mide




'''





#------
password = input('password:')

if len(password)<8:
    print('short password')
    
if ' ' in password:
    print('space dari')
    
if password.isdigit():
    print('fght adad')
    
    
print('moafagh bood')
    

#moshkel ine ke koja bgim agha moafagh bod?

#function --> return


password = input('password:')

if len(password)<8:
    #print('short password')
    raise ValueError('short password')
    
if ' ' in password:
    #print('space dari')
    raise ValueError('space dari')
    
if password.isdigit():
    #print('fght adad')
    raise ValueError('fght adad')
    
    
    
print('moafagh bood')




#-----------------------------------
#-------------------------------------
password = input('password:')
length_valid= True
space_valid = True 
digit_valid = True 


if password<8:
    length_valid = False 
    print('password is short')
     
if ' ' in password:
    space_valid = False 
    print('space in your password')
    
    
if password.isdigit():
    digit_valid= False
    print('hamash az adad tashkil shode')
    
    
if all([length_valid,space_valid,digit_valid]):
    print('moafagh sabt shod')
    
 
    
'''
be ezaye done donash




'''



#if elif -->

if len(password)<8:
    print('ramz kotahe')
elif ' ' in password:
    print('space hast')
elif password.isdigit():
    print('password is full of digit')
else:
    print('moafaghe')
    


#----------------
##----------------



if len(password)<8:
    print('short password')
elif password.isdigit():
    print('all is digit')
elif password.isalpha():
    print('is all alpha')
elif password.islower():
    print('You must use lower and upper case')
elif password.isupper():
    print('you must use mix of upepr and lower')
#elif '@' in password:
else:
    print('moafagh bood')
    
    

#done done error haro bde --> if hay emostaghel
    
    
#-------------------------------
#-------------------------------
#-------------------------------
#-------------------------------
#-------------------------------
#-------------------------------


#10 bar benevisam
print('salam')





print('salam')
print('salam')
print('salam')
print('salam')
print('salam')
print('salam')
print('salam')
print('salam')
print('salam')
print('salam')
print('salam')





#mikham ye khat benevisam 10 bar ejra bshe

#repeat(10):
#    print('salam')


'''
repeat --> for -->

keyword --> logico taghir bdi

logic --> az bala be paein , chap b rast ,khat b khat

ye khat ya chandin khat ro chandin bar tekrar beshe


--> for



manteghe poshte for --> hads nazanim , mantegh robegirim


shomarande --> zaarf --> i , shomarande, j , ...

rangi --> iterable --> list() --> [1,2,3] harchi


be ezaye zarf(i) dakhele in list done done i ro ono bzar

i in [1,2,3,4,5]

i=1--> dastoro ejra kon
i=2 --> dastoro ejra kon
i=3--> dastoro ejra kon
i=4--> dastoro ejra kon
i=5--> dastoro ejra kon




'''




for i in [1,2,3,4]:
    print('salam')
    
'''
be ezaye i haye dakhele [1,2,3,4] print salam kon




i=1 --> dastor ejrsa kon --> print(salam) -->salam
i=2 --> dastor ejrsa kon --> print(salam) -->salam
i=3 --> dastor ejrsa kon --> print(salam) -->salam
i=4 --> dastor ejrsa kon --> print(salam) -->salam



'''




for i in [1,1,1,1]:
    print('salam')

'''
i=1 --> print(salam) -->salam
i=1


'''




for name in [1,1,1,1]:
    print('salam')




for i in ['ali','vahid','reza']:
    print('salam')


'''
i=ali --> ejra mikone code ro -->print(salam) -->salam
i=vahid --> ejra mikone code ro -->print(salam) -->salam
i=reza --> --> ejra mikone code ro -->print(salam) -->salam


'''




for i in [1,2,3,4,5]:
    print('salam')

'''
i=1 -->print(salam) -->salam


i=5-->print(salam) -->salam

'''



#be exaye i dar      ta 100 

#for i in [1,2,3,4,5,........,]:
#    print('salam')

#tabeye dakheli --> range() --> misaze range(start,end,step)

a = range(1,10,1) #-->[1,2,3,4,5,6,7,8,9]

#1,2,3,4,5,6,7,8,9


for i in range(0,100,1):
    print('salam')
    
#i -->0  -->dastoor --> salam
#i-->1
#i-->2

#i=99 --> dastoor --> salam




#step by default --> 1

for i in range(0,100):
    print('salam')
    
    
    
#(0,100,1)

#start : 0 
#step : 1

#range(start,stop)

#range(start,stop,step)

for i in range(100):
    print('salam')
    
    
#application --> karbord for --> for loops

#static repeat --> tekrare sabet
#yek shoamrande, yek range , list , range

for i in [1,2,3,4,5]:
    print('salam')
    
    
for i in range(0,100):
    print('salam')

#dastoor sabete 

#i=1 -->dastor ejra --> dastoor (sabetre)
#i=2 
#i=3







#Dynamic repeat --> repeat mikone ama dynamice --> dastor sabet nist

for i in range(0,100):
    print(i)



    
    
'''
i=0 --> dastor ejra --> print(i) -->print(0) -->0
i=1 -->dastoor ejra --> print(i) -->print(1) -->1

dynamic reepeat --> shomarande dakhele 



'''
    

for i in range(0,5):
    print(i)


print('salam')




for user in range(0,5):
    print('salam')
    
#user = 0 --. print(salam)
#user -= 1



for user in range(0,5):
    print(user)
    
    
#user=0 -->print(user) =-->pritn(0) -->0

for i in range(0,5):
    print(i)


#-----
#static repeat()
#dynamic repeat()



a=10
b=20

for i in range(0,5):
    c = a + b

    b = a + i 

print(c) #

'''
i=0 -->ejra -->  a=10 , b=20 , c= 30 , b = 10+0 = 10
i=1 -->ejra --> a=10 , b=10 , c=10+10=20 , b=10+1=11
i=2 -->ejra --> a=10,b=11 , c=10+11 = 21 , b=10+2 = 12
i=3 -->ejra --> a=10,b=12 , c=10+12 = 22 , b=10+3 = 13
i=4 -->ejra --> a=10 , b=13 , c=10+13 = 23 , b=10+4 = 14

c = 19+i


i=100 --->  c = 19 + 100 = 119


'''


a=10
b=20

for i in range(0,5):
    
    print('i:',i)
    
    print('a',a)
    
    c = a + b
    print('c',c)
    
    b = a + i 
    print('b',b)
    
    print('-------')

print(c) #23


'''
i: 0
a 10
c 30
b 10


-------
i: 1
a 10
c 20
b 11
-------
i: 2
a 10
c 21
b 12
-------
i: 3
a 10
c 22
b 13
-------
i: 4
a 10
c 23
b 14
-------

'''


#==========================
#==========================
#==========================
#==========================
#==========================

#==========================
#==========================
#==========================
#==========================
#==========================






#8 modele hsohe masnoei 0--> Machine learning

#alpha --> 10,20,30,40,50,60

'''
model = SVM(alpha=10)
accuracy = model.accuracy
print(accuracy)


model = SVM(alpha=20)
accuracy = model.accuracy
print(accuracy)


model = SVM(alpha=30)
accuracy = model.accuracy
print(accuracy)


model = SVM(alpha=40)
accuracy = model.accuracy
print(accuracy)
'''



'''
for alpha in [10,20,30,40,50,60]:

    model = SVM(alpha=alpha)
    accuracy = model.accuracy
    print(accuracy)
'''

'''
alpha=10 --> SVM(alpha=10) --> train mikone 


'''




#for shomarandd dakkhele yek iterable --> iteration

for i in ['ali','vahid','reza','hamid']:
    print('salam')
    
    


'''
i = ali --> print('salam') --> salam 
i = vahid --> print('salam') ->salam


static repeat () -->tekrari anjam mide



'''



for i in ['ali','vahid','reza','hamid']:
    print('salam',i)
    
    
'''
i=ali --> print(salam,i) -->print(salam, ali) -->salam ali
salam vahid


dynamic repeat




'''
    
'''
Varresi --> m,ikham beram too yek list begardm donabel yechizi 

mikham dakhele yek iterables --> Iteration

'''
    
for i in ['ali','vahid','reza','hamid']:
    if i[0] =='a':
        print(i)
    
#ali
'''
i=ali -->dastoor
if i[0] =='a':
    print(i)
    
    
if a==a ->treu --> print(i) -->print(ali)



i=vahid --> dastoor
if i[0] =='a':
    print(i)
i[0] --> v =='a' -->false 
reza ,hmaid --. false

'''
    
users =   ['ali','vahid','reza','hamid']#...........1000000


for i in users:
    if i[0] =='a':
        print(i)
    



for user in users:
    if user[0]=='a':
        print(user)
        
        

#begard onaei k esmesho bozorgatr az 3 harfe

#for user in users:
    
for user in users:
    if len(user)>3:
        print(user)
        
'''

user=ali-->dastoor
if len(user)>3:
    print(user)
    
   
len(user)3>3 -> false -->ejra nmsihe


user =vahid
if len(user)4 >3 --> true --> ejra -_>print(user)-->print(vahid) -->vahid

'''



'''
iteration --> inside iterable

iterable --> xhizi hast ke ghabeliate iteration 

iteration --> 3 ta kar mikonm

users --> mikham onaei k avale esmeshon a e


--> access

-->action??

action --> printesh kon
--> beshmor
---> jodashon kon




'''

#print


for user in users:
    if user[0]=='a':  #access
        print(user) #action
        
        

users =   ['ali','vahid','reza','hamid','asal']#...........1000000

#beshmoram
count = 0 

for user in users:
    if user[0]=='a': #access
        #print(user)
        count = count + 1  #action
 
        
print(count) #2

'''
user = ali --> true --> count = count + 1 =0+1 = 1
vahid hamid faslse -->count hamone

asal --> count = count + 1 = 1 + 1 = 2 


'''
        
name='alipilehvar'

for i  in name:
    print(i)
    
    
#name --> elemnt --> ['a','l','i','p']

'''
a
l
i
p
i
l
e
h
v
a
r
'''



#------berizi too yek liste dige


users =   ['ali','vahid','reza','hamid','asal']#...........1000000

a_users=[] #Khali misazi

for user in users:
    if user[0]=='a': #access
        #print(user)
        #count = count + 1  #action
        a_users.append(user)
        



print(a_users) #['ali', 'asal']




#iteration mohem trin --> takalif mizarim

z=[10,20,30,40,50]
for i in z :
    print(i)
    
    
    
    
    
a = (10,20,30,40,50)
for i in a:
    print(i)


'''
10
20
30
40
50
'''


b ={10,20,30,40,50}
    
for i in b:
    print(i)
    
    
'''
50
20
40
10
30
'''


b ={10,10,20}

for i in b:
    print(i)
    
'''
10
20
'''



#dictioanry

information={'esm':'ali' ,'sen':30 }
    
for i in information:
    print(i)
    
#esm
#sen


    
    
#dictioanry 0--> iterable is kilidvazhe ha hast



for i in information.keys():
    print(i)
'''
esm
sen
'''



for i in information.values():
    print(i)
    
'''
ali
30
'''



for i in information.items():
    print(i)
'''
('esm', 'ali')
('sen', 30)
'''
    
    

a=('esm','ali')
print(a)  #('esm', 'ali')



#unpacking --> 

b ,c  = a 

print(b) #esm
print(c) #ali




    
for key,value in information.items():
    print('key',key)
    print('value',value)
    
'''
key esm
value ali



key sen
value 30
'''

for i in information.items():
    print(i)
    
    
for a,b in information.items():
    print('key',a)
    print('value',b)
    
    
    




'''

for ---> 


dakhele yek list --> oon username haei k fght az adad tashkil shode ro 
beshmorim


'''
    

usernames = ['dsad','dsads','3232','dsddsa','2132']
count = 0
for user in usernames:
    if user.isdigit():
        count = count + 1
        
        
print(count) #2




#mikham yek listi az usernames daram
#k mikham bbinm kolan yeki hast --> ba a shoro shode esmesh
#mikham bdonm chandomie
#chandomin farde liste

usernames=['vahid','hamid','ali','reza']


for user in usernames:
    if user[0]=='a':#access
        print(usernames.index(user)+1)
        
        
#ham index ro bedonim ham khode elemento -->

#for user in usernames
        
#0,4 --> 0 1 2 3 
for i in range(0,len(usernames)):
    #i-->0
    #i-->1
    #if user[0]=='a':
    if usernames[i][0]=='a':
        print(i+1)
        
        
        
#for user in usernames 




#-----------------
#pass --> hich estefade ei --->
#continiue
#break


for i in range(0,10):
    pass
    
    
    

#def, fclass , 
#name = 




for i in range(0,10):
    print(i)
    
    
'''
0
1
2
3
...
9

'''



for i in range(0,10):
    if i==3:
        continue 
    
    print(i)
    
        
'''
i=0 ,i==3 false --> print(i) -->print(0) --> 0
i=1 , i==3 false -->print(i) -->print(1)-->1
i=2 , i==3 false -->print(i) -->print(2)-->2
i=3 , i==3 true --> continue -->
i=4 , i==3 false --> print(4)-->4
5
6
7
8
9



0
1
2
4
5
6
7
8
9

exception --> estesna 


zamani ke mikahhi yek akri ro baraye tak take elemntaye tek iterable bokonid
magar kasani (exception) --> if 

len >8
count = 0 
for user in users:
    
    if user[0]=='a':
        continue 
    
    if len(user)>8:
        count = count + 1
    
'''



for i in range(0,10):
    print(i)

'''
0
1
2
3
4
5
6
7
8
9
'''




for i in range(0,10):
    if i ==3:
        break
    
    print(i)



'''
i=0 --->i==3 --> false -->  print(0)-->0
i=1 --->i==3 --> false -->print(1)-->1
i=2 -->i==3 --> false -->print(2)-->2
i=3 -->i==3 --> True --> break  bia biron az halghe



0
1
2


'''





for i in range(0,10):
    print(i)
    
    if i==3:
        continue 
    


'''

0
1
2
3
4
5
6
7
8
9



'''




for i in range(0,10):
    print(i)
    
    if i ==3:
        break


'''
0
1
2
3


'''

for i in range(0,10):
    if i ==3:
        break
    print(i)
'''
0
1
2
'''


'''
zxamani k shoma too yek liste 10000 donale ye ghazie ey
migi b in berese brreak kon 



str method --> break ?? 


alipilehvar

'''
name='alipilehvar'
#for  i in name:
#    if i=='a':
#        print()

for  i in range(0,len(name)):
    if name[i]=='a':
        print(i)
        break
    


'''
3 bar az username password bgirid , 1234 
age doros bod k begid moafagh bood
age nabood dobare azash bgir



for fek kon --> if

password=

if 

'''

#Pass
#harchi k trf delesh khast

password = input('password:')


if password =='1234':
    print('moafagh amiz bood')
else:
    print('ghalate')
    
#1234 -->moafagh
#hrchi dige ---> ghalat


#dobare zat nmigire
   

    
password = input('password:')

if password =='1234':
    print('moafagh amiz bood')
else:
    print('ghalate')
    password = input('password:')
    
    if password =='1234':
        print('moafagh amzi bood')
    else:
        print('ghalat')
        password = input('password:')
        
        if password =='1234':
            print('moafagh amzi bood')
        else:
            print('ghalat bood')
        
        
    
    
    
    
    
#for i in password --> 
#(0,4) ---> 0 1 2 3

#(0,3) -->0 1 2 --> 3 bar

for i in range(0,3):
    password = input('password:')

    if password =='1234':
        print('moafagh amiz bood')
        break
    else:
        print('ghalate')
        
    
#i=0 --> passsword -->
   

#i=1



'''
while -> function ha hast 

jalaseye badi while , function haro mikhonim


Jome 22 aban mah 

20 tasks



'''

    