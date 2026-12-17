# Python アルゴリズム練習帳

`solve()` を実装し、テストで答え合わせする練習プロジェクトです。Python 3.10 以上と標準ライブラリだけで動きます。

## 始め方

1. ターミナルでこのプロジェクトのフォルダを開き、実装済みの線形探索をテストします。

   ```sh
   python3 -m unittest discover -v -k linear_search
   ```

2. `exercises/binary_search.py` を開き、関数の説明を読んで `raise NotImplementedError(...)` を自分の実装に置き換えます。
3. 二分探索のテストを実行し、`OK` が表示されるまで修正します。

   ```sh
   python3 -m unittest discover -v -k binary_search
   ```

4. 別の問題を試すときは、`-k` の後ろを下のファイル名（拡張子なし）に変えます。すべての問題を確認するときは `python3 -m unittest discover -v` を実行します。未実装の問題では `NotImplementedError` が出ます。

## 練習問題

上から順に進めると、探索、データ構造、グラフ、動的計画法を一通り練習できます。入力条件と戻り値は各ファイルの関数に書いてあります。

| 問題 | テーマ | 編集するファイル |
| --- | --- | --- |
| 線形探索（実装例） | 探索 | [linear_search.py](exercises/linear_search.py) |
| 階乗を求める（実装例） | 反復計算 | [factorial.py](exercises/factorial.py) |
| 最大公約数を求める（実装例） | ユークリッドの互除法 | [euclidean_algorithm.py](exercises/euclidean_algorithm.py) |
| 最初に現れる位置を探す | 二分探索 | [binary_search.py](exercises/binary_search.py) |
| 一度だけ現れる最初の文字 | 辞書 | [first_unique.py](exercises/first_unique.py) |
| 括弧の対応を調べる | スタック | [valid_brackets.py](exercises/valid_brackets.py) |
| 重なる区間をまとめる | ソート | [merge_intervals.py](exercises/merge_intervals.py) |
| 連続部分配列の最大和 | 走査・動的計画法 | [max_subarray.py](exercises/max_subarray.py) |
| 迷路の最短距離 | 幅優先探索 | [shortest_grid_path.py](exercises/shortest_grid_path.py) |
| 硬貨の最小枚数 | 動的計画法 | [min_coins.py](exercises/min_coins.py) |

<details>
<summary>行き詰まったときのヒント</summary>

- **二分探索**　目的の値以上になる最初の位置まで範囲を絞り、その位置に目的の値があるか確認します。
- **最初に一度だけ現れる文字**　先に文字ごとの出現回数を数え、次に元の文字列を左から見ます。
- **括弧の対応**　閉じ括弧に出会ったとき、一番最近の未対応の開き括弧を確認します。
- **区間の統合**　開始点で並べると、新しい区間が重なるかどうかは直前の統合済み区間と比べれば判断できます。
- **連続部分配列の最大和**　各位置で「ここから始める」と「直前までの部分配列に続ける」を比べます。
- **迷路の最短距離**　始点から近いマスをキューで順に調べ、すでに訪れたマスを記録します。
- **硬貨の最小枚数**　金額 0 から順に、各金額について「最後にどの硬貨を使うか」を考えます。

</details>

テストケースは [tests/test_algorithms.py](tests/test_algorithms.py) で確認できます。実行時間の制約がある問題では、テストに通った後で計算量も確認してみてください。
