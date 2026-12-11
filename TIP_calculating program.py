print("*******************************************\n* welcome to our tip calculating programe *\n*******************************************")
name = str(input("\n what is your name ? \n "))
print("\nok",name,"we would love to help you !\n")
price = float(input("what is you price ?\n"))
tip_percentige = float(input("what percentige do you whant your tip to be \n"))
while tip_percentige < 1 :
    print("sorry your tip should be bigger than 1%\n")
    tip_percentige = float(input("what percentige do you whant your tip to be ?\n"))
tip = price * tip_percentige/100
print("your tip is" ,tip,"\n")
total_show = "0"
while (total_show!="1")and(total_show!="2"):
        print("Sorry unkown input\n")
        total_show =str( input ("do you want me to give you the total ?\n 1: yes    2:No\n"))
            
total_price =  price+tip 
match total_show :
    case "1":
        print("Your total is :" , total_price,"\n")

split_show = "0"       
while (split_show!="1")and(split_show!="2"):
    print("Sorry unkown input\n")
    split_show = str(input("Do you want to split the total? \n 1:Yes    2:No"))
if split_show == "1":
    split_num = int(input("to how much do you want to split the total price to ?"))
    shaire= total_price/split_num
    print("each person should pay ",shaire)
    
       