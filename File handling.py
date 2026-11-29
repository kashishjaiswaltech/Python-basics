"""FILE HANDLING"""

#file handling means  creating, reading,  updating, deleting, (CRUD) opreation that we can perform in files

"read(r)"# which must be exist

P = open('datastucture.py')
print(P.read())

"writing"# creates file or overwrite

r=open("superman.txt",'w')
r.write("Hello this this kashish and I am writing the code of python")
r.close()

"appending"#add to end of the file and update moreover create


r=open("superman.txt",'a')
r.write(" and i am appending some content in it")
r.close()

"deleting"

#r=open("kashish.txt",'x')

