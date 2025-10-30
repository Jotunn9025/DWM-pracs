D=0.85
MAX_ITER=100

page_structure={
    'A':['B','C','D'],
    'B':['C','D'],
    'C':['A','D'],
    'D':['C']
}

page_rank={page:1/len(page_structure)for page in page_structure}

for i in range(MAX_ITER):
    old_rank=page_rank.copy()
    for page in page_rank:
        incoming_links=[p for p in page_structure if page in page_structure[p]]
        rank_sum=0
        for incoming_page in incoming_links:
            rank_sum+=old_rank[incoming_page]/len(page_structure[incoming_page])
        page_rank[page]=(1-D)+D*rank_sum

print(page_rank)