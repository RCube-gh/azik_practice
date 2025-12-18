# azik練習用簡易スクリプト

Google Japanese Inputのローマ字テーブルを読み、動的計画法で最適な入力を探索する。入力はひらがなのみ。


## 環境変数の設定
ローマ字テーブルのパスを環境変数に入れる

```cmd
set ROMAN_TABLE_PATH=C:\path\to\your_table.txt
```

```powershell
$env:ROMAN_TABLE_PATH = "C:\path\to\your_table.txt"
```

```bash
export ROMAN_TABLE_PATH=./your_table.txt
```


## 実行

```powershell
python main.py
```

Original String: こんにちは # ←　「こんにちは」と入力\\
✅ kl nt ha  (keystrokes: 6)


Original String: exit  # ← 「exit」で終了

