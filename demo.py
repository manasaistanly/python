"""driver_name = "SampleDriver"
print(driver_name.lower())
print(driver_name.upper())
print(driver_name.capitalize())
print(driver_name.__sizeof__())
import sys
full_name = sys.argv[1]
email=full_name.lower().replace(" ", ".")+ "@stanpvt.in"
print("Generated email id is: ",email)"""
'''mobile_number ='8220470829'
masked = mobile_number[:3]+"*****"+mobile_number[-2:] 
#print(masked)
song = "MOnica bellughi"
Artist= "AniRudh"
formated_name=f"Titlte of the song is {song.title()}and the artist is non other than {Artist.title()}"
print(formated_name)'''

""""user_name = "My name"
uber_code= "your otp is: 147447.Please keep it confedential"
print(uber_code.split(':')[1].split('.')[0].strip())"""

"""Order="Use promocode user111 to get 10% off on your next order"
if "user111"in Order:
    print("Used promocode")

feedback="The user have experienced a bad sevice with the driver"
print("Possision is ",feedback.find("bad"))"""

"""name="virat kholi"
initial = "".join([word[0].upper()for word in name.split()])
print("initial is:",initial)"""

"""age = 14
is_student="YES"
if age >= 18 and is_student=="YES":
    print("You are under 18 and a student")
else:
    print("You might not be either student or under 18")"""
    
"""name=["virat","rohith","dhoni","sachine"]
for player in name:
    print(player.upper())"""

'''correct_pin='123'
enterrd_pin=" "
while enterrd_pin!= correct_pin:
    enterrd_pin=input("Enter correct pin: ")
print("access graanted")'''

"""count = 5
while count>0:
    print(f"count id {count}")
    count-=1
print("Alarm starts")"""


"""items =[]
while True:
    item= input("ENter the iteam and enter exit to stop: ")
    if item.lower() == "stop":
        break
    items.append(item)
print(f"cart is {items}")
    """
   
   
   
   
   
"""def greet(name):
    print(f"Hello {name.title()},good morning" )

greet("virat")   
"""





"""def add(a,b):
    print(a+b)
add(90,110)
    """
    
    
    



# def add(*args):
#     total = 0
#     for num in args:
#         total += num
#     return total
# print(add (20,30,40,50,60,70))

# def profile(***args, **kwargs)


"""class student:
    def say_hello(self):
        print("Hello, I am a student")
s1 = student()
s1.say_hello()"""


"""class Employee:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def office_details(self):
        print(f"Employe name is {self.name} and age is {self.age}")
e1 =Employee("Virat",36)
e1.office_details()
        """
        
'''class Math:
    def sq(self,num):
        return num*num
    def sub(self,a,b):
        return a-b
k = Math()
print(k.sq(10))
print(k.sub(20,30000))'''
    
class dad:
    def house(self):
        print("This is dad class")
class son(dad):
    def car(self):
        print("This is son class")
k= son()
k.house()
k.car()




