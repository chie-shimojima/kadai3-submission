import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# 日本語フォントの設定（macOSの場合）
plt.rcParams['font.family'] = 'Hiragino Sans'  # macOS用
# もしエラーが出る場合は、以下をコメントアウトして試してください
# plt.rcParams['font.family'] = 'Arial Unicode MS'

# CSVファイルの読み込み
df = pd.read_csv('課題3.csv', encoding='utf-8')

# スコアデータを取得
scores = df['スコア'].values

# 統計情報を計算
mean_score = np.mean(scores)
median_score = np.median(scores)
std_score = np.std(scores)
min_score = np.min(scores)
max_score = np.max(scores)

# 適切なビン数を計算（スコアの範囲に基づいて）
score_range = max_score - min_score
# スコアの範囲が25（70-95）なので、ビン数を15-20程度に設定
bins = np.arange(min_score - 0.5, max_score + 1.5, 2)  # 2点刻みのビン

# ヒストグラムの作成
fig, ax = plt.subplots(figsize=(12, 8))

# ヒストグラムを描画
n, bins_edges, patches = ax.hist(
    scores,
    bins=bins,
    color='#4ECDC4',
    alpha=0.7,
    edgecolor='black',
    linewidth=1.2
)

# 平均値と中央値を縦線で表示
ax.axvline(mean_score, color='#FF6B6B', linestyle='--', linewidth=2, 
           label=f'平均値: {mean_score:.1f}', alpha=0.8)
ax.axvline(median_score, color='#45B7D1', linestyle='--', linewidth=2, 
           label=f'中央値: {median_score:.1f}', alpha=0.8)

# タイトルとラベルの設定
ax.set_xlabel('スコア', fontsize=14, fontweight='bold')
ax.set_ylabel('参加者数', fontsize=14, fontweight='bold')
ax.set_title('全参加者のスコア分布', fontsize=16, fontweight='bold', pad=20)

# グリッドを追加（見やすくするため）
ax.grid(axis='y', alpha=0.3, linestyle='--')

# 凡例を追加
ax.legend(fontsize=12, loc='upper right')

# x軸の目盛りを設定（整数値）
ax.set_xticks(np.arange(min_score, max_score + 1, 5))

# 統計情報をテキストで表示
stats_text = f'統計情報:\n平均: {mean_score:.2f}\n中央値: {median_score:.1f}\n標準偏差: {std_score:.2f}\n最小値: {min_score}\n最大値: {max_score}'
ax.text(0.02, 0.98, stats_text, transform=ax.transAxes,
        fontsize=11, verticalalignment='top',
        bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

# 各ビンの上に値を表示（見やすくするため）
for i, (count, patch) in enumerate(zip(n, patches)):
    if count > 0:
        ax.text(patch.get_x() + patch.get_width()/2., count,
                f'{int(count)}',
                ha='center', va='bottom', fontsize=10, fontweight='bold')

# グラフを画像として保存
plt.tight_layout()
plt.savefig('全参加者スコア分布_ヒストグラム.png', dpi=300, bbox_inches='tight')
print('グラフを「全参加者スコア分布_ヒストグラム.png」として保存しました。')

# グラフを閉じる
plt.close()

print('ヒストグラムの生成が完了しました！')
print(f'\n統計情報:')
print(f'  平均値: {mean_score:.2f}')
print(f'  中央値: {median_score:.1f}')
print(f'  標準偏差: {std_score:.2f}')
print(f'  最小値: {min_score}')
print(f'  最大値: {max_score}')

