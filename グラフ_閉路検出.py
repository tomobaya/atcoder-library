"""
# グラフ_閉路検出

## 説明
与えられたグラフに閉路が存在するかどうかを調べ、その閉路に関する情報を取得する。
なお、閉路の有無だけなら無向グラフの場合は Union-Find で検出できる。


## 使われる問題
いろいろ

###########################################
## ライブラリ本体
"""

# Functional Graph 
# 全ての頂点の出次数が 1 になる有向グラフ。
# 連結成分ごとに閉路が必ず 1 つあり、それが終点となる。
G = [0, 2, 3, 6, 1, 3, 5]
v = 1 # 任意の 1 点から始めれば OK.
dist = dict()
dist[v] = 0
while G[v] not in dist:
  dist[G[v]] = dist[v] + 1
  v = G[v]
loop_start = G[v]
loop_size = len(dist) - dist[loop_start]
print(f"{loop_start=}, {loop_size=}")
# 復元する（計算量的に無理なら使わなくてよい）
result = list(dist)[dist[loop_start]:] # dict は追加順に並ぶので list 化して slice して大丈夫
print(result)

"""
### 無向グラフ 
参考 : ABC472-E https://atcoder.jp/contests/abc472/tasks/abc472_e
seen, result の 2 つの配列を管理するのがポイント。
* seen は既読チェック、False には戻さない
* result は 3 つの機能を持つ。
    1. 閉路復元 => 順序が必要、list で実現可
    2. 現在の探索経路上の訪問済み頂点を発見 => set の機能が必要 
  1, 2 両者を併せ持つために dict を用いる（追加順に並ぶのでここでは list のようにも使える）。
  ついでに
    3. 探索距離の記録
  ができる。
  なお、バックトラック時に頂点を削除する。
返り値は閉路長、閉路の開始点、閉路そのもの。閉路が見つからなければ None を返す。
計算量 O(N+M)（辞書操作は平均 O(1)）
"""
N = 9
G = [
  [],
  [2],          # 1
  [1, 3, 4],    # 2
  [2, 4],       # 3
  [2, 3, 5, 7], # 4
  [4, 6, 8],    # 5
  [5, 7],       # 6
  [4, 6],       # 7
  [5, 9],       # 8
  [8],          # 9
]
import sys
sys.setrecursionlimit(10**7)
seen = [False for _ in range(N+1)]
def dfs(graph, v, prev, seen, result):
  for v2 in graph[v]:  
    if seen[v2]:
      if v2 == prev: 
        continue # 無向グラフなので、DFS 木の中で親になる頂点は無視する
      if v2 in result: # 閉路検出
        length = result[v] - result[v2] + 1
        return length, v2, list(result)[result[v2]:] # 追加順に並んでるので slice が有効
      continue
    else:
      seen[v2] = True
      result[v2] = result[v] + 1
      ret = dfs(graph, v2, v, seen, result)
      if ret is not None:
        return ret
      del result[v2]
  return None

seen[1] = True
print(dfs(G, 1, -1, seen, {1:0}))

"""
### 有向グラフ
無向グラフより簡単。prev を使わないだけ。
"""
N = 6
G = [
  [],
  [2, 3], # 1
  [3],    # 2
  [4],    # 3
  [5],    # 4
  [6],    # 5
  [4],    # 6
]
import sys
sys.setrecursionlimit(10**7)
seen = [False for _ in range(N+1)]
def dfs(graph, v, seen, result):
  for v2 in graph[v]:  
    if seen[v2]:
      if v2 in result: # 閉路検出
        length = result[v] - result[v2] + 1
        return length, v2, list(result)[result[v2]:] # 追加順に並んでるので slice が有効
      continue
    else:
      seen[v2] = True
      result[v2] = result[v] + 1
      ret = dfs(graph, v2, seen, result)
      if ret is not None:
        return ret
      del result[v2]
  return None

seen[1] = True
print(dfs(G, 1, seen, {1:0}))
# おまけ、閉路がない場合の例
N = 6
G = [
  [],
  [2, 3], # 1
  [3],    # 2
  [4],    # 3
  [5],    # 4
  [6],    # 5
  [],    # 6
]
seen = [False for _ in range(N+1)]
seen[1] = True
print(dfs(G, 1, seen, {1:0}))
