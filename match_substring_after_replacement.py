class Solution:
    def matchReplacement(self, s, sub, mappings):
        graph={}
        for a,b in mappings:
            graph.setdefault(a,set()).add(b)

        reachable={}
        def can_match(a,b):
            if a==b:
                return True
            if a not in reachable:
                seen={a}
                stack=[a]
                while stack:
                    x=stack.pop()
                    for y in graph.get(x,()):
                        if y not in seen:
                            seen.add(y)
                            stack.append(y)
                reachable[a]=seen
            return b in reachable[a]

        for i in range(len(s)-len(sub)+1):
            if all(can_match(sub[j],s[i+j]) for j in range(len(sub))):
                return True
        return False
