while(1) :
 pswd=str(input("Enter password :"))
 numcount=0
 uppercount=0
 lowercount=0
 specialcount=0

 for i in range(len(pswd)) :
    ascii_val = ord(pswd[i])
    if  ascii_val>=48 and  ascii_val<=57 : 
        numcount+=1
    elif  ascii_val>=65 and  ascii_val<=90 : 
        uppercount+=1
    elif ascii_val>=97 and  ascii_val<=122 : 
      lowercount+=1
    else : specialcount+=1
 if (numcount>0 and uppercount>0 and lowercount>0 and specialcount>0 and len(pswd)>=8) :
  print("VALID PASSWORD") 
  break
 else :
    print("INVALID PASSWORD")