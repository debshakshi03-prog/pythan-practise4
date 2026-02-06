subjects=["java","python","c","c++"]
print(subjects)
print(subjects[0])
print(subjects+["swift",27])
print(subjects[3]*3)

print(len(subjects))
subjects.append("tos")
print(subjects)
subjects.insert(2,"php")
print(subjects)
subjects.remove("tos")
print(subjects)
subjects.sort()
print(subjects)
subjects.reverse()
print(subjects)
subjects.pop()
print(subjects)
pos=subjects.count("python")
print(pos)
pos=subjects.index("python")
print(pos)

subjects.clear()
print(subjects)


