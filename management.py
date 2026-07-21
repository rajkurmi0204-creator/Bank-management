from pathlib import Path
import json
import random
import string

class bank:
    database = "database.json"
    data = []

    try:
         if Path(database).exists():
              with open(database)  as fs:
                  data = json.loads(fs.read())
    except Exception as err:
         print(f"An error occured as {err} try again")  

    @classmethod
    def __update(cls) :
         with open (cls.database,"w") as fs:
              fs.write(json.dumps(cls.data))     

    @staticmethod
    def __generate_accountno():
         char = random.choices(string.ascii_uppercase,k=4)
         digits = random.choices(string.digits,k=8)    
         acc = char + digits
         final = "".join(acc)                                # list convert into string   "".join use this
         return final               
              

    def create_account(self):
        info = {
            "name": input("entre your name:-"),
            "age": int(input("tell your age:-")),
            "mail": input("entre your mail:-"),
            "balance": 0,
            "accountno.": bank.__generate_accountno(),  
            "number":  int(input("tell your 10 digit number:-")) 
        }      
        try:
            while True:
               pin = int(input("entre your 4 digit pin:-"))
               if len(str(pin)) !=4:
                    print("your pin must be of 4 digit try again :-")
               else:
                   info["pin"] = pin 
                   break   
        except Exception as ValueError:
                print("you can only have numbers try again")  

        if info["age"]<18:
             print("you are a minor")         
             return      
        else:
             bank.data.append(info)
             bank.__update()


    def deposit_money(self):
         acc_no = input("tell your account number:-")
         pin = int(input("tell your pin:-")) 
         user = [i for i in bank.data if i ["pin"]== pin and i["accountno."] == acc_no]       

         if user:
              money =  int(input("how much money you want to deposit:-"))
              if money > 100000 or money ==0:
                   print("you  can not deposit more than 100000 rs or less than o rs:-")
              else:
                  user[0]["balance"] += money
                  print("money added successsfuly thanks visit again ")
                  bank.__update()
         else:
              print("invalid accountno. ur pin ") 


    def withdrwal_money(self):
         acc_no = input("tell your account number:-")
         pin = int(input("tell your pin:-")) 
         user = [i for i in bank.data if i ["pin"]== pin and i["accountno."] == acc_no]       

         if user:
              money =  int(input("how much money you want to withdrawl:-"))
              if money > user[0]["balance"] or money ==0:
                   print("insufficient balance:-")
              else:
                  user[0]["balance"] -= money
                  print("money debited from your accounts ")
                  bank.__update()
         else:
              print("invalid accountno. ur pin ")  


    def check_details(self):  
         acc_no = input("tell your account number:-")
         pin = int(input("tell your pin:-")) 
         user = [i for i in bank.data if i ["pin"]== pin and i["accountno."] == acc_no]     
         if user:
              print("your details are:- \n")
              for i in user[0] :
                   if i != "pin":
                      print(f"{i}:{user[0][i]}")  
         else:
              print("invalid account no.or pin")


    def update_details(self):        
         acc_no = input("tell your account number:-")
         pin = int(input("tell your pin:-")) 
         user = [i for i in bank.data if i ["pin"]== pin and i["accountno."] == acc_no]  

         if user == False:
              print("invalid number or pin ")  
         else:
              newdata = {
                   "name" : input("entre to skip or type your new name : "),
                   "mail" : input("entre to skip or type your new mail : "),
                   "number" : input("entre to skip or type your new number :"),
                   "pin" : input("entre to skip or type your new pin : "),
              }  

              if newdata["name"] == "":
                   newdata["name"] = user[0]["name"]
              if newdata["mail"] == "":
                   newdata["mail"] = user[0]["mail"]
              if newdata["number"] == "":
                   newdata["number"] = str (user[0]["number"])
              if newdata["pin"] == "":
                   newdata["pin"] = str(user[0]["pin"])

              newdata ["pin"] = int(newdata["pin"])
              newdata ["number"] = int(newdata["number"])   
         for i in user[0]:
              if i in newdata:
                   user[0][i] = newdata[i]     
         bank.__update()    


    def delete_user(self):
         acc_no = input("tell your account number:-")
         pin = int(input("tell your pin:-")) 
         user = [i for i in bank.data if i ["pin"]== pin and i["accountno."] == acc_no] 

         if user == False:
              print("invalid number or pin ")

         else:
              print("are you sure press y/n")
              check = input("press (y) or (n) ")                          
              if check == "y" or check == "Y" :
                   index = bank.data.index(user[0])
                   bank.data.pop(index)
                   bank.__update()

              else:
                   print("okk")          
              



                   
                                  








bank = bank()

print("press 1 for creating an account")
print("press 2 for depositing money")
print("press 3 for withdrawl")
print("press 4 for checking details ")
print("press 5 for updating some detail")
print("press 6 for deactivating your account")
print("press 0 to exit")

check = int (input ("tell your response:-"))


if check == 1:
     bank.create_account()

if check == 2:
     bank.deposit_money()   

if check==3:
     bank.withdrwal_money()  

if check == 4:
     bank.check_details() 

if check == 5:
     bank.update_details() 

if check == 6:
     bank.delete_user()             
 



