# class myUninonFind:
#     def __init__(self, length):
#         self.parents = [ i for i in range(length)]

#     def find(self,indx):
#         jumps = 0
#         while self.parents[indx] != indx:
#             jumps +=1
#             indx = self.parents[indx]
#         return indx,jumps

#     def union(self,indx1,indx2):
#         parent1,jumps1 = self.find(indx1)
#         parent2,jumps2 = self.find(indx2)

#         if jumps1 < jumps2:
#             self.parents[indx2] = parent1
#         else:
#             self.parents[indx1] = parent2

    

# class myUninonFind:
#     def __init__(self, length):
#         self.parents = [ i for i in range(length)]

#     def find(self,indx):
#         if self.parents[indx] != indx:
#             return self.find(parents[indx])
#         return indx

#     def union(self,indx1,indx2):
#         self.parents[indx1] = indx2


# class Solution:
#     def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
#         #clasic join no me acuerdo

#         uf = myUninonFind(len(s))

#         for i,j in pairs:
#             uf.union(i,j)
#             print(uf.parents)

#         return s  
#----------------------------------------------------------

class DSU:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x: int) -> int:
        parent = self.parent
        while parent[x] != x:
            parent[x] = x = parent[parent[x]]
        return x

    def union(self, x: int, y: int) -> None:
        x, y = self.find(x), self.find(y)
        if x == y:
            return
        if self.rank[x] < self.rank[y]:
            x, y = y, x
        self.parent[y] = x  # lower tree goes under the higher one
        if self.rank[x] == self.rank[y]:
            self.rank[x] += 1


class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        dsu = DSU(len(s))
        for x, y in pairs:
            dsu.union(x, y)

        root = list(map(dsu.find, range(len(s))))  # root[i]: the root of i's group
        letters = defaultdict(list)  # letters[root]: the letters of its group
        for r, ch in zip(root, s):
            letters[r].append(ch)
        for chars in letters.values():
            chars.sort(reverse=True)  # the smallest letter ends on top
        return ''.join(letters[r].pop() for r in root)