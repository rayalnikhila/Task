#integer
'''a=10
b=20
a,b=b,a
print(a)
print(b)'''



'''a=10
b=20
temp=b
b=a
a=temp
print(a)
print(b)'''


'''a=10
b=20
a=a+b
b=a-b
a=a-b
print(a)
print(b)'''



'''a=10
b=20
a=a+b
b=a-b
a=a-b
print("After swapping a=%d b=%d"%(a,b))'''


#float
'''a=7.8
b=9.2
a,b=b,a
print(a)
print(b)'''


'''a=7.8
b=9.2
temp=b
b=a
a=temp
print(a)
print(b)'''

'''a=7.8
b=9.2
a=a+b
b=a-b
a=a-b
print(a)
print(b)'''

'''a=7.8
b=9.2
a=a+b
b=a-b
a=a-b
print("After swapping a=%f b=%f"%(a,b))'''


#string
'''a=input("data1")
b=input("data2")
temp=a
a=b
b=temp
print("After swapping a=%s b=%s"%(a,b))'''

#float
'''a=float(input("a value"))
b=float(input("b value"))
a,b=b,a
print("After swapping a=%.2f b=%.2f"%(a,b))'''


#tasks

'''a=[9,1,5,2,8,4,6,3,7,0]    #o/p:[7,6,4,3,0,9,8,5,2,1]
#using append
b=[]
b.append(a[8])
b.append(a[6])
b.append(a[5])
b.append(a[7])
b.append(a[9])
b.append(a[0])
b.append(a[4])
b.append(a[2])
b.append(a[3])
b.append(a[1])

a.append(b[6])
a.append(b[5])
a.append(b[7])
a.append(b[9])
a.append(b[0])
a.append(b[4])
a.append(b[2])
a.append(b[3])
a.append(b[1])
a.append(a[8])

print(b)'''



#using slicing sorting and reverse
'''a=[9,1,5,2,8,4,6,3,7,0]
b=a[5:10]
#print(b)

c=a[1:6]
#print(c)

b.sort()
c.sort()
#print(b)
#print(c)
b.reverse()
c.reverse()
print(b)
print(c)
d=b+c
print(d)'''


#task2
'''a=["codegnan","python","course"]#o/p"["CODEGNAN","PYTHON","COURSE"]
#method 1
b=[a[0].upper(),a[1].upper(),a[2].upper()]
print(b)
#method 2
b=str(a)
c=b.upper()
print(c)'''

#task3
'''a=[0,1,2,3,4,5,6]  #o/p:[0,1,2,3,4,5,6,10]
a.append(10)'''

#task4
'''a=[10,20,30,40] #o/p:[10,20,40,50,"c","o","d","e"]
a.append(50)
print(a)
a.extend(["c","o","d","e"])
print(a)'''

#task5
'''a=[4,6,7,8,9,10] #o/p:[4,5,6,7,8,9,10]
a.insert(1,5)
print(a)'''

#task6
'''a=(5,6,7,8,9,10,11,12)  #o/p:(5,6,7,8,9,10,12)
b=list(a)
b.pop(6)
print(b)
c=tuple(b)
print(c)'''

#task7
'''a={"year":2026,"month":"may"}
a.update({"date":13}) #o/p:{"year":2026,"month":"may","date":13}
print(a)'''
