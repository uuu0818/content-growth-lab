"""内容运营分析练习。仅使用固定种子的模拟数据；无第三方依赖。"""
import csv
import random
from pathlib import Path
from collections import defaultdict

ROOT = Path(__file__).resolve().parent


def main():
    rng = random.Random(42)
    (ROOT / 'data').mkdir(exist_ok=True)
    (ROOT / 'reports').mkdir(exist_ok=True)
    rows = []
    for i in range(240):
        topic = ['工具教程', '案例拆解', '行业资讯'][i % 3]
        impressions = rng.randint(1500, 18000)
        clicks = sum(rng.random() < {'工具教程': .065, '案例拆解': .052, '行业资讯': .042}[topic] for _ in range(impressions))
        completes = sum(rng.random() < .48 for _ in range(clicks))
        follows = sum(rng.random() < {'工具教程': .032, '案例拆解': .048, '行业资讯': .018}[topic] for _ in range(clicks))
        rows.append(dict(content_id=f'C{i+1:03}', topic=topic, impressions=impressions, clicks=clicks, completes=completes, follows=follows))
    with (ROOT / 'data/content.csv').open('w', encoding='utf-8-sig', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    groups = defaultdict(lambda: defaultdict(int))
    for row in rows:
        assert 0 <= row['follows'] <= row['clicks'] <= row['impressions']
        assert 0 <= row['completes'] <= row['clicks']
        for metric in ['impressions', 'clicks', 'completes', 'follows']:
            groups[row['topic']][metric] += row[metric]
    lines = ['# 内容运营分析报告', '', '> 全部数据由模拟机制生成，差异由预设参数产生，不能作为真实市场结论或业务业绩。', '', '## 指标口径', '', 'CTR = 点击 / 曝光；完播率 = 完播 / 点击；关注转化率 = 关注 / 点击；千次曝光关注 = 关注 / 曝光 × 1000。各组比率采用总量相除，避免直接平均单篇比率。', '', '|选题|曝光|点击|CTR|完播率|关注转化率|千次曝光关注|', '|---|---:|---:|---:|---:|---:|---:|']
    for topic, g in groups.items():
        lines.append(f"|{topic}|{g['impressions']}|{g['clicks']}|{g['clicks']/g['impressions']:.2%}|{g['completes']/g['clicks']:.2%}|{g['follows']/g['clicks']:.2%}|{1000*g['follows']/g['impressions']:.2f}|")
    winner = max(groups, key=lambda t: groups[t]['follows']/groups[t]['impressions'])
    lines += ['', '## 待验证假设', '', f'模拟样本中，{winner}的千次曝光关注最高。可提出该选题更适合拉新这一假设，但不能推断因果。实际数据还需控制投放、作者、发布时间及用户构成。', '', '## 下一轮实验', '', '在同类选题内对标题方案进行用户级随机分流，保持素材、投放与展示位置一致。主指标为点击率，护栏指标为完播率、负反馈率；记录用户 ID 的匿名标识并处理重复曝光。实验前约定最小可检测差异、显著性水平、样本量及完整周期，避免中途看到上涨就停。', '', '## 局限与下一步', '', '本项目没有真实用户、留存、成本或负反馈数据，不计算 ROI 或声称提升。真实落地时先完成埋点验收、异常流量排查和用户分群，再决定是否扩大实验。']
    (ROOT / 'reports/analysis.md').write_text('\n'.join(lines), encoding='utf-8')
    print('Generated data/content.csv and reports/analysis.md (synthetic data).')


if __name__ == '__main__':
    main()
