import numpy as np
a = np.array([1, 2, 3, 4, 5])
print(a)
print("--------------------------------------")
b = np.array((1, 2, 3, 4, 5))
print(b)
print("----------------------------------------")

arr = np.array([[1, 2, 3], [4, 5, 6]])
print(arr)
print("-----------------------------------------")


c = np.array([[[1, 2, 3], [4, 5, 6]], [[1, 2, 3], [4, 5, 6]]])
print(c)
print("-----------------------------------------")

aa = np.array(42)
bb = np.array([1, 2, 3, 4, 5])
cc = np.array([[1, 2, 3], [4, 5, 6]])
dd = np.array([[[1, 2, 3], [4, 5, 6]], [[1, 2, 3], [4, 5, 6]]])
print(aa.ndim)
print(bb.ndim)
print(cc.ndim)
print(dd.ndim)
print("------------------"
"---------------")


ad = np.array([1, 2, 3, 4])
print(ad[2] + ad[3])
print("-----------------------------------------")

ab = np.array([[1, 2, 3, 4, 5], [6, 7, 8, 9, 10]])
print("5th Element on 2nd Row:", ab[1, 4])
print("-----------------------------------------")


ac = np.array([1, 2, 3, 4, 5])
print(ac[1:5])
print("-----------------------------------------")

A = np.array([1, 2, 3, 4, 5])
print(A[4:])
print("-----------------------------------------")

AA = np.array([1, 2, 3, 4, 5])
print(AA[-3:])
print("-----------------------------------------")

AB = np.array([[1, 2, 3, 4, 5], [6, 7, 8, 9, 10]])
print(AB.shape)
print("-----------------------------------------")


AC = np.array([1, 2, 3, 4, 5])
for i in AC:
    print(i)
print("-----------------------------------------")


AD = np.array([1, 2, 3, 4, 5])
newarr = np.array_split(AD, 3)
print(newarr)
print("-----------------------------------------")


AF = np.array([1, 2, 3, 4, 5, 4, 4])
x = np.where(AF == 4)
print(x)
print("-----------------------------------------")

AG = np.array([1, 2, 3, 4, 5, 6, 7, 8])

y = np.where(AG)  
print(y)
print("-----------------------------------------")

AH = np.array([1, 2, 3, 4, 5, 6, 7, 8])
z = np.where(AH % 2 == 0)
print(z)
print("-----------------------------------------")

AJ = np.array([3, 2, 0, 1])
print(np.sort(AJ))
print("-----------------------------------------")

arra = np.array(['banana', 'cherry', 'apple'])
print(np.sort(arra))
print("-----------------------------------------")

AI = np.array([41, 42, 43, 44])
xy = [True, False, True, False]
Newarr = AI[xy]
print(Newarr)
print("-----------------------------------------")
