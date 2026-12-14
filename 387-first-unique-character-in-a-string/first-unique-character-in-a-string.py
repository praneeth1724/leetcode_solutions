class Solution:
    def firstUniqChar(self, s: str) -> int:
        st=[]
        seen=set()
        for char in s:
            if char not in seen:
                st.append(char)
                seen.add(char)
            elif char in st:
                st.remove(char)
        if st:
            first=st[0]
            return s.index(first)
        else:
            return -1
        