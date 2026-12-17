# Content Growth Lab · 内容运营分析与实验设计

面向内容运营求职的独立练习项目：用 Python 建立曝光→点击→完播/关注的指标口径，比较选题表现，并将分析转化为待验证的运营实验。

**数据声明：全部是模拟数据，没有接入字节跳动或任何平台内部数据，没有真实业务提升。**

## 快速运行

安装 Python 3.10 或以上版本，无需第三方库。在本目录执行：

```bash
python analyze.py
```

生成 240 条内容样本及 [分析报告](reports/analysis.md)。固定随机种子使同一环境运行结果可复现。模拟差异来自预设参数，用于验证流程，不代表对真实内容市场的发现。

## 业务问题

当运营目标为获取关注时，不能只按照点击率排序。需要同时观察关注转化与千次曝光关注，判断内容是否吸引了目标用户，再用实验验证改动。

## 数据字典

|字段|含义|
|---|---|
|content_id|内容编号，一行一篇|
|topic|选题类型|
|impressions|曝光次数|
|clicks|点击次数|
|completes|完播次数，点击后的独立模拟事件|
|follows|关注次数，点击后的独立模拟事件|

完播与关注是点击后的两个分支，不能把关注/完播解释为漏斗转化率。当前数据没有用户维度，无法计算去重人数或用户留存。

## 交付物

- `analyze.py`：模拟数据生成、基本一致性校验、加权指标汇总和报告生成。
- `data/content.csv`：可用 Excel 打开的样本明细。
- `reports/analysis.md`：指标、观察、实验与分析局限。
- `INTERVIEW.md`：简历描述和面试讲解提纲。

## 发布到 GitHub

在 GitHub 创建空仓库 `content-growth-lab`，然后在本目录执行以下命令，将 USERNAME 替换为自己的账号：

```bash
git init
git add .
git commit -m "Add content operations analysis portfolio"
git branch -M main
git remote add origin https://github.com/USERNAME/content-growth-lab.git
git push -u origin main
```

请只发布这个目录，避免把同级简历和私人文件上传。
