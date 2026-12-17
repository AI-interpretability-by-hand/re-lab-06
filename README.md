# 06 · A perfect probe with no steering effect

**探针分对了全部样本，干预却无效**

[教材 · Read the chapter](https://ai-interpretability-by-hand.chris02.chatgpt.site/#06) · Python 3.12 · Standard library · 标准库

线性探针把八个样本全分对了。沿着它的法向量挪动一个单位，两个候选词的分差仍和原来一样。

A linear probe gets all eight labels right. Moving one unit along its normal leaves the gap between the two candidate logits unchanged.

## 练习 · Exercise

打开 `lab.py`，找到 `# TODO gap_change`。给每个隐藏状态加单位方向，取第一坐标变化的样本均值。 将 `todo("gap_change")` 替换为你的表达式。

Find `# TODO gap_change` in `lab.py`. Add a unit direction to each state and average the change of the first coordinate. Replace `todo("gap_change")` with your expression.

## 运行 · Run

从本仓库的根目录运行。练习起点会显示 `NotImplementedError`，补全代码后即可计算并测试。

Run inside this repository. The starter raises `NotImplementedError` until you fill in the marked expression.

```bash
uv sync --locked
uv run --locked python lab.py
uv run --locked python -m unittest -v
```

## 改一个条件 · Change one factor

比较读出准确率最高与干预幅度最大的方向。

Which directions lead in accuracy and in intervention size?

## 版本 · Revisions

Git 练习仓用 `start` 和 `solution` 两个标签。导入器已建立 `student` 分支。比较时可以留在当前分支。若用 ZIP 解压，请直接比较两个版本里的 `lab.py`。

Git users can inspect the two tags while staying on their current branch. The importer starts you on `student`. For ZIP snapshots, compare `lab.py` in each version.

```bash
git diff start solution -- lab.py
git diff solution -- lab.py
```
