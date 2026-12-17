# コミットメッセージの書き方

1. **件名に対象と変更内容を書く。** 既存の履歴に合わせて英語で書き、`Add`、`Fix`、`Document` などの動詞から始める。たとえば、`Update tests` より `Test prime number boundary cases` の方が、履歴から対象を探しやすい。
2. **本文は背景を残すときに使う。** 件名のあとに空行を入れ、変更の理由、仕様上の判断、確認結果のうち、あとで読み返すときに役立つものを書く。テスト結果には実際に確認した内容を書く。

## このリポジトリでの例

| 変更内容 | 件名 |
| --- | --- |
| 素数判定の実装とテストを追加 | `Add prime number detection and tests` |
| README の練習問題一覧に階乗を追加 | `List factorial in the README exercises` |
| 最大公約数で両方が 0 のケースをテスト | `Test the zero-input case for the Euclidean algorithm` |
