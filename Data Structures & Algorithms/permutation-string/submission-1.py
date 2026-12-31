class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        for l in range(len(s2)):
            r = l + len(s1)
            charSet1 = "".join(sorted(s1))
            charSet2 = "".join(sorted(s2[l:r]))
            if charSet1 == charSet2:
                return True
            else:
                res = False
        return res
                

        # for i in range(len(s2)):
        #     charSet = set(s1)
        #     if s2[i] in charSet:
        #         charSet.remove(s2[i])
        #         count = 0
        #         j = i + 1
        #         print(charSet)
        #         while(count < len(charSet)):
        #             print(s2[j])
        #             if s2[j] not in charSet:
        #                 res = False
        #             else:
        #                 charSet.remove(s2[j])
        #                 return True
        #             j += 1
        #             count += 1
        
        # return res

                    
       