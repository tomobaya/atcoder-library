"""
# グリッド_2次元累積和

## 説明
2次元累積和を求める。
また、それを利用して矩形範囲和を求める。

## 計算量
累積和配列の構築に O(W*H)
矩形範囲和は O(1)

空間計算量は O(W*H)

"""

# 2次元累積和の構築
def make_cum(A):
  h, w = len(A), len(A[0])
  cumA = [[0 for _ in range(w+1)] for _ in range(h+1)] # 0-index で渡され、内部的には 1-index で返す
  
  for i in range(1, h+1):
    for j in range(1, w+1):
      cumA[i][j] = cumA[i-1][j] + cumA[i][j-1] + A[i-1][j-1] - cumA[i-1][j-1]
        
  """
  for i in range(1, h+1):
    for j in range(1, w+1):
      print(cumA[i][j], end=" ")
    print("")
  """
  return cumA

# make_cum で作った cumA を利用して、
# 配列 A の (a, b) から (c, d) までの矩形範囲和を求める
# 座標は 0-index で指定し、両端を含む。（閉区間）
def square_sum(cumA, a, b, c, d):
  if (a > c) or (b > d):
    return 0

  """
  # 試しに範囲内を出力
  print("")
  for i in range(a, c+1):
    for j in range(b, d+1):
      print(A[i][j], end=" ")
    print("")
  """
  return cumA[c+1][d+1] - cumA[a][d+1] - cumA[c+1][b] + cumA[a][b]


H, W = 4, 5
A = [[0 for _ in range(W)] for _ in range(H)]
A[0] = [1,2,3,4,5]
A[1] = [4,6,3,2,8]
A[2] = [9,0,1,1,7]
A[3] = [8,7,5,3,2]

cum = make_cum(A)
print(square_sum(cum, 0, 0, 0, 0))
print(square_sum(cum, 0, 0, 2, 2))
print(square_sum(cum, 1, 3, 2, 4))
print(square_sum(cum, 2, 1, 2, 3))
print(square_sum(cum, 1, 1, 2, 3))
print(square_sum(cum, 0, 0, 3, 4))


