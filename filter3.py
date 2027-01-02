def positive_numbers(x):
    return x>0
nums=[1,-1,2,-2,3,-3]
result=filter(positive_numbers,nums)
print(list(result))