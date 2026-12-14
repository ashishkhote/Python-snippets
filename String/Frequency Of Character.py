s = "Ashish Khote"
n = len(s)
for i in range(len(s)):
    seen = False
    count = 1
    for j in range(i):
        if s[i] == s[j]:
            seen = True
    if seen :
        continue
    for k in range(i+1,len(s)):
        if s[k] == s[i]:
            count += 1
    print(s[i],"-",count)
