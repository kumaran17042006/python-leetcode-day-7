#pascal triangle
# numRows=input("enter the number of rows:")
# triangle=[]
# for i in range(int(numRows)):
#     row=[1]*(i+1)
#     for j in range(1,i):
#         row[j]=triangle[i-1][j-1]+triangle[i-1][j]
#     triangle.append(row)
#     print(row)

#maximum product of three numbers
# def maxProduct(num):
#     num.sort()
#     p1 = num[-1] * num[-2] * num[-3]
#     p2 = num[0] * num[1] * num[-1]
#     return max(p1, p2)
# num=[0,1,2,3,4]
# print(maxProduct(num))


