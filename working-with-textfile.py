# test file
#
# open() -> used to read files
#
# fr = open(r"C:\Users\Hp\Desktop\chi.txt",'r')
# text = fr.read() #-> takes the entire content of the file
# print(text)
# fr.close() # close into cloe the connection of the file
#
# with contest manager
#
# with open(r"C:\Users\Hp\Desktop\chi.txt","r") as f:
#  text = f.read()
# print(text)
#
# with open(r"C:\Users\Hp\Desktop\chi.txt","r") as f:
#     for line in f:
#         print(line)

#
#
# with open(r"C:\Users\Hp\Desktop\chi.txt","r") as f:
#     print(f.readline())
#
# with open(r"C:\Users\Hp\Desktop\chi.txt","r") as f:
#     print(f.readlines())
# #

#write on to the files
#
# with open(r'C:\Users\Hp\Desktop\API testing notes\chinmay.txt','w') as fw:
#    fw.write("hello world \n")
#    fw.write("How are you")

# with open(r"C:\Users\Hp\Desktop\chi.txt","r") as fr:
#    line_list=fr.readlines()
#    with open(r'C:\Users\Hp\Desktop\API testing notes\chinmay.txt','w') as fw:
#        for line in line_list:
#            fw.write(line)
#
#
# with open(r"C:\Users\Hp\Desktop\chi.txt","r") as fr:
#    line_list=fr.readlines()
#    with open(r'C:\Users\Hp\Desktop\API testing notes\chinmay.txt','w') as fw:
#       fw.writelines(line_list)



#append on to the file
#
# with open(r"C:\Users\Hp\Desktop\chi.txt","a") as fw:
#     fw.write("hello world \n")
# #
# with open(r"C:\Users\Hp\Desktop\chi.txt","r") as fr:
#     content=fr.read(85)
#     print(content)