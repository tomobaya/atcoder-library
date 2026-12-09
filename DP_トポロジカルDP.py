"""
# DP_トポロジカルDP

## 説明
トポロジカルソートの動きを利用した DP。
DP の使用条件「1. トポロジカルな順序性がある」はグラフにおいても成立する。
特に DAG （Directed (有向), Acyclic(循環を持たない), Graph）の場合。

トポロジカルソート同様、処理し終えた辺を消していき
入次数が 0 になった頂点をキューに入れていく。

なんとなくのイメージ。他の探索アルゴリズムとの比較。
* BFS
    距離の短い順に入れる。FIFO の性質により常に距離の短い順に確定する。
* ダイクストラ法
    辺によってコストに差があるので BFS と同じでは順序がおかしくなる。
    なので heapq などを使って並び順を整えてやることで常に距離の短い順に確定できる。
    なお、辺のコストが負だと使えない。
* DAG 
    要は上2つと同じことをするが、順序の決め方をトポロジカル的にする。 
    入次数 0 の頂点から優先的に処理していく。
    入次数 0 = 誰からも参照されていない = 制約を受けておらず次の選択候補となる
    遷移元の処理が完了しており、これによりその頂点の値も確定できる状態でもある。

### 使用時のポイント
* DAG でないグラフでも工夫して DAG に変えられないか考えてみること
* キューに入れる・入れないと、遷移できる・できないは別個に考える。
    * 遷移できない点であってもキューには機械的に入次数 0 の頂点を入れるし、
      入次数を 1 減らす処理は行う。
    * 一方、答えの計算時には遷移できない点の処理は行わない場合がある。
* seen は不要なことが多い。代わりに入次数で判定する。
* 数字が大きくなるように辿っていくタイプの問題は結構な確率でトポロジカル DP。

なお、ライブラリは別ファイル DP_トポロジカルDP.py として独立させた。

## 計算量
時間計算量 O(N+M)
空間計算量 O(N+M)

各頂点は 1 回ずつキューに入り、各有向辺も 1 回ずつ処理される。
これに DP の遷移処理の計算量が掛かる。


## 使われる問題
### Next DP Contest B
https://atcoder.jp/contests/ndpc/tasks/ndpc2026_b
基本問題。経路数。

### EDPC G
https://atcoder.jp/contests/dp/tasks/dp_g
基本問題。最長経路。

### ABC188 E
https://atcoder.jp/contests/abc188/tasks/abc188_e
頂点番号によるトポロジカル順

### ABC037 D
https://atcoder.jp/contests/abc037/tasks/abc037_d 
マスの値によるトポロジカル順

### AWC0072 D
https://atcoder.jp/contests/awc0072/tasks/awc0072_d
余計な辺を除去し、
先に DAG 化してからトポロジカル DP を行う。

### ABC335 E （難）
https://atcoder.jp/contests/abc335/tasks/abc335_e
頂点を集約し、
先に DAG 化してからトポロジカル DP を行う。  

### ABC224-E （難）
https://atcoder.jp/contests/abc224/tasks/abc224_e
このテンプレは使わない。DAG 的な性質を利用する。

### ABC486 E （難）
https://atcoder.jp/contests/abc486/tasks/abc486_e
このテンプレは使わない。DAG 的な性質を利用する。


########################################################
# サンプルコード（特定の問題を AC するコードではない。コピペ用。）
"""
from collections import deque
# グラフ+逆グラフ作成 (必要ならば DAG にする加工をする)
N, M = map(int, input().split())
G = [set() for _ in range(N+1)]
rG = [set() for _ in range(N+1)]
for _ in range(M):
  u, v = map(int, input().split())
  G[u].add(v)
  rG[v].add(u)
# 入次数 0 の頂点を初期キューに追加
que = deque([])
for i in range(1, N+1):
  if not rG[i]:
    que.append(i)
# 答えを求めるための情報を dp 配列に持たせる
# ※ 初期キューと DP の初期値は別個に考える
# ※ 到達不能を表す値も問題によって変える
#        例: 経路数なら 0、最短経路なら INF、最長経路なら -INF など
#     ※ 到達不能状態からの遷移を除外する必要があるかも確認する。
#        経路数の加算など、除外しなくても結果に影響しない場合もある。
dp = [-1 for _ in range(N+1)]
dp[1] = 1
# 探索部分
while que:
  v = que.popleft()
  for v2 in G[v]:
    if dp[v] != -1: # 到達不能頂点からの遷移は DP 配列に反映させない
      dp[v2] = max(dp[v2], dp[v] + 1)
    rG[v2].remove(v) # 一方、条件を満たさないときも調べた辺はちゃんと切る必要がある
    if not rG[v2]:
      que.append(v2)
print(dp[N])
