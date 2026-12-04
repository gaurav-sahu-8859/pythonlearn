# # # task 
# # find first and last 
# n=int(input("enter no:"))
# def f_and_l(n):
#     print("lastno: ",n%10)
#     while(n//10 != 0):
#         n=n//10
#         # print(n)
#     print("firstno: ",n)
# f_and_l(n)




# # ---------------------------------------------------
# # find max and min
n=int(input('enter no'))#7461
def m(n):
    max=0
    while n!=0:
        r=n%10  #1,6,4,7
        n=n//10 #746,74,7,0
        if(max<r):
            max=r
        # print("r",r,"max",max)
    return max


def mn(n):#7461
    min=9
    while n!=0:
        r=n%10#1,6,4,7
        n=n//10#746,74,7
        if min>r:
            min=r#1
    return min


print("max:",m(n))
print("min:",mn(n))


# find secondlast or second