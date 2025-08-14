def matchwords(words):
    ctr = 0
    st = []

    for word in words:
        if len(word) > 1 and word[0] == word[-1]:
            ctr += 1
            st.append(word)

    print (" the list of words with first and last character same is:",st)
    return ctr

count = matchwords(['aba', 'xyz', 'aa', 'x', 'bbb'])
print ("The count of words with first and last character same is:", count)