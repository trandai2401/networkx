# Chay ca kiem thu voi nhieu PYTHONHASHSEED (moi gia tri mot tien trinh), moi tien trinh 200 trang thai ngau nhien
import subprocess, sys, os
from concurrent.futures import ThreadPoolExecutor
CODE='''
import sys,random; sys.path.insert(0,"/w"); import networkx as nx
h=0
for i in range(200):
    random.seed(i); G=nx.karate_club_graph(); G.add_node("isolated")
    h+={"isolated"} not in nx.community.infomap_communities(G)
print(h)
'''
def f(s): return s,int(subprocess.run([sys.executable,"-c",CODE],env={**os.environ,"PYTHONHASHSEED":str(s)},capture_output=True,text=True,check=True).stdout)
with ThreadPoolExecutor(8) as ex: r=list(ex.map(f,range(400)))
bad=[(s,h) for s,h in r if h]
print("so hash seed co hong:",len(bad),"/",len(r)," tong lan hong:",sum(h for _,h in r),"/",200*len(r)); print(bad[:20])
