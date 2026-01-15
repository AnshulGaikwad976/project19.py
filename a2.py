def converttobinary(n):
    if n>1:
        converttobinary(n//2)
        print(n%2, end='')

de = 5
converttobinary(de)
print()    

