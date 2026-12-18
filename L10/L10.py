"""
In The Name of GOD

Created on Fri Dec 18 10:18:07 2026

@author: Ali Pilehvar Meibody

L10
"""


'''

Fundemental Python ---> 


Machine <------python---->Human

1-Python built in functions 
    print() input() ....
    file managemnt --> open() 
    
2-Keywords
    Conditional (if, if else, elif)
    Loops (for , while)
    functions (def)
    raise --> har tabe bayad raise kone erroresho (exception)
    dar main.py ya asli ya operational -- try except migozarim
    

3-variables -
    Numebrs (int,float,complex) algebric operation,comaprisonal
    Boolean (True,False)
    String
    Iterables 
        list  ordered,chanagble, allow duplocated
        tuple
        set
        dictionary
        



Python packages --> chegone mitonim Import konim
tavabe ro az jahaye digar


Python Libraries
    1-standard library --> math, random, time, datetime, os , csv,json , path ,argparse , subprocess
    
    2- External lirbary --> pip
        mohasebat --> numpy,scipy , sympy
        kar ba data --> pandas
        visualization --> matplotlib,searborn
        backend ---> django, fastapi
        machine learning --> sklearn (scikit-learn)
        deep learning --> tensorflow , pytorch
        ........ bish az million ha ketabkhane
        

Advanced Python ------ L10 ---> object oriented programming (OOP)


L11 - 13 --> database (SQL , Python SQL ) , Tarahie narm afzar (web app) --> Memarie microservices (fastapi,django)




L10 --------------------------------
ma b se ravshe koli kole pythono code mzinim

1- Monolotic --> yekparche --> .py mirizim --> python main.py
mese masaele L9 --> shoma yek python file benevisid ke dakhelesh
vaghty ruin mishe --> esme porozhe ro begire --Z> 3 ta folder besaze

ino shoma mishinid az bala ta apein 20 khat minevsiid --> tanzim.py
harmoghe karesh darid --> python tanzim.py -_> run mikone
az bala be paein --> input mgiire, ejra mikone --> payan mirese

inaro hata badan mitonid ch mac , windows --> .exe 
roosh click konid --> python tanzim.py script autmation hast
automation --> scripti


2- Function based --> chnadin tavabe darid , to har file koli tabe mizarid
users/
    mortabet b user
m,anagement/

hame ro improt mikonid --> main.py --> web app , narm afzar 

    main.py appeto mire roo run --> listen mikone , gosh mide ke
    front cxhe tabe ei ro mikhad
    
    front mifreste /sign-up --->  bad main.py --> az fodlere users
    az file sign_login.py --> funciton sign_up seda mizane kar anajm mishe
    khorohji ro main.py --> frontend 
    
    FRONTEND ----> BACKEND   (main.py --> function) ---> FRONTEND
    
    
3- Object oriented programming (OOP)
class va object --> chi hast

ama baraye fahmidane ahamiatesh


C --> GAHDIM BODE
C++ --> bebinid C yek moshkjeli dasht --> az class support nmikrd
badan omadan goftn bia ino dar yek zabane digar --> goftn C++ biarim
dakhelesh syntax , optimize ,..... --> dalile aslish in boode

ahamiat darre ->class object

Python --> az ebtda --> az class object poshtibani mikone



class ch niazi ro poshesh mdie , ch kari dare , chi dare ke ma
inghdr baramon moheme


dar aksare kar haton , web app ch harchizi --> 100 ta moshtari tarafid
100 ta karmande bank , 100 ta ozve yek ketabkhonan ,
100 ta mahsoolan --> tarif konim 



customer --> full name , phone ,code meli , address ,...(meta data)


10 ta moshtari besazam 


'''



customer1_full_name = 'ali'
customer1_phone = '091...'
custoemr1_code_meli = '044...'
customer1_address = 'iran ,....'
customer1_balance = 10000



customer2_full_name = 'ali'
customer2_phone = '091...'
custoemr2_code_meli = '044...'
customer2_address = 'iran ,....'
customer2_balance = 20000



#10 moshatri --> chan khat benvisim -> 50 khat 
#50 variable ---> 

#yad grfte bodim --> dictionary --> infromation

customer1 = {'name':'ali','phone' :'091','code meli':'0..','address':'iran ...' , 'balance':1000}

customer2 = {'name':'vahid','phone' :'091','code meli':'0..','address':'iran...', 'balance':2000}

customer3 = {'name':'vahid','phone' :'091','code meli':'0..','address':'iran...', 'balance':3000}


#10 ta 
#moshtari haye bank hastan --> yek tabe benvism , 


def bardasht(balance, amount):
    '''
    this function for withdrawl 
    
    balance : current balance (mojoodi)
    amount : the amount you want to withdra
    
    '''
    if isinstance(balance, float) and isinstance(amount,float):
        
        if amount<0:
            raise ValueError('amoutn can not be negative')
        if balance<0:
            raise ValueError('amoutn can not be negative')
        
        if balance < amount:
            raise ValueError('Mojoodi kafi nemibashad')
            
        
        balance = balance - amount 
        return balance
    
    else:
        raise TypeError('Insert float nujmbers')




customer1['balance'] = bardasht(balance = customer1['balance'],amount = 5000)


#bardasht , variz , jabejhaei , .......



'''
agha mage man (10)  100 ta , 1000 ta customer nadaram
yeseri vizhegi daran, yeseri tabe ham gharar hast estefade kjonan

hame ina yek 'chiz' nistand --> yek 'chiz' tarif konm 
ke tamame in karharo anjam bde




CLASS ---> 
    variable dare (attributes)
    function dare (methods)
    
    
    
class --> tarif mikoni --> Jens mimone, type mimone , No , goone

Object -> azin class harchzi besazi --> object sakhti shey sakhti




mage hame ina --> bank_customer nistan --> 
class besazam benaame bank_customer --> ke yechize kolie


har customer --> yek shey ei az in bank_customer beshan 




sakhtare class -->
yek tabe --> hatmanie --> ejbarie--> def __init__


class name:
    def __init__()
    
    
    
'''
#1--> esme class --> esme tabe, esme variable ghavanino dare
#() nadare --> : 
    
#def felan()

'''
class bank_customer:
    a=10
    b=20
    def felan():
        pass


class havie variable va functions

variable  inside class --> attributes
function insiude class --> methods
'''

#yek tabe ejbarie baraye sakhte --> class
#--> __init__() --> init --> initial --> shoro sazi , . ebteda, . 

class bank_customer:
    #che moishakahsati
    def __init__(self,name,phone,national_id ,address):
        pass
    



#mese tabe vaghty ejra mikonid --> sakhtaresh hefz mishe dar python
#chizi nemisaze



#Yek class bename bank_customer


#hala man harchi khastam mitonm moshtari besazam -->
#az class -> object misazan 


#customer1 = {}


#customer1={'name':'ali',.....}
#customer1['name']
#customer1['phone']


customer1 = bank_customer(name='ali', phone='0919', national_id='044...', address='iran')

#customer1 --> variable (moteghayer)

print(type(customer1))

#<class '__main__.bank_customer'>




class bank_customer:
    #chizhaei dakhele tabeye intiial shoma tarif mikonid
    #yani vaghty kasi khast , yek 'chiz' besaze az classeton
    #niaz hast che information etelaati bede
    def __init__(self,name,phone,national_id ,address):
        pass
    
    
    
    
class product:
    def __init__(self,name,brand,price,discount =0):
        pass
    
#obj1 = bank_customer()
#product = Product()#esm brand , price, barcode ,.....

#__init__()


#------selfe chie -----------------
class bank_customer:
    #chizhaei dakhele tabeye intiial shoma tarif mikonid
    #yani vaghty kasi khast , yek 'chiz' besaze az classeton
    #niaz hast che information etelaati bede
    def __init__(self,name,phone,national_id ,address):
        self.name = name
        self.phone = phone 
        self.national_id = national_id
        self.address= address 
        
        
        
#yek shey ya object besazam
#cust1['name] -->dictionary


cust1 = bank_customer('ali','091','044','iran,...')

print(type(cust1)) #<class '__main__.bank_customer'>

cust1.name #Out[9]: 'ali'
cust1.phone #Out[10]: '091' 
cust1.national_id #Out[11]: '044'
cust1.address #Out[12]: 'iran,...'


cust1.name = 'vahid'

print(cust1.name) #vahid


#hamechi ta alan shabihe --> dictionary 



class bank_customer:
    #  yani chizi ke vaghty object misazi
    #har esmi inja tarif konam , zamane ssakhte obejct azam mikhad
    #name ,phjone, national 
    
    def __init__(self,name,phone,national_id ,address):
        #too self mikahm berizam too ghafase
        #Mitonm esme ghafasamo harchi bekham bzaram
        
        #name i k az taraf gerefti --> self too ghafase esm
        self.esm = name
        self.telephon = phone 
        self.code_meli = national_id
        self.adres= address 
        
    
cust1 = bank_customer(name = 'ali',phone='091',national_id='044',address= 'iran,...')


cust1.name #AttributeError: 'bank_customer' object has no attribute 'name'

cust1.esm #Out[19]: 'ali'
    

#--------------------------
#--------------------------
#--------------------------

class bank_customer:
    #chizhaei dakhele tabeye intiial shoma tarif mikonid
    #yani vaghty kasi khast , yek 'chiz' besaze az classeton
    #niaz hast che information etelaati bede
    def __init__(self,name,phone,national_id ,address):
        self.name = name
        self.phone = phone 
        self.national_id = national_id
        self.address= address 
        self.balance = 0
        #tarif koni
      
        
     
cust1 = bank_customer(name = 'ali',phone='091',national_id='044',address= 'iran,...')
    
  
cust1.name  #Out[22]: 'ali'

cust1.balance #Out[23]: 0


#---attributes ro yad gereftim ----------

#class ---> 1-variabels (attributes) 2-fucntions (methods)



class bank_customer:
    #ejbarie
    #zmani yek object mnisazid --> __init__ seda zadid
    #__initial
    def __init__(self,name,phone,national_id ,address):
        self.name = name
        self.phone = phone 
        self.national_id = national_id
        self.address= address 
        self.balance = 0
        #tarif koni
        
    #optional --> besazi 
    #hame tavabe --> to deleshon chi bashe -> self
    #bale -->
    #cust1.welcome() vorodi ndre, self --> ejbarie
    def welcome(self):
        print('be bank khosh amadid')





cust1 = bank_customer(name = 'ali',phone='091',national_id='044',address= 'iran,...')

cust1.welcome() #be bank khosh omadid
    

    




#----

cust1 = bank_customer(name = 'ali',phone='091',national_id='044',address= 'iran,...')
cust1.name #Out[26]: 'ali'

#cust1.welcome
cust1.welcome()

#be bank khosh amadid




cust2 = bank_customer(name = 'vahud',phone='091',national_id='044',address= 'iran,...')

cust2.name #Out[28]: 'vahud'
cust1.welcome() 
#be bank khosh amadid




#----------------------

class bank_customer:

    def __init__(self,name,phone,national_id ,address):
        self.name = name
        self.phone = phone 
        self.national_id = national_id
        self.address= address 
        self.balance = 0
        
        #dalile self dahstane har tabe --> har tabe be mohtaviate dakgele
        #attribue haye self dastresi dahste bashan
    def welcome(self):
        #self.name
        print(self.name,'be bank khosh amadid')


cust1 = bank_customer(name = 'ali',phone='091',national_id='044',address= 'iran,...')

cust1.welcome()
#ali be bank khosh amadid



cust2 = bank_customer(name = 'vahud',phone='091',national_id='044',address= 'iran,...')
cust2.welcome() #vahud be bank khosh amadid



#--------
class bank_customer:

    def __init__(self,name,phone,national_id ,address):
        self.name = name
        self.phone = phone 
        self.national_id = national_id
        self.address= address 
        self.balance = 0
        
        #dalile self dahstane har tabe --> har tabe be mohtaviate dakgele
        #attribue haye self dastresi dahste bashan
    def welcome(self):
        #self.name
        print(self.name,'be bank khosh amadid')
        
        
    #cust1.show_balance()

    def show_balance(self):
        print('mojodie shoma :',self.balance)




cust1 = bank_customer(name = 'ali',phone='091',national_id='044',address= 'iran,...')

cust1.show_balance()
#mojodie shoma : 0





class bank_customer:

    def __init__(self,name,phone,national_id ,address):
        self.name = name
        self.phone = phone 
        self.national_id = national_id
        self.address= address 
        self.balance = 0
        
        #dalile self dahstane har tabe --> har tabe be mohtaviate dakgele
        #attribue haye self dastresi dahste bashan
    def welcome(self):
        #self.name
        print(self.name,'be bank khosh amadid')
        
        
    #cust1.show_balance()

    def show_balance(self):
        print('mojodie shoma :',self.balance)

    #zarf = cust1.show_balance()
    def get_balance(self):
        #sharti inja bezarid
        return self.balance

cust1 = bank_customer(name = 'ali',phone='091',national_id='044',address= 'iran,...')


zarf  = cust1.get_balance()

zarf = cust1.balance




class bank_customer:

    def __init__(self,name,phone,national_id ,address):
        self.name = name
        self.phone = phone 
        self.national_id = national_id
        self.address= address 
        self.balance = 0
        
        #dalile self dahstane har tabe --> har tabe be mohtaviate dakgele
        #attribue haye self dastresi dahste bashan
    def welcome(self):
        #self.name
        print(self.name,'be bank khosh amadid')
        
        
    #cust1.show_balance()

    def show_balance(self):
        print('mojodie shoma :',self.balance)

    #zarf = cust1.show_balance()
    def get_balance(self):
        #sharti inja bezarid
        return self.balance
    
    
    #cust1.deposit(10000)    
    def deposit(self,amount):
        self.balance = self.balance  + amount 
        #return 
        print('varize shoma ba mablaghe',amount ,'anjam shod')
        print('mojodie felie shoma:',self.balance)
        
        
        
        
cust1 = bank_customer(name = 'ali',phone='091',national_id='044',address= 'iran,...')
cust1.show_balance() #mojodie shoma : 0
cust1.deposit(10000)
'''
varize shoma ba mablaghe 10000 anjam shod
mojodie felie shoma: 10000
'''
cust1.show_balance() #mojodie shoma : 10000

cust1.deposit(20000)
'''
varize shoma ba mablaghe 20000 anjam shod
mojodie felie shoma: 30000
'''

cust1.show_balance() #mojodie shoma : 30000
cust1.balance  #Out[44]: 30000

cust1.name #Out[45]: 'ali'

cust1.welcome() #ali be bank khosh amadid



cust2 = bank_customer(name = 'reza',phone='091',national_id='044',address= 'iran,...')
cust2.deposit(40000)
cust2.show_balance()
'''
varize shoma ba mablaghe 40000 anjam shod
mojodie felie shoma: 40000
mojodie shoma : 40000
'''




class bank_customer:

    def __init__(self,name,phone,national_id ,address):
        self.name = name
        self.phone = phone 
        self.national_id = national_id
        self.address= address 
        self.balance = 0
        
        #dalile self dahstane har tabe --> har tabe be mohtaviate dakgele
        #attribue haye self dastresi dahste bashan
    def welcome(self):
        #self.name
        print(self.name,'be bank khosh amadid')
        
        
    #cust1.show_balance()

    def show_balance(self):
        print('mojodie shoma :',self.balance)

    #zarf = cust1.show_balance()
    def get_balance(self):
        #sharti inja bezarid
        return self.balance
    
    
    #cust1.deposit(10000)    
    def deposit(self,amount):
        self.balance = self.balance  + amount 
        #return 
        print('varize shoma ba mablaghe',amount ,'anjam shod')
        print('mojodie felie shoma:',self.balance)
        
      
    #cust1.withdraw(1000)
    def withdraw(self,amount):
        self.balance = self.balance - amount
        print('bardashte shoma ba mablaghe',amount ,'anjam shod')
        print('mojodie felie shoma:',self.balance)
        


cust2 = bank_customer(name = 'reza',phone='091',national_id='044',address= 'iran,...')

cust2.deposit(10000)

'''
varize shoma ba mablaghe 10000 anjam shod
mojodie felie shoma: 10000
'''


cust2.show_balance()
#mojodie shoma : 10000


cust2.withdraw(5000)
'''
bardashte shoma ba mablaghe 5000 anjam shod
mojodie felie shoma: 5000
'''

cust2.withdraw(20000)
'''
bardashte shoma ba mablaghe 20000 anjam shod
mojodie felie shoma: -15000
'''




class bank_customer:

    def __init__(self,name,phone,national_id ,address):
        self.name = name
        self.phone = phone 
        self.national_id = national_id
        self.address= address 
        self.balance = 0
        
        
        #dalile self dahstane har tabe --> har tabe be mohtaviate dakgele
        #attribue haye self dastresi dahste bashan
    def welcome(self):
        #self.name
        print(self.name,'be bank khosh amadid')
        
        
    #cust1.show_balance()

    def show_balance(self):
        print('mojodie shoma :',self.balance)

    #zarf = cust1.show_balance()
    def get_balance(self):
        #sharti inja bezarid
        return self.balance
    
    
    #cust1.deposit(10000)    
    def deposit(self,amount):
        if amount<0:
            raise ValueError('negative amount not acceptable')
        self.balance = self.balance  + amount 
        #return 
        print('varize shoma ba mablaghe',amount ,'anjam shod')
        print('mojodie felie shoma:',self.balance)
        
      
    #cust1.withdraw(1000)
    def withdraw(self,amount):
        if amount<0:
            raise ValueError('negative amount not acceptable')
            
        if amount>=self.balance :
            raise ValueError('Mojodi kafi nemibashad')
        
        self.balance = self.balance - amount
        print('bardashte shoma ba mablaghe',amount ,'anjam shod')
        print('mojodie felie shoma:',self.balance)
        



#----takmil tarin-----

class bank_customer:

    def __init__(self,name,phone,national_id ,address):
        self.name = name
        self.phone = phone 
        self.national_id = national_id
        self.address= address 
        self.balance = 50000
        
        
        #-------------------
        
        #karmozde didane mojodi
        self.show_balance_fee = 3000
        
        #karmozde variz
        self.deposit_fee= 3000
        
        #karmozde bardahst
        self.withdraw_percentage_fee=1 #1%
        
        #hadeaghal mojodi
        self.minimum_balance = 50000
        
        #hadeaksar variz
        self.maximum_deposit = 2000000
        
        
        #hadeaksar bardasht
        self.maximum_withdraw = 1000000
        


        
        #dalile self dahstane har tabe --> har tabe be mohtaviate dakgele
        #attribue haye self dastresi dahste bashan
    def welcome(self):
        #self.name
        print(self.name,'be bank khosh amadid')
        
        
    #_ --> tavabe dakheli 
    def _check_and_reduce_show_balance_fee(self):
        if self.balance - self.show_balance_fee <= self.minimum_balance:
            raise ValueError('mojodie mojodi kafi nist')
        
        #if self.balance < self.show_balance_fee    
        self.balance = self.balance - self.show_balance_fee
        
        
        
    #cust1.show_balance()

    def show_balance(self):
        self._check_and_reduce_show_balance_fee()
        
        print('mojodie shoma :',self.balance)

    #zarf = cust1.show_balance()
    def get_balance(self):
        self._check_and_reduce_show_balance_fee()
        
        #sharti inja bezarid
        return self.balance
    
    
    
    
    
    #cust1.deposit(10000)    
    def deposit(self,amount):
        if amount<0:
            raise ValueError('negative amount not acceptable')
            
        #if self.balance + amount - self.deposit_fee < self.minimum_balance:
        if amount < self.deposit_fee : 
            raise ValueError('meghdar varizi az hade lazem kamtar mibashad')
        
        if amount > self.maximum_deposit:
            raise ValueError('nemishavad')
            

        self.balance = self.balance  + amount  - self.deposit_fee
        #return 
        print('varize shoma ba mablaghe',amount ,'anjam shod')
        print('mojodie felie shoma:',self.balance)
        
      
        
      
    #cust1.withdraw(1000)
    def withdraw(self,amount):
        if amount<0:
            raise ValueError('negative amount not acceptable')
            
        if amount>=self.balance :
            raise ValueError('Mojodi kafi nemibashad')
        
        if self.balance - amount - (self.withdraw_percentage_fee/100)*amount <= self.minimum_balance:
            raise ValueError('mojodi kafi nemibashad')
        
        if amount>self.maximum_withdraw:
            raise ValueError('shoma hade bardasht ra rad karde eid')
            

        self.balance = self.balance - amount  - (self.withdraw_percentage_fee/100) *amount
        print('bardashte shoma ba mablaghe',amount ,'anjam shod')
        print('mojodie felie shoma:',self.balance)
        
        



#------------------------------------------
#------------------------------------------
#------------------------------------------


class bank_customer:

    def __init__(self,name,phone,national_id ,address):
        self.name = name
        self.phone = phone 
        self.national_id = national_id
        self.address= address 
        self.balance = 50000
        
        
        #-------------------
        
        #karmozde didane mojodi
        self.show_balance_fee = 3000
        
        #karmozde variz
        self.deposit_fee= 3000
        
        #karmozde bardahst
        self.withdraw_percentage_fee=1 #1%
        
        #hadeaghal mojodi
        self.minimum_balance = 50000
        
        #hadeaksar variz
        self.maximum_deposit = 2000000
        
        
        #hadeaksar bardasht
        self.maximum_withdraw = 1000000
        


        
        #dalile self dahstane har tabe --> har tabe be mohtaviate dakgele
        #attribue haye self dastresi dahste bashan
    def welcome(self):
        #self.name
        print(self.name,'be bank khosh amadid')
        
        
    #_ --> tavabe dakheli 
    def _check_and_reduce_show_balance_fee(self):
        if self.balance - self.show_balance_fee <= self.minimum_balance:
            raise ValueError('mojodie mojodi kafi nist')
        
        #if self.balance < self.show_balance_fee    
        self.balance = self.balance - self.show_balance_fee
        
        
        
    #cust1.show_balance()

    def show_balance(self):
        self._check_and_reduce_show_balance_fee()
        
        print('mojodie shoma :',self.balance)

    #zarf = cust1.show_balance()
    def get_balance(self):
        self._check_and_reduce_show_balance_fee()
        
        #sharti inja bezarid
        return self.balance
    
    
    
    
    def _check_deposit(self,amount):
        if amount<0:
            raise ValueError('negative amount not acceptable')
            
        #if self.balance + amount - self.deposit_fee < self.minimum_balance:
        if amount < self.deposit_fee : 
            raise ValueError('meghdar varizi az hade lazem kamtar mibashad')
        
        if amount > self.maximum_deposit:
            raise ValueError('nemishavad')
        
        
    #cust1.deposit(10000)    
    def deposit(self,amount):
        self._check_deposit(amount)

        self.balance = self.balance  + amount  - self.deposit_fee
        #return 
        print('varize shoma ba mablaghe',amount ,'anjam shod')
        print('mojodie felie shoma:',self.balance)
        
      
    
    
    def _check_withdraw(self,amount):
        if amount<0:
            raise ValueError('negative amount not acceptable')
            
        if amount>=self.balance :
            raise ValueError('Mojodi kafi nemibashad')
        
        if self.balance - amount - (self.withdraw_percentage_fee/100)*amount <= self.minimum_balance:
            raise ValueError('mojodi kafi nemibashad')
        
        if amount>self.maximum_withdraw:
            raise ValueError('shoma hade bardasht ra rad karde eid')
            
        
      
        
    #cust1.withdraw(1000)
    def withdraw(self,amount):
        self._check_withdraw(amount)
        
        self.balance = self.balance - amount  - (self.withdraw_percentage_fee/100) *amount
        print('bardashte shoma ba mablaghe',amount ,'anjam shod')
        print('mojodie felie shoma:',self.balance)
        
        
        
    
    
cust1= bank_customer('ali','091','044','iran')

print(type(cust1)) #<class '__main__.bank_customer'>

#attributes ----
cust1.name #Out[57]: 'ali'


cust1.show_balance() #ValueError: mojodie mojodi kafi nist

cust1.deposit(10000)

'''
varize shoma ba mablaghe 10000 anjam shod
mojodie felie shoma: 57000

'''

cust1.show_balance() #mojodie shoma : 54000
cust1.show_balance()  #mojodie shoma : 51000
cust1.show_balance() #ValueError: mojodie mojodi kafi nist

cust1.balance #Out[63]: 51000

cust1.deposit(10000)

'''
varize shoma ba mablaghe 10000 anjam shod
mojodie felie shoma: 58000
'''

#mazximum 



cust2= bank_customer('vahid','091','044','iran')



#================================
#================================
#================================
#================================



class bank_customer:

    def __init__(self,name,phone,national_id ,address):
        self.name = name
        self.phone = phone 
        self.national_id = national_id
        self.address= address 
        self.balance = 50000
        
        self.transactions=[]
        
        
        #-------------------
        
        #karmozde didane mojodi
        self.show_balance_fee = 3000
        
        #karmozde variz
        self.deposit_fee= 3000
        
        #karmozde bardahst
        self.withdraw_percentage_fee=1 #1%
        
        #hadeaghal mojodi
        self.minimum_balance = 50000
        
        #hadeaksar variz
        self.maximum_deposit = 2000000
        
        
        #hadeaksar bardasht
        self.maximum_withdraw = 1000000
        


        
        #dalile self dahstane har tabe --> har tabe be mohtaviate dakgele
        #attribue haye self dastresi dahste bashan
    def welcome(self):
        #self.name
        print(self.name,'be bank khosh amadid')
        
        
    #_ --> tavabe dakheli 
    def _check_and_reduce_show_balance_fee(self):
        if self.balance - self.show_balance_fee <= self.minimum_balance:
            raise ValueError('mojodie mojodi kafi nist')
        
        #if self.balance < self.show_balance_fee    
        self.balance = self.balance - self.show_balance_fee
        
        self.transactions.append(-1*self.show_balance_fee)
        
        
        
    #cust1.show_balance()

    def show_balance(self):
        self._check_and_reduce_show_balance_fee()
        
        print('mojodie shoma :',self.balance)

    #zarf = cust1.show_balance()
    def get_balance(self):
        self._check_and_reduce_show_balance_fee()
        
        #sharti inja bezarid
        return self.balance
    
    
    
    
    def _check_deposit(self,amount):
        if amount<0:
            raise ValueError('negative amount not acceptable')
            
        #if self.balance + amount - self.deposit_fee < self.minimum_balance:
        if amount < self.deposit_fee : 
            raise ValueError('meghdar varizi az hade lazem kamtar mibashad')
        
        if amount > self.maximum_deposit:
            raise ValueError('nemishavad')
        
        
    #cust1.deposit(10000)    
    def deposit(self,amount):
        self._check_deposit(amount)

        self.balance = self.balance  + amount  - self.deposit_fee
        
        self.transactions.append(amount  - self.deposit_fee)
        #return 
        print('varize shoma ba mablaghe',amount ,'anjam shod')
        print('mojodie felie shoma:',self.balance)
        
      
    
    
    def _check_withdraw(self,amount):
        if amount<0:
            raise ValueError('negative amount not acceptable')
            
        if amount>=self.balance :
            raise ValueError('Mojodi kafi nemibashad')
        
        if self.balance - amount - (self.withdraw_percentage_fee/100)*amount <= self.minimum_balance:
            raise ValueError('mojodi kafi nemibashad')
        
        if amount>self.maximum_withdraw:
            raise ValueError('shoma hade bardasht ra rad karde eid')
            
        
      
        
    #cust1.withdraw(1000)
    def withdraw(self,amount):
        self._check_withdraw(amount)
        
        self.balance = self.balance - amount  - (self.withdraw_percentage_fee/100) *amount
        
        self.transactions.append(-amount  - (self.withdraw_percentage_fee/100) *amount)
       
        print('bardashte shoma ba mablaghe',amount ,'anjam shod')
        print('mojodie felie shoma:',self.balance)
        
    def show_transactions(self):
        for item in self.transactions:
            if item<0:
                print('bardasht:',item)
                
            else:
                print('variz:',item)
                
                


cust1= bank_customer('ali','091','044','iran')
            
        
print(cust1.transactions ) #[]


cust1.deposit(10000)
'''
varize shoma ba mablaghe 10000 anjam shod
mojodie felie shoma: 57000
'''

print(cust1.transactions ) #[7000]

cust1.withdraw(5000)

'''
bardashte shoma ba mablaghe 5000 anjam shod
mojodie felie shoma: 51950.0
'''

print(cust1.transactions ) #[7000, -5050.0]


cust1.deposit(100000)

cust1.show_balance()
   
cust1.withdraw(6000)

     

cust1.transactions #Out[75]: [7000, -5050.0, 97000, -3000, -6060.0]


cust1.show_transactions()

'''
variz: 7000
bardasht: -5050.0
variz: 97000
bardasht: -3000
bardasht: -6060.0

'''




#cust1.show_transactions()

'''
getplutus.solutions/sign_up

main.py --> router listen 



@fastapi.post(/sign_up):
def sign_up(name,phone,code_meli,address):
    customer = bank_customer(name,phone,code_meli,address)
    
    
dokmeye vorod --> 
poshte button dokemye vorod --> ye request esme_sitet.com/voorod

@fastapu.get(/vorood)
def voorod():
    customer.welcome()
    
'''

'''
harchiiziii

moshtari

chiz --> product , .... --> tooye pythonet --> class hast


pygamlab ---> nano carbon besazim


class Atom:
    def __init__(self,element ,x,y,z):

        




harchizi kahrej az python --> obkjecti az yek class


Product --> mahsool darim 

--> mahsol ro man mitonm inja --> class besazam



'''


#class Product:
#    def __init__(self,code ,name ,brand , category ,...,meta_data:dict):
        
        
   
        
   
class Product:
    def __init__(self,code ,name ,price , stock):
        self.code = code
        self.name = name
        self.price = price
        self.stock = stock
        
    #pr = product(...)
    #pr.show()
    
    def show(self):
        print(20*'-')
        print(20*'=')
        print(20*'-')
        
        print('Code : ',self.code)
        print('Name :',self.name)
        print('price',self.price)
        if self.stock>0:
            print('mojood hast')
        else:
            print('mojod nist')
        
        
        
        

#pr1 = Product(.........)

pr1=Product(code='z11',name='zara ..',price=14,stock=5)
print(type(pr1)) #<class '__main__.Product'>

#attributes ---
pr1.code #Out[82]: 'z11'

#methods----
pr1.show()

'''
--------------------
====================
--------------------
Code :  z11
Name : zara ..
price 14
mojood hast

'''




class Product:
    def __init__(self,code ,name ,price , stock):
        self.code = code
        self.name = name
        self.price = price
        self.stock = stock
        
    #pr = product(...)
    #pr.show()
    
    def show(self):
        print(20*'-')
        print(20*'=')
        print(20*'-')
        
        print('Code : ',self.code)
        print('Name :',self.name)
        print('price',self.price)
        if self.stock>0:
            print('mojood hast')
        else:
            print('mojod nist')
        

    def apply_discount(self,discount):
        if discount >100 or discount<0:
            raise ValueError('Adade discount motaabr nemibashad')
        
        self.price = self.price - (discount/100) * self.price
        
        return self.price 
    
    #pr=product(z11,,)
    #pr.sell(10)
    
    def sell(self,quantity):
        if quantity>self.stock:
            raise ValueError('mojod nist')
            
        self.stock = self.stock - quantity
            
        
    def restock(self,quantity):
        self.stock = self.stock + quantity
        
        
    def is_available(self):
        if self.stock>0:
            return True
        else:
            return False
        

pr1= Product('z11','zara',14,10)

pr1.show()

'''
--------------------
====================
--------------------
Code :  z11
Name : zara
price 14
mojood hast
'''

pr1.apply_discount(10) #Out[86]: 12.6


pr1.show()
'''
--------------------
====================
--------------------
Code :  z11
Name : zara
price 12.6
mojood hast
'''

pr1.sell(3)

pr1.is_available() #Out[89]: True

pr1.sell(30) #ValueError: mojod nist

pr1.sell(7)

pr1.is_available() #Out[92]: False


pr1.restock(5)


pr1.is_available() #Out[94]: True


#pr1.reset_discount()





class Product:
    def __init__(self,code ,name ,price , stock):
        self.code = code
        self.name = name
        self.price = price
        self.initial_price = price
        
        self.stock = stock
        
    #pr = product(...)
    #pr.show()
    
    def show(self):
        print(20*'-')
        print(20*'=')
        print(20*'-')
        
        print('Code : ',self.code)
        print('Name :',self.name)
        print('price',self.price)
        if self.stock>0:
            print('mojood hast')
        else:
            print('mojod nist')
        

    def apply_discount(self,discount):
        if discount >100 or discount<0:
            raise ValueError('Adade discount motaabr nemibashad')
        
        self.price = self.price - (discount/100) * self.price
        
        return self.price 
    
    #pr=product(z11,,)
    #pr.sell(10)
    
    def sell(self,quantity):
        if quantity>self.stock:
            raise ValueError('mojod nist')
            
        self.stock = self.stock - quantity
            
        
    def restock(self,quantity):
        self.stock = self.stock + quantity
        
        
    def is_available(self):
        if self.stock>0:
            return True
        else:
            return False
    
    def reset(self):
        #self.price = self.price + 
        self.price = self.initia_price 
        
      
    
pr1= Product('z11','zara',14,10)
    
    
print(type(pr1)) #<class '__main__.Product'>

#attribute
pr1.name #Out[97]: 'zara'

#method
pr1.is_available() #Out[98]: True

print(pr1)
#<__main__.Product object at 0x3046568c0>



#========
#========
#========
#========




class Product:
    def __init__(self,code ,name ,price , stock):
        self.code = code
        self.name = name
        self.price = price
        self.initial_price = price
        
        self.stock = stock
        
    #pr = product(...)
    #pr.show()
    
    def show(self):
        print(20*'-')
        print(20*'=')
        print(20*'-')
        
        print('Code : ',self.code)
        print('Name :',self.name)
        print('price',self.price)
        if self.stock>0:
            print('mojood hast')
        else:
            print('mojod nist')
        

    def apply_discount(self,discount):
        if discount >100 or discount<0:
            raise ValueError('Adade discount motaabr nemibashad')
        
        self.price = self.price - (discount/100) * self.price
        
        return self.price 
    
    #pr=product(z11,,)
    #pr.sell(10)
    
    def sell(self,quantity):
        if quantity>self.stock:
            raise ValueError('mojod nist')
            
        self.stock = self.stock - quantity
            
        
    def restock(self,quantity):
        self.stock = self.stock + quantity
        
        
    def is_available(self):
        if self.stock>0:
            return True
        else:
            return False
    
    def reset(self):
        #self.price = self.price + 
        self.price = self.initia_price 
        
        
    #def __str__(self):
    #    sakhtan = self.code +':' +self.name
    #    return sakhtan
    
    def __str__(self):
        return f'{self.code}:{self.name}'
    
    def __repr__(self):
        #debugging --> detaile buishtari bedi
        return f'{self.code}:{self.name}:{self.price}:{self.stock}'

        

    
pr1= Product('z11','zara',14,10)
    
#hamechi sarre jashe

print(type(pr1)) #<class '__main__.Product'>
pr1.name




print(pr1) #z11:zara



pr1= Product('z11','zara',14,10)

pr2= Product('z12','zara',15,4)

pr3= Product('z13','zara',16,3)

my_products=[pr1,pr2,pr3]


for product in my_products:
    print(product)

'''
z11:zara
z12:zara
z13:zara
'''


repr(pr1)

  
'''
sade tarin halat hast ke --> Product().....


'''


print(pr1==pr2)
#chon miad done done attribute ro baham moghayese mikone
#self. --> harchi pritn(self pr1 == self pr2 ?)




class Product:
    def __init__(self,code ,name ,price , stock):
        self.code = code
        self.name = name
        self.price = price
        self.initial_price = price
        
        self.stock = stock
        
    #pr = product(...)
    #pr.show()
    
    def show(self):
        print(20*'-')
        print(20*'=')
        print(20*'-')
        
        print('Code : ',self.code)
        print('Name :',self.name)
        print('price',self.price)
        if self.stock>0:
            print('mojood hast')
        else:
            print('mojod nist')
        

    def apply_discount(self,discount):
        if discount >100 or discount<0:
            raise ValueError('Adade discount motaabr nemibashad')
        
        self.price = self.price - (discount/100) * self.price
        
        return self.price 
    
    #pr=product(z11,,)
    #pr.sell(10)
    
    def sell(self,quantity):
        if quantity>self.stock:
            raise ValueError('mojod nist')
            
        self.stock = self.stock - quantity
            
        
    def restock(self,quantity):
        self.stock = self.stock + quantity
        
        
    def is_available(self):
        if self.stock>0:
            return True
        else:
            return False
    
    def reset(self):
        #self.price = self.price + 
        self.price = self.initia_price 
        
        
    #def __str__(self):
    #    sakhtan = self.code +':' +self.name
    #    return sakhtan
    
    
    #optional......
    def __str__(self):
        return f'{self.code}:{self.name}'
    
    def __repr__(self):
        #debugging --> detaile buishtari bedi
        return f'{self.code}:{self.name}:{self.price}:{self.stock}'
    
    
    #..... mogahyes e..
    def __eq__(self,other):
        return self.code == other.code 
    
    
    
    #....
    def __len__(self):
        return self.stock 
    
    
    #--> l10_advances_topic.py 
    
    

#print(p1==p2)

#greater --> price , tedad 





'''
Product ro daram ---> 

pr1 = Product(name,code,price,stock)


physical product --->  jash (makanesh --> anbar)
digital product  ---> download url 

'''


class PhysicalProduct:
    def __init__(self,code ,name ,price , stock,location):
        self.code = code
        self.name = name
        self.price = price
        self.initial_price = price
        
        self.stock = stock
        
        self.location = location
        
    #pr = product(...)
    #pr.show()
    
    def show(self):
        print(20*'-')
        print(20*'=')
        print(20*'-')
        
        print('Code : ',self.code)
        print('Name :',self.name)
        print('price',self.price)
        if self.stock>0:
            print('mojood hast')
        else:
            print('mojod nist')
        

    def apply_discount(self,discount):
        if discount >100 or discount<0:
            raise ValueError('Adade discount motaabr nemibashad')
        
        self.price = self.price - (discount/100) * self.price
        
        return self.price 
    
    #pr=product(z11,,)
    #pr.sell(10)
    
    def sell(self,quantity):
        if quantity>self.stock:
            raise ValueError('mojod nist')
            
        self.stock = self.stock - quantity
            
        
    def restock(self,quantity):
        self.stock = self.stock + quantity
        
        
    def is_available(self):
        if self.stock>0:
            return True
        else:
            return False
    
    def reset(self):
        #self.price = self.price + 
        self.price = self.initia_price 
        
    
    def calculate_transfer_fee(self,customer_location):
        #....
        pass 
    
    
    
    
class DigitalProduct:
    def __init__(self,code ,name ,price , stock,url):
        self.code = code
        self.name = name
        self.price = price
        self.initial_price = price
        
        self.stock = stock
        
        self.url = url
        
    #pr = product(...)
    #pr.show()
    
    def show(self):
        print(20*'-')
        print(20*'=')
        print(20*'-')
        
        print('Code : ',self.code)
        print('Name :',self.name)
        print('price',self.price)
        if self.stock>0:
            print('mojood hast')
        else:
            print('mojod nist')
        

    def apply_discount(self,discount):
        if discount >100 or discount<0:
            raise ValueError('Adade discount motaabr nemibashad')
        
        self.price = self.price - (discount/100) * self.price
        
        return self.price 
    
    #pr=product(z11,,)
    #pr.sell(10)
    
    def sell(self,quantity):
        if quantity>self.stock:
            raise ValueError('mojod nist')
            
        self.stock = self.stock - quantity
            
        
    def restock(self,quantity):
        self.stock = self.stock + quantity
        
        
    def is_available(self):
        if self.stock>0:
            return True
        else:
            return False
    
    def reset(self):
        #self.price = self.price + 
        self.price = self.initia_price 
        
        
    def prepare_download(self):
        return self.url 
    
    
'''

3 ta class daram ke 90 darsseshon yekie

developoing ---> raht tar 
scale 



digitalproduct , physicalproduct -->  noei az Product

Base --> product

digital , phsycial -> product + ....


digital , physical class haei hastan ke Ers mibaran az Product
ers bari --> inheritance (dakhele python)


'''
        

#class Base eto besaz
#Madar 
class Product:
    def __init__(self,code ,name ,price , stock):
        self.code = code
        self.name = name
        self.price = price
        self.initial_price = price
        
        self.stock = stock
        
    #pr = product(...)
    #pr.show()
    
    def show(self):
        print(20*'-')
        print(20*'=')
        print(20*'-')
        
        print('Code : ',self.code)
        print('Name :',self.name)
        print('price',self.price)
        if self.stock>0:
            print('mojood hast')
        else:
            print('mojod nist')
        

    def apply_discount(self,discount):
        if discount >100 or discount<0:
            raise ValueError('Adade discount motaabr nemibashad')
        
        self.price = self.price - (discount/100) * self.price
        
        return self.price 
    
    #pr=product(z11,,)
    #pr.sell(10)
    
    def sell(self,quantity):
        if quantity>self.stock:
            raise ValueError('mojod nist')
            
        self.stock = self.stock - quantity
            
        
    def restock(self,quantity):
        self.stock = self.stock + quantity
        
        
    def is_available(self):
        if self.stock>0:
            return True
        else:
            return False
    
    def reset(self):
        #self.price = self.price + 
        self.price = self.initia_price 
        
        
    #def __str__(self):
    #    sakhtan = self.code +':' +self.name
    #    return sakhtan
    
    
    #optional......
    def __str__(self):
        return f'{self.code}:{self.name}'
    
    def __repr__(self):
        #debugging --> detaile buishtari bedi
        return f'{self.code}:{self.name}:{self.price}:{self.stock}'
    
    
    #..... mogahyes e..
    def __eq__(self,other):
        return self.code == other.code 
    
    
    
    #....
    def __len__(self):
        return self.stock 
    
   
    
#child --> PhysicalProduct

class PhysicalProduct(Product):
    def __init__(self,code,name,price,stock,location):
        super().__init__(code,name,price,stock)
        self.location = location 
        
        
        
        
#https://www.latlong.net/convert-address-to-lat-long.html
        
#prrr=physicalProduct(code,name,price,stock,location)
        
prr = PhysicalProduct('l13','Hands-on Machine Learning with Scikit-Learn, Keras & TensorFlow',
                      price=30, stock=200, location=(35.681143, 51.385632))    
        
        
prr.name       
#Out[108]: 'Hands-on Machine Learning with Scikit-Learn, Keras & TensorFlow'

prr.price #Out[109]: 30

prr.location #Out[110]: (35.681143, 51.385632)


prr.show()
'''
--------------------
====================
--------------------
Code :  l13
Name : Hands-on Machine Learning with Scikit-Learn, Keras & TensorFlow
price 30
mojood hast
'''

prr.sell(5)

prr.sell(195)

prr.is_available() #Out[114]: False


import math


'''
https://stackoverflow.com/questions/639695/how-to-convert-latitude-or-longitude-to-meters


function measure(lat1, lon1, lat2, lon2){  // generally used geo measurement function
    var R = 6378.137; // Radius of earth in KM
    var dLat = lat2 * Math.PI / 180 - lat1 * Math.PI / 180;
    var dLon = lon2 * Math.PI / 180 - lon1 * Math.PI / 180;
    var a = Math.sin(dLat/2) * Math.sin(dLat/2) +
    Math.cos(lat1 * Math.PI / 180) * Math.cos(lat2 * Math.PI / 180) *
    Math.sin(dLon/2) * Math.sin(dLon/2);
    var c = 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1-a));
    var d = R * c;
    return d * 1000; // meters
}
'''

import math
class PhysicalProduct(Product):
    def __init__(self,code,name,price,stock,location):
        super().__init__(code,name,price,stock)
        self.location = location 
        self.fee_per_meter = 10
    
    def calculate_transfer_fee(self,customer_location):
        R = 6378.137
        
        dlat = customer_location[0] * math.pi  /180 - self.location[0] * math.pi /180
        dlon = customer_location[1] * math.pi  /180 - self.location[1] * math.pi /180
        a = math.sin(dlat/2) * math.sin(dlat/2) + math.cos(customer_location[0] *math.pi/180) * math.cos(self.location[0] *math.pi/180) * math.sin(dlon/2) * math.sin(dlon/2);
        c = 2 * math.atan2(math.sqrt(a),math.sqrt(1-a))
        d = R*c 
        meter = d*1000
        print('meter :',meter)
        
        transfer_fee = meter*self.fee_per_meter
        
        print(transfer_fee)
        

        
prr = PhysicalProduct('l13','Hands-on Machine Learning with Scikit-Learn, Keras & TensorFlow',
                      price=30, stock=200, location=(35.681143, 51.385632))    
        
my_location = (35.686629, 51.307444)

prr.calculate_transfer_fee(my_location) #70960.07743626757


#meter : 7096.007743626757


class DigitalProduct(Product):
    def __init__(self,code,name,price,stock,url):
        super().__init__(code,name,price,stock)
        self.url = url
        
        self.download_count = 0 
        
    def prepare_download_url(self):
        self.download_count = self.download_count  +1 
        
        return self.url
        
    def show_download_numbers(self):
        print('total nmber of download:',self.download_count)
        
        
   

'''
class new(DigitalProduct):
    def __init__(self,code,name,price,stock,url,..):
        super().__init__(code,anme,proice,stock,url)
        self.new=
        
'''



'''
Ers bari mikonan az Product 




'''




'''

az ye clase dighe dakhele ye classe dg estefade mikonid
'''




import math



class Location:
    def __init__(self,lat,lon):
        self.lat = lat 
        self.lon = lon
        
    
    
    
    
    
class PhysicalProduct(Product):
    def __init__(self,code,name,price,stock,location):
        super().__init__(code,name,price,stock)
        self.location = location 
        self.fee_per_meter = 10
    
    def calculate_transfer_fee(self,customer_location):
        R = 6378.137
        
        dlat = customer_location.lat * math.pi  /180 - self.location.lat * math.pi /180
        dlon = customer_location.lon * math.pi  /180 - self.location.lon * math.pi /180
        a = math.sin(dlat/2) * math.sin(dlat/2) + math.cos(customer_location.lat *math.pi/180) * math.cos(self.location.lat *math.pi/180) * math.sin(dlon/2) * math.sin(dlon/2);
        c = 2 * math.atan2(math.sqrt(a),math.sqrt(1-a))
        d = R*c 
        meter = d*1000
        print('meter :',meter)
        
        transfer_fee = meter*self.fee_per_meter
        
        print(transfer_fee)
        
        
        
        

#======================
#======================
#======================
#======================
class Transaction:
    def __init__(self,amount ,date):
        self.amount = amount 
        self.date = date
        
    def __str__(self):
        return f'{self.date}:{self.amount}'
        
        

import datetime


class bank_customer:

    def __init__(self,name,phone,national_id ,address):
        self.name = name
        self.phone = phone 
        self.national_id = national_id
        self.address= address 
        self.balance = 50000
        
        self.transactions=[]
        
        
        #-------------------
        
        #karmozde didane mojodi
        self.show_balance_fee = 3000
        
        #karmozde variz
        self.deposit_fee= 3000
        
        #karmozde bardahst
        self.withdraw_percentage_fee=1 #1%
        
        #hadeaghal mojodi
        self.minimum_balance = 50000
        
        #hadeaksar variz
        self.maximum_deposit = 2000000
        
        
        #hadeaksar bardasht
        self.maximum_withdraw = 1000000
        


        
        #dalile self dahstane har tabe --> har tabe be mohtaviate dakgele
        #attribue haye self dastresi dahste bashan
    def welcome(self):
        #self.name
        print(self.name,'be bank khosh amadid')
        
        
    #_ --> tavabe dakheli 
    def _check_and_reduce_show_balance_fee(self):
        if self.balance - self.show_balance_fee <= self.minimum_balance:
            raise ValueError('mojodie mojodi kafi nist')
        
        #if self.balance < self.show_balance_fee    
        self.balance = self.balance - self.show_balance_fee
        
        
        
        #self.transactions.append(-1*self.show_balance_fee)
        
        transaction= Transaction(-1*self.show_balance_fee, datetime.datetime.now())
        self.transactions.append(transaction)
        
        
        
    #cust1.show_balance()

    def show_balance(self):
        self._check_and_reduce_show_balance_fee()
        
        print('mojodie shoma :',self.balance)

    #zarf = cust1.show_balance()
    def get_balance(self):
        self._check_and_reduce_show_balance_fee()
        
        #sharti inja bezarid
        return self.balance
    
    
    
    
    def _check_deposit(self,amount):
        if amount<0:
            raise ValueError('negative amount not acceptable')
            
        #if self.balance + amount - self.deposit_fee < self.minimum_balance:
        if amount < self.deposit_fee : 
            raise ValueError('meghdar varizi az hade lazem kamtar mibashad')
        
        if amount > self.maximum_deposit:
            raise ValueError('nemishavad')
        
        
    #cust1.deposit(10000)    
    def deposit(self,amount):
        self._check_deposit(amount)

        self.balance = self.balance  + amount  - self.deposit_fee
        
        #self.transactions.append(amount  - self.deposit_fee)
        
        
        transaction= Transaction(amount  - self.deposit_fee , datetime.datetime.now())
        self.transactions.append(transaction)
        
        #return 
        print('varize shoma ba mablaghe',amount ,'anjam shod')
        print('mojodie felie shoma:',self.balance)
        
      
    
    
    def _check_withdraw(self,amount):
        if amount<0:
            raise ValueError('negative amount not acceptable')
            
        if amount>=self.balance :
            raise ValueError('Mojodi kafi nemibashad')
        
        if self.balance - amount - (self.withdraw_percentage_fee/100)*amount <= self.minimum_balance:
            raise ValueError('mojodi kafi nemibashad')
        
        if amount>self.maximum_withdraw:
            raise ValueError('shoma hade bardasht ra rad karde eid')
            
        
      
        
    #cust1.withdraw(1000)
    def withdraw(self,amount):
        self._check_withdraw(amount)
        
        self.balance = self.balance - amount  - (self.withdraw_percentage_fee/100) *amount
        
        #self.transactions.append(-amount  - (self.withdraw_percentage_fee/100) *amount)
        
        transaction= Transaction(-amount  - (self.withdraw_percentage_fee/100) *amount, datetime.datetime.now())
        self.transactions.append(transaction)
        
       
        print('bardashte shoma ba mablaghe',amount ,'anjam shod')
        print('mojodie felie shoma:',self.balance)
        
    def show_transactions(self):
        for item in self.transactions:
            if item.amount<0:
                print(item.date)
                print('bardasht:',item.amount)
                
                
            else:
                print(item.date)
                print('variz:',item.amount)
                




cust1= bank_customer('ali','091','044','iran')
            
        
print(cust1.transactions ) #[]


cust1.deposit(10000)


cust1.withdraw(5000)

cust1.deposit(100000)

   
cust1.withdraw(6000)

     

cust1.show_transactions()
'''
2026-12-18 13:49:24.413899
variz: 7000
2026-12-18 13:49:24.413954
bardasht: -5050.0
2026-12-18 13:49:24.413990
variz: 97000
2026-12-18 13:49:24.414019
bardasht: -6060.0

'''





#================================
#================================
#================================
#================================
#================================
#================================



'''
class --> yek chiz dari --> product() atom() ....

yek chiz az yek chize dige ers bari mikone --> digitalproduct() phsyicalproduct()

vaghty too ye class az ye chzie dige --> Location()  Transaction()



bank_custoemr()  product()

serviuce --> class 











'''


#productmaneger --> product haro manage kone
#class ProductManager:
#    def __init__(self,)

    #def restock_multiple_product()
    
    #def sell_multiple_product()
    
    #def calculate multiple_product()




#--> usermanager --> .txt 






class DigitalProduct(Product):
    def __init__(self,code,name,price,stock,url):
        super().__init__(code,name,price,stock)
        self.url = url
        
        self.download_count = 0 
        
    def prepare_download_url(self):
        self.download_count = self.download_count  +1 
        return self.url
       
    
    def show_download_numbers(self):
        print('total nmber of download:',self.download_count)
        
    def sell(self,quantity):
        if quantity<0:
            raise ValueError('negative is not acceptable')
            
        self.download_count = self.download_count + 1
        
        return self.url 
    
    
        
        
#DigitalProduct.sell(100)     

#sell -> product -->
'''
def sell(self,quantity):
    if quantity>self.stock:
        raise ValueError('mojod nist')
        
    self.stock = self.stock - quantity
    
'''






