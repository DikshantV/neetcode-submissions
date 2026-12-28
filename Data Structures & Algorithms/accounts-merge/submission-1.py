class UnionFind:
    def __init__(self, n):
        self.parent = [i for i in range(n)]
        self.rank = [1] * n
    

    def find(self, n):
        if n != self.parent[n]:
            self.parent[n] = self.parent[self.parent[n]]
        return self.parent[n]

    def union(self, n1, n2):
        p1, p2 = self.find(n1), self.find(n2)
        if p1 == p2:
            return False

        if self.rank[p1] > self.rank[p2]:
            self.parent[p2] = p1
            self.rank[p1] += self.rank[p2]
        else:
            self.parent[p1] = p2
            self.rank[p2] += self.rank[p1]
        return True

class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        uf = UnionFind(len(accounts))
        emailToAccount = {}

        for i, account in enumerate(accounts):
            for email in account[1:]:
                if email in emailToAccount:
                    uf.union(i, emailToAccount[email])
                else:
                    emailToAccount[email] = i

        emailGroup = defaultdict(list) # index of accounts -> list of emails
        for email, i in emailToAccount.items():
            leader = uf.find(i)
            emailGroup[leader].append(email)

        result = []

        for i, emails in emailGroup.items():
            name = accounts[i][0]
            result.append([name] + sorted(emailGroup[i]))

        return result