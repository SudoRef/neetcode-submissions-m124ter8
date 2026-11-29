class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ""

        s_map = defaultdict(int)
        t_map = defaultdict(int)
        
        for ch in t:
            t_map[ch]+=1
        l,r = 0,0
        target = len(t_map)
        have = 0

        ans = [-1,-1]
        curr = float('inf')
        # ZODYXAZV, XYZ
        # 
        while r < len(s):
            s_map[s[r]] += 1
            if s[r] in t_map and t_map[s[r]] == s_map[s[r]]:
                have+=1
            while have == target:
                if r - l + 1 < curr:
                    ans = [l,r+1]
                    curr = r - l + 1
                
                if s[l] in t_map and t_map[s[l]] == s_map[s[l]]:
                    have-=1
                s_map[s[l]]-=1
                if s_map[s[l]] == 0:
                    del s_map[s[l]]
                l+=1
            r+=1
        return s[ans[0]:ans[1]]
