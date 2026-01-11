s1 = {1,2,3} # Normal set
s2 =set([1,2,3]) # From iterable
s3 =set() # Empty set (NOT {})

print(s1)
print(s2)
print(s3)

s = {1, 2, 3}

s.remove(2)
print(s)# remove() → {1, 3}

s.discard(5)# No error if element missing

x = s.pop()
print(x)# Random element removed