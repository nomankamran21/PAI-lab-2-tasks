# LA=[1,2,3,4,5,6,7,8,9,10]
# dsa=[1,2,3,4,6,33,44,22,11,55]
# same=[]
# for i in dsa:
#     for j in LA:
#         if j==i:
#             same.append(j)
            

# print("the students in both courses are:",same)
# onlya=set(LA)-set(same)
# onlydsa=set(dsa)-set(same)
# print("the students only in LA are:",onlya)
# print("the students only in DSA are:",onlydsa)
# print("the students in either LA or DSA but not both are:",onlya+onlydsa)

# we cana do it this way if there are lists but by using sets its much easier
LA=set([1,2,3,4,5,6,7,8,9,10])
dsa=set([1,2,3,4,6,33,44,22,11,55])
print("the students in both courses are:",LA&dsa)
print("the students only in LA are:",LA-dsa)
print("the students only in DSA are:",dsa-LA)
print("the unique students are:",LA |dsa)