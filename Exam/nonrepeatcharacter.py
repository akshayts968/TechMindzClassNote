def nonRepeat(data):
    dic = {}
    for ch in data:
        if ch in dic:
            dic[ch] = dic[ch] + 1
        else:
            dic[ch] = 1
    for ch in dic:
        if dic[ch] == 1:
            print(f"Output: {ch}")
            break
    else:
        print("OutPut : No unique character")
    


data = "aabbcddee"
nonRepeat(data)

data = "aabbcc"
nonRepeat(data)










# def nonRepeat(data):
#     length = len(data)
#     if data[0] != data[1]:
#         print(f"Output : {data[0]}")
#         return
    
#     for i in range(1,length-1):
#         if data[i-1] == data[i] or data[i] == data[i + 1]:
#             pass
#         else:
#             print(f"Output : {data[i]}")
#             return
#     if data[length-1] != data[length-2]:
#                 print(f"Output : {data[length-1]}")
#                 return

#     print("OutPut : No unique character")
       
    
    


# data = "faabbddee"
# nonRepeat(data)

# data = "aabbccf"
# nonRepeat(data)

