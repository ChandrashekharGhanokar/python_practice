sentence=input("Enter a string: ")
words=sentence.split()
count=0

for word in words:
    count+=1

print("The number of words present in the sentence are:",count)
