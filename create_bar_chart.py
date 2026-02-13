import pandas as pd
import matplotlib.pyplot as plt

# 日本語フォントの設定（macOSの場合）
plt.rcParams['font.family'] = 'Hiragino Sans'  # macOS用
# もしエラーが出る場合は、以下をコメントアウトして試してください
# plt.rcParams['font.family'] = 'Arial Unicode MS'

# CSVファイルの読み込み
df = pd.read_csv('課題3.csv', encoding='utf-8')

# 所属ごとの統計を計算（平均スコア、最高点、最低点）
affiliation_stats = df.groupby('所属')['スコア'].agg(['mean', 'max', 'min']).round(1)
affiliation_stats.columns = ['平均スコア', '最高点', '最低点']

# 棒グラフの作成
fig, ax = plt.subplots(figsize=(12, 8))

# x軸の位置を設定
x = range(len(affiliation_stats.index))
width = 0.25  # 棒の幅

# 各統計値の棒グラフを描画
bars1 = ax.bar([i - width for i in x], affiliation_stats['平均スコア'], 
               width, label='平均スコア', color='#4ECDC4', alpha=0.8)
bars2 = ax.bar(x, affiliation_stats['最高点'], 
               width, label='最高点', color='#45B7D1', alpha=0.8)
bars3 = ax.bar([i + width for i in x], affiliation_stats['最低点'], 
               width, label='最低点', color='#FF6B6B', alpha=0.8)

# x軸のラベルを設定
ax.set_xlabel('所属', fontsize=14, fontweight='bold')
ax.set_ylabel('スコア', fontsize=14, fontweight='bold')
ax.set_title('所属ごとのスコア統計（平均・最高・最低）', fontsize=16, fontweight='bold', pad=20)
ax.set_xticks(x)
ax.set_xticklabels(affiliation_stats.index, fontsize=12)

# 凡例を追加
ax.legend(fontsize=12, loc='upper right')

# グリッドを追加（見やすくするため）
ax.grid(axis='y', alpha=0.3, linestyle='--')

# 各棒の上に値を表示
for bars in [bars1, bars2, bars3]:
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.1f}',
                ha='center', va='bottom', fontsize=10, fontweight='bold')

# y軸の範囲を設定（見やすくするため）
ax.set_ylim(0, max(affiliation_stats['最高点']) * 1.15)

# グラフを画像として保存
plt.tight_layout()
plt.savefig('所属別スコア統計_棒グラフ.png', dpi=300, bbox_inches='tight')
print('グラフを「所属別スコア統計_棒グラフ.png」として保存しました。')

# グラフを閉じる
plt.close()

print('棒グラフの生成が完了しました！')

