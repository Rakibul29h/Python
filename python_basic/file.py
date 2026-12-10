# f=open('text.txt','a')

# text=input("Enter what you write :\n")

# f.write(text)
# f.close()

with open('text.txt') as f:
    print(f.read())
