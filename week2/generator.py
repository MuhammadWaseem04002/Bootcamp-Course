# def count_up(limit):
#     n=1
#     while n<=limit:
#         yield n 
#         n+=1

# # for x in count_up(5):
# #     print(x)
    
# gen=count_up(5)
# print(next(gen))
# print(next(gen))
# print(next(gen))
# print(next(gen))
# print(next(gen))
# print(next(gen, 'done'))
# print(next(gen, 'done'))




import sys
 
# big_list = [n * n for n in range(1_000_000)]
big_gen  = (n * n for n in range(1_000_000))
 
# print(sys.getsizeof(big_list))   # about 8 MB
# print(sys.getsizeof(big_gen))    # about 200 bytes
 
print(sum(big_gen))   # still works
print(sum(big_gen))   # still works
