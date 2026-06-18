a= [11,2,22,33,44,56,76]
resEven = [x for x in a if x%2 == 0]
resOdd = [x for x in a if x%2 != 0]
print(resEven)
print(resOdd)

# squaring even numbers only 
resEvensquare = [x**2 for x in a if x%2 == 0]
print(resEvensquare)
resOddsquare =[x**2 for x in a if x%2 != 0]
print(resOddsquare)


b= [5,12,7,18,3,20]
res =[val for val in b if val > 10 ]
print(res)