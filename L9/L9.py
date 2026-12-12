#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Dec 11 10:25:52 2026

@author: apm




L9

"""


'''
Python fundemental -->
    1-python built in function
    2- Keywords (conditional, loops)
    3- Variables (numbers,string, iterabkles(list,tuple,set,dictionary))
    
    
Function

---> Input1,2,3, --> BOX --> output1,2,3

structure--->

step1 - define
*args   namahdood vorodi -> tuple
**kwarg --> namahdood kilidvazhe --> dictionary
def name(input:type_hint , *,/,inpout2:default):
    """
    docstring --> tozihe tab evavorodi va khoroji ro bedid
    """
    body --> LOCAL bood yani zarfe movaghat
    print(....)
    return outpu1,output2,....




step2 - Call (use)
zarf = name(...)



-----------------
Hamishe 3 raveshe code zani darim

1- Script --> .py minevisim az bala ta paein run mikonim -->
automation , yek script , scrap konid , 


2- Function-based --> app besazid ,,...

Package -->


3-Object Oriented Programming (OOP)



----------------- Packages -->
yani yek folder ke dakhelesh koli file .py (module)

yek --> app mokhahid khodeton besazid --> folder --> package
Ketabkhane ha hast --> ketabkhane -> company organization --> koli
tabe , clas --> .py --> folder --> shoam mitonid az oonha estefade 



package --> main.py ---> import mikonid tavabeye dige ro
tooye file haye dige ya folder haye dige , age bejhahid import konid
az jaei ke fiel e main.py hast address bdid nba az jaei ke khode file hast
---package
-----main.py
-----config.py
------users/
--------------users.py


dakhele users.py --> address ro az main.py bedid 


Tavabe hamashon dakhelesh --> error bezarid --> RAISE estefade konid

main.py ya oon fili k gharare hamish eejra beshe -> try except bezarid
--> errror ro catch kone va break nakone





----------------- Python Packages  (library)-->
--1- Standard python library --> ina rooye computer default hast
        zamani k python ro nasb kardi in ha ham nasb shode and
        
--2-- external python libraries ---> ketabkhone haye khareji -->
    rooye laptob nist --> download, install , import 
    
   
    
   
------Standard python library ---------


1- Math --> riaziat
import math

math.pow()
math.ceil()
math.floor()

math.max()  .min()

math.sin() .cos() .tan() ,......



2- Random ----> 
import random 

random.random()  float beyne 0 ta 1
random.randint(a,b) integer beyne a ta b

random.gauss(m,s)  yek adad dar tozie normal (shans roye m bishtare)
random.uniform(a,b)   yek adade float beyne a ta b (hamshon shansesho)

random.choice()

random.shuffle()



3- datetime  -->

baraye inke now() , future() ---> baraye zamanbandi

zaman --> string save konid ya kar konid 
--> tabdil konim b date ya datetime 
date -> tarikh
datetime --> tarikho zaman 

tavabe --> ezafe konim rooz, dastresi -->

dakhele systeme mohasebatie zamanie appeton 

subscriptiono manage konid


3- time --> 

time.sleep(4)  4 sanie vaysta

scraping --> 


man mikham nazdik b 1000 comen az digicala begiram --> 


standard python library --> request --> browser ro mikone

--> send mikone request az python b website --> code 
--> tooye code --> commento ina begiri 

inkar ghanonie ? --> ghavanine website 
digicala --> migiran migan in kar gheyre ghanonie (Katbi mokatebe )

-> scraping -> oon website 

--> headless --> browser 
--> 

yeki az ghavanin --> rate limit --> misanje chanbar dari request 

5 ta data bekeshe biron eb ndr
1 million dat abekshid --> ip ie shoma moshakhase


ip --> 100 000 product --> 100 000 request

for --> har 0.01 sanei ye request 

digicala --> minute (daghighe 100 bar request )--> bare aval masdod 
bare dovom blcoke ip 


100 request per minute < 

for ... :
    request()
    time.sleep(1)
    

ghavitar shodan --> mifhman yeki dare 2 saat , har yesanie yebar
ytekrar (patterno mifhman)

time.sleep(1)

number = 1 + random.random()  
time.sleep(number)

time.sleep(1.2323)
time.sleep(1.9674)

Machine learning (ML)--> pattterne randometon shenasaei konan

--> website --> Cloudflare 
aksare website ha --> websitesho miaran zire cloudflare

request ----> cloudflare ---> khodetoon



Bazan bazi website ha -> mige man ye raveshi daram azin ravesh azam dat abegir

--> API --> ravesh --> application programming interface ->rabete barnamebnevisi barname

application ha mikhn baham rabet dashte bashan

laptob (ip) ---> server digicala  -->programming 

digicala --> API --> 10 ta daram -> 10 ta masir daram

/all_products
/one_product


app i --> digicala.com/api/all_product --> 


products = request.get('digicala.com/api/all_products')


Openai --> man api midam b modele gpt 4.5 -->mikharish

chat --> az useret too website --> backend 

--> answer = request.get('openai.com/api/sdjsddhsdh' , chat)


Hazine dare --> 



4- Os

'''


#--------OS ---> Operating system --> system amel 

'''
CLI --> command line interface

pwd --> kojaei
cd --> miraftim
ls --> list
mkdir --> directory
touch --> file misakht
vim -->misakht y atghir midad
rm -->
rm -rf --> hazf mikd



in dastorat ro mizdid ? --> miraftid terminal --> app e

az tarighe yek app ---> core windows


az tarigeh python --> core windows 

ketabkhone --> OS  --> tavabe ei dare --> core windows

python --> OS --> shell --> core windows 


too desktoo, list ro begirei\
    
    1-rahe aval --> terminalo baz koni -> cd , ls ..... 

    2-python --> OS --> dariche ei hast b core windows --> cd , ls 
    
    


'''

import os 

#zarf 

print( os.getcwd() ) #/Users/apm

#hast ro neshin mide --> jkaei ke
#run mishe script ro neshon mide

'''
zarf = os.getcwd()

if zarf =='/Users/apm':
    save kon 
else:
    
    


'''


#----cd-----
#USERS/APM/Desktop

os.chdir('/Users/apm/Desktop')

#--kojam??
os.getcwd() #Out[8]: '/Users/apm/Desktop'


#users/apm/desktop/project1

#os.chdir('users/apm/desktop/project1')



#--------ls----------

#Liste tamame chizaro bbinam

zarf = os.listdir()

print(type(zarf)) #<class 'list'>

print(zarf)

'''
['Screen Recording 1405-09-13 at 16.43.26.mov', 
 'MASTER THESIS', 
 '~$amwork2_final.docx']

'''


#-----mkdir-----

os.mkdir('Data/')


'''
vaghty be entehaye porozhaton miresid 
scrape --> kole digikala --> kole commenta daram
--> excell --> zakhire konm 

os.chdir('Users/apm/desktop')

os.mkdir('Data/')

os.chdir('Users/apm/desktop/Data')

save()


'''


#alan kojam?

os.getcwd() #Out[13]: '/Users/apm/Desktop'

os.path.exists('Data/') #Out[14]: True

#-----mkdir--------
#ghabl az rftn


if os.path.exists('Data/'):
    os.chdir('Data')
else:
    os.mkdir('Data/')
    


#------------------
#AYA FILE E YA DIRECTORY(flder)

#/data  

#-->true false 

os.path.isfile('main.py')

os.path.isdir('/Data')

#external library --> 



#-----variable--------

base_path = '/Users/apm/'
data_path = 'Data/'
#base_path+data_path

os.path.join(base_path, data_path) #Out[15]: '/Users/apm/Data/'



#-------rename---------

os.rename('old.txt','new.txt')

os.remove('Data')
#PermissionError: [Errno 1] Operation not permitted: 'Data'




#------------------
'''
code mzianid --> credential --> mahramane
--> ramz darid


telegram_token = id732723jsdksdh7832sdhshz
openai_api_key = dlxhxzckhjcjzxljxljzxl



zakhire mikoni ?--> tamame code --> github
github private e -->khode mibini 





--? file i misazi --> .env -->.txt hast
dide nemishe



telegram_token = id732723jsdksdh7832sdhshz
openai_api_key = dlxhxzckhjcjzxljxljzxl


.gitignore -->  aghaye git , ignoe kon --> chizhaei k
dakhele in file minevisim



servere khodet --> dasti .env  misazi

git pull origin --> porozhat - .env 



.env 

codet



'''
#---------
#telegram_token = 'id732723jsdksdh7832sdhshz'
#openai_api_key = 'dlxhxzckhjcjzxljxljzxl'
import os 
#dar jaei k hast .env ro baz mikone -->
telegram_token= os.getenv('telegram_token')
openai_api_key=os.getenv('openai_api_key')

import request 
request.get(openai_api_key)



#----.env
#linux e server -- .env ro 8 laye mohafezat dare
#codat 2,3 laye -- 


#170,180 credential 
#.env --> lo raft ? 
#--> token expired --> revoke konid

'''
#import dotenv 
#import loaddotenv

'''


'''
--------github----
L9_ADVANCE_TOPIC

subprocess 
sys 
argparse

....


python main.py 


python digikala.py 


gahan --> comment bekhone
gahan bere commentojavabe foroshande bekhonan

ye dastor az buron .py betonam control jkonam
khode code ro taghir bdm??

python digikala.py --comment-only

python digikala.py --comment-response



input(.....)


answer = input('aya comment only ya comment respone?')

python digikala.py 


javab midi


if ....



python digikala.py --comment-only
python digikala.py --comment-response

Automation
'''



#---------------------
'''
External Libraries --->

400 000 7,8 sal pish ketabkhone

ketabkhone --> field haye khodeshon

hack, amniat --->  ketabkhone haye khdoesho dre

website , backedn --> django, fastapi , flask
database --> sql-python-connector , sqlalchemy , albemic
mathematic and algebra --> numpy , scipy , sympy
data analysis --> pandas (kar ba excell), matplotlib (rasm)
machine learning --> sklearn (scikit-learn)
deep learning (AI)-> tensorflow , pytorch ,...



koli ketabkhoneye mojaza dar har fieldi
quantum, mohandesi 
nevisandegi , 
bazargani 
modiriat ....


besorate default roo laptobeton nist --> 
download , 



--> yek abzar hast --> pip --> ejaze mide -->
download koni --> ketabkhone haye external



numpy ---> nmber python 
1999 , numpy 2002 --> chghdr ghadimie ?

list --> [dwds,sdds,sdsds,element]
--> list do ta moshkel 
    1--> python neveshte --> c++ cond tar
    2---> liste 1 bodi 
    
        #[[10,20,30 ] , [40,50,60]]


numpy --> man miam rooye zaban c++ baraton
--> yechiz mese list misazam
    approx x60 barabar sari tare --> mohasebat 
    dobodi , se bodi ,... 
    -> array --> آرایه 
    

numpy ro biarim 


google --> pip numpy 


pip felan --> websitesho miare

pypi.org


rftam samte chap bala --> pip install numpy
gpt ask konid *

koja? --> terminal(cmd/powershell)

agar too root bezanid --> vase kole laptob nasb mishe
environmentetoon --> bznid 

anaconda -->2 mohit sakhtid?

mohite porozhe msiazid --> varede porozhe beshid
pythonesh, ketabkhone ha 

numpy 2.5.5

bluenest --> numpy 2.5.5
plutus ---> numpy 2.5.5

astra --> dosal --> 2.8.


-->jalase aval --> mohit bayad besazim

anaconda --> 
terminal -> mohit besazid --> cli 
#python -m venv mohit 
#mohit/bin/source activate 



anaconda --> DL --> esme mohitame

------
terminal ->

python -m venv environ 


/environ

source /environ/bin/activate  (conda activate ) 



pip insytal .....



az dafe badi -> VS Code -> run bzni 

terminale paein --> 
source /environ/bin/activate 








(base) apm@APMs-MacBook-Pro Python140507-Py08 % conda activate DL
(DL) apm@APMs-MacBook-Pro Python140507-Py08 % conda deactivate
(base) apm@APMs-MacBook-Pro Python140507-Py08 % conda activate DL
(DL) apm@APMs-MacBook-Pro Python140507-Py08 % pip install numpy 
Requirement already satisfied: numpy in /Users/apm/anaconda3/envs/DL/lib/python3.10/site-packages (1.26.4)

[notice] A new release of pip is available: 26.3 -> 26.3.1
[notice] To update, run: pip install --upgrade pip



dafe badi --> python baz krdi --> bayad
spydere --> toye mohiti k numpy dare





'''


a=[10,20,30,40,50]
print(type(a)) #list
a[0] #...


import numpy #import numpy motmaen shodam




import numpy as np 

b = np.array([10,20,30,40])
print(type(b)) #<class 'numpy.ndarray'>
print(b) #[10 20 30 40]
b[0] #Out[21]: 10
b[1] #Out[22]: 20


c = np.array([[10,20,30],[40,50,60]])

d= [[10,20,30],[40,50,60]]



#----> lit --> list fucntions -->
#.append() ....


#c.

#min , max , mean , mode , statistic



#GPT --> gpt yek moshkeli -->
#chiaro kamel poshesh bde
#ta koja pish bere

#20 jalase ya dbde --> 4000 tabe --> 200 be dadet

#200 yad --> simple 



'''
external -->
Kheyr niazi nist


magar inke directionet moshakhas beshe

ravesh --> hamin raveshi hast k khedmateton gfotm


1--> khode website (getting started)
2--> GPT kenaret hamrash 
3--> Video youtube 
4--> Ketab (Book) --> varede ketabesh mishid




Deep learning -->
numpy , pandas , matplotlib 
sklearn
pytorch  [tensorflow]
huggingface (transformer)



website (backend) --> framework
1--> Django --> ghadmie, baraye 200,300 user , asoon tarine
2--> FastApi --> jadid --> 10 000 handkle --> yadgirish kh kh sakhte


'''



#============================
#============================
#============================
#============================
'''
OS --> 
folder file ,.......


file ??? 


file ?? ---> exten

.txt 
.xlsx .csv
.doc .docx .docs 



.jpeg .jpg .png .gif 

.mov .mp4 



negaheshon koni , taghireshon bdi

tabe ei bename open() --> karaye basic mikone

ketabkhone ha --> open() --> tavabei mizrn k kare toro rahat tar

open() --> .txt 

ketabkhone --> open() 

open -> excel, csv , image , video estefade nmikone mostaghim
.txt 




(DL) apm@APMs-MacBook-Pro desktop % pwd
/Users/apm/desktop
(DL) apm@APMs-MacBook-Pro desktop % mkdir test
(DL) apm@APMs-MacBook-Pro desktop % cd test
(DL) apm@APMs-MacBook-Pro test % pwd
/Users/apm/desktop/test
(DL) apm@APMs-MacBook-Pro test % touch users.txt
(DL) apm@APMs-MacBook-Pro test % vim users.txt
(DL) apm@APMs-MacBook-Pro test % cat users.txt
ali
vahid
hamid
reza



foldere test sakhtam toosh users.txt esme user ha hast

--> mikhahim in file ro bekhonim

mohem nis k koja hastam 


'''
#open(path,operation)

#path --> /User

#masir --> /Users/apm/desktop/test

#esme fil ba extension

#/Users/apm/desktop/test/users.txt
'''
r--> read
w --> write
x --> write *
a --> append
+ --> read and write
'''
f = open('/Users/apm/desktop/test/users.txt','r')

print(type(f)) #<class '_io.TextIOWrapper'>

#too delesh yekseri tabe dare --> karaei

f.read()
#Out[27]: 'ali\nvahid\nhamid\nreza\n\n'

#\n?? --> in hamon entere 

#mohatvaye Kham ro mide behemoon

f.read(10) #'' cursor

f.close()




f = open('/Users/apm/desktop/test/users.txt','r')
f.read(3) #Out[31]: 'ali'

f.read() #Out[32]: '\nvahid\nhamid\nreza\n\n'
f.close()



#f.read()-->kolesho
#f.read(char) --> charactere 

f = open('/Users/apm/desktop/test/users.txt','r')
f.readline() #Out[34]: 'ali\n'
f.readline() #Out[35]: 'vahid\n'
f.close()

f = open('/Users/apm/desktop/test/users.txt','r')
f.readline(2) #Out[37]: 'al'
#chaarcter



f = open('/Users/apm/desktop/test/users.txt','r')
f.readlines()
#Out[38]: ['ali\n', 'vahid\n', 'hamid\n', 'reza\n', '\n']

f.close()



f = open('/Users/apm/desktop/test/users.txt','r')
zarf = f.readlines()
print(zarf)

zarf[0:3]

f.close()


#f = open('/Users/apm/desktop/test/users.txt','r')
#f.readlines(3) #Out[43]: ['ali\n']



#----file = open()   f.close() --> sakhte vaghean

#keyword --> with 


with open('/Users/apm/desktop/test/users.txt','r') as file:
    zarf = file.read()
    print(zarf)
    
'''
ali
vahid
hamid
reza
'''

with open('/Users/apm/desktop/test/users.txt','r') as file:
    zarf = file.readline()
    print(zarf)

'''
ali
'''
    
with open('/Users/apm/desktop/test/users.txt','r') as file:
    zarf = file.readlines()
    print(zarf)
  
'''
['ali\n', 'vahid\n', 'hamid\n', 'reza\n', '\n']
'''


with open('/Users/apm/desktop/test/users.txt','r') as file:
    lines = file.readlines()
    a_count = 0 
    for line in lines:
        if 'a' in line:
            a_count = a_count + 1
            
    print(a_count)
            
   
#4


'''
['ali\n', 'vahid\n', 'hamid\n', 'reza\n', '\n']
'''  
with open('/Users/apm/desktop/test/users.txt','r') as file:
    lines = file.readlines()
    clean_lines = []
    for line in lines:
        if '\n' in line:
            if line=='\n' or line=='\n\n':
                continue 
            
            clean_lines.append(line[0:-1])
            
        else:
            clean_lines.append(line)
    
    print(clean_lines)
            
        
 
'''
['ali', 'vahid', 'hamid', 'reza']
'''


def cleaning(lines):
    clean_lines = []
    for line in lines:
        if '\n' in line:
            if line=='\n' or line=='\n\n':
                continue 
            
            clean_lines.append(line[0:-1])
            
        else:
            clean_lines.append(line)
    return clean_lines
    



with open('/Users/apm/desktop/test/users.txt','r') as file:
    lines = file.readlines()
    print(cleaning(lines))
    
      

#-----------------write
with open('/Users/apm/desktop/test/users.txt','w') as file:
    file.write('salam')

#kole file ro pak mikone va rosh salam minevise


with open('/Users/apm/desktop/test/users.txt','a') as file:
    file.write('khoobi')

 
#salamkhobi




#---------

with open('/Users/apm/desktop/test/users.txt','w') as file:
    file.write('salam')
    

with open('/Users/apm/desktop/test/users.txt','a') as file:
    file.write('\n khoobi')
    
  
with open('/Users/apm/desktop/test/users.txt','r') as file:
    print(file.read())
    

'''
salam
 khoobi
'''
 









#---------

#w --> miad age fiel bashe --> roosh minevise 


#gahan --> age vojod dasht pakesh nakon\
#fght dar soorati benesvi --> vojod ndre


with open('/Users/apm/desktop/test/users.txt','x') as file:
    file.write('fdfsfdfx')
'''
FileExistsError: [Errno 17] File exists: '/Users/apm/desktop/test/users.txt'
'''



#age vojod nadash --> w , x --> misaze o minevise
#age vojod dasht --> w pakeh mikone minvise, x error mide

#x --> write ba ehtiat


import os


if not os.path.exist('/Users/apm/desktop/test/users.txt'):
    with open('/Users/apm/desktop/test/users.txt','w') as file:
        file.write('fdfsfdfx')




#exception haye mortabet ba filke
try:
    with open('/Users/apm/desktop/test/users.txt','r') as file:
        file.write('fdfsfdfx')
except Exception as e:
    print(e)
    


#aval error hay episubini 

try:
    with open('/Users/apm/desktop/test/users.txt','r') as file:
        file.write('fdfsfdfx')
        
except FileExistsError:
    print('file vojod darad?')
    
except FileNotFoundError:
    print('File vojod nadaad')
except PermissionError:
    print('ejaze dastresi nadari')
    
except Exception as e:
    print(e)
    
    
    

    


#---------FARSI------------

#write
with open('/Users/apm/desktop/test/users.txt','w',encoding= 'utf-8') as file:
    file.write('سلام')
    
    
#read
with open('/Users/apm/desktop/test/users.txt','r',encoding= 'utf-8') as file:
    print(file.read())







'''
open() ---> .txt mikhonid

csv ,json --> l9_advance_topoic
dakheli --> 
import csv
import json



dakhele deleshon --> open()



pandas --> excell --> open()

'''

import pandas as pd 
zarf = pd.read_excel('/Users/apm/desktop/test/users.xlsx')
#dataframe 

pd.read_csv()

pd.read_json()

pd.read_html()



#opencv2
'''
CV -> resume --> 

opencv --> computer vision 

open source computer viion --> 

opencv --> karhaye 




'''




    