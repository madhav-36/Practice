#basic login_form using conditional and looping statements
passkey = "python123"
count = 0
while True:       
  password = input("enter password : ")
  if  passkey == "password":  
    print("login sucess")
    break
  else:
   count += 1
   if count == 5:
     print("log in blocked to many attems try again after some time")
     break
   else:
     print("try again")
