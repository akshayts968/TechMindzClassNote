# def prime(num):
#     for i in range(2,num):
#         if num % i == 0:
#             return

#     print(num," is prime")



# def main():
#     interval = input("Enter interval by space : ")
#     interval = interval.split()
#     start,end = int(interval[0]),int(interval[1])
#     for val in range(start,end + 1):
#         prime(val)
    
    

# main()







# 10 11 12 13 14 15

# def prime(start,end):
#     if start > end:
#         return
#     check = int(start**0.5 + 1)
#     for i in range(2,check):
#         if start % i == 0:
#             # print(start," ",i)
#             return prime(start+1,end)

#     print(start," is prime")
#     prime(start+1,end)



# def main():
#     interval = input("Enter interval by space : ")
#     interval = interval.split()
#     start,end = int(interval[0]),int(interval[1])
#     prime(start ,end)
    
    

# main()






# def prime(num,i):
#     if num < 2:
#         return False
#     elif i * i > num:
#         return True
#     elif num % i == 0:
#         return False
#     else:
#         return prime(num,i+1)


# def main():
#     interval = input("Enter interval by space : ")
#     interval = interval.split()
#     start,end = int(interval[0]),int(interval[1])
#     for i in range(start,end + 1):
#         if prime(i,2):
#             print(i," is Prime")
    
    

# main()