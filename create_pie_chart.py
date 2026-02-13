import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm

# 日本語フォントの設定（macOSの場合）
plt.rcParams['font.family'] = 'Hiragino Sans'  # macOS用
# もしエラーが出る場合は、以下をコメントアウトして試してください
# plt.rcParams['font.family'] = 'Arial Unicode MS'

# CSVファイルの読み込み
df = pd.read_csv('課題3.csv', encoding='utf-8')

# 所属ごとの参加数を集計
affiliation_counts = df['所属'].value_counts()

# 円グラフの作成
fig, ax = plt.subplots(figsize=(10, 8))

# 円グラフを描画（パーセンテージラベル付き）
colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A', '#98D8C8', '#F7DC6F']
wedges, texts, autotexts = ax.pie(
    affiliation_counts.values,
    labels=affiliation_counts.index,
    autopct='%1.1f%%',  # パーセンテージラベル
    startangle=90,
    colors=colors[:len(affiliation_counts)],
    textprops={'fontsize': 12, 'fontweight': 'bold'}
)

# パーセンテージラベルのスタイルを調整
for autotext in autotexts:
    autotext.set_color('white')
    autotext.set_fontsize(11)
    autotext.set_fontweight('bold')

# タイトルの設定
ax.set_title('所属ごとの参加数', fontsize=16, fontweight='bold', pad=20)

# 凡例の追加（より詳細な情報を表示）
legend_labels = [f'{label}: {count}人' for label, count in zip(affiliation_counts.index, affiliation_counts.values)]
ax.legend(wedges, legend_labels, title='所属別内訳', loc='center left', bbox_to_anchor=(1, 0, 0.5, 1))

# グラフを画像として保存
plt.tight_layout()
plt.savefig('所属別参加数_円グラフ.png', dpi=300, bbox_inches='tight')
print('グラフを「所属別参加数_円グラフ.png」として保存しました。')

# グラフを閉じる（次のグラフの準備）
plt.close()

# ============================================
# 棒グラフ：所属ごとの平均スコア、最高点、最低点
# ============================================

# 所属ごとの統計を計算
affiliation_stats = df.groupby('所属')['スコア'].agg(['mean', 'max', 'min']).round(1)
affiliation_stats.columns = ['平均スコア', '最高点', '最低点']

# 棒グラフの作成
fig2, ax2 = plt.subplots(figsize=(12, 8))

# x軸の位置を設定
x = range(len(affiliation_stats.index))
width = 0.25  # 棒の幅

# 各統計値の棒グラフを描画
bars1 = ax2.bar([i - width for i in x], affiliation_stats['平均スコア'], 
                width, label='平均スコア', color='#4ECDC4', alpha=0.8)
bars2 = ax2.bar(x, affiliation_stats['最高点'], 
                width, label='最高点', color='#45B7D1', alpha=0.8)
bars3 = ax2.bar([i + width for i in x], affiliation_stats['最低点'], 
                width, label='最低点', color='#FF6B6B', alpha=0.8)

# x軸のラベルを設定
ax2.set_xlabel('所属', fontsize=14, fontweight='bold')
ax2.set_ylabel('スコア', fontsize=14, fontweight='bold')
ax2.set_title('所属ごとのスコア統計（平均・最高・最低）', fontsize=16, fontweight='bold', pad=20)
ax2.set_xticks(x)
ax2.set_xticklabels(affiliation_stats.index, fontsize=12)

# 凡例を追加
ax2.legend(fontsize=12, loc='upper right')

# グリッドを追加（見やすくするため）
ax2.grid(axis='y', alpha=0.3, linestyle='--')

# 各棒の上に値を表示
for bars in [bars1, bars2, bars3]:
    for bar in bars:
        height = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.1f}',
                ha='center', va='bottom', fontsize=10, fontweight='bold')

# y軸の範囲を設定（見やすくするため）
ax2.set_ylim(0, max(affiliation_stats['最高点']) * 1.15)

# グラフを画像として保存
plt.tight_layout()
plt.savefig('所属別スコア統計_棒グラフ.png', dpi=300, bbox_inches='tight')
print('グラフを「所属別スコア統計_棒グラフ.png」として保存しました。')

# グラフを閉じる
plt.close()

print('\nすべてのグラフの生成が完了しました！')






