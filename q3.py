transactionids=[1,2,3,4,5,6,7,8,9,10,5,2,4,45,5,3,2,1,56,78,98,67,654,345,453,321]

uniqueids=set(transactionids)
print(uniqueids)
duplicate=[
]
for i in uniqueids:
    if transactionids.count(i)>1:
        duplicate.append(i)
print("the duplicate ids are:",duplicate)