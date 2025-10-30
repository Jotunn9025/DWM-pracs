data=[2,5,7,9,12,12,45,12,54,24,45,97,25,12,55,32,30,10,54,60,21]

k=3
max_iter=100
cluster=[[data[i]]for i in range(0,k)]
print(cluster)

for i in range(max_iter):
    old_cluster=cluster.copy()
    cluster=[[] for i in range(0,k)]
    for num in data:
        min=float('infinity')
        index=-1    
        for j in range(k):
            centroid_k=sum(old_cluster[j])/len(old_cluster[j]) if old_cluster[j]!=[] else 0
            if(abs(centroid_k-num))<min:
                min=abs(centroid_k-num)
                index=j
        cluster[index].append(num)
    if cluster==old_cluster:
        break
    print(f"ITeration {i}:{cluster}")


for i in range(k):
    centroid=sum(cluster[i])/len(cluster[i]) if cluster[i]!=[] else 0
    
    print(f"Cluster {i+1} Size:{len(cluster[i])}\n{cluster[i]}\nCentroid:{centroid}\n")
    