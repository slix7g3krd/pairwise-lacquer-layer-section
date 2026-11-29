# pairwise-lacquer-layer-section

## 领域

游戏、图形与多媒体

## 主题

剔犀漆盒断面的行触发与层数聚类

## 说明

层界按行触发相位校准、剖面按掠射多曝光融合、层数按深度梯度聚类。

初始状态下 `imaging/lacquer.py` 中所有函数抛出 `NotImplementedError`，测试全部失败。
修复实现后运行：

```bash
python -m pytest -q
```

期望全部通过。
