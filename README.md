[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/nyolyeh/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/nyolyeh/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

# tiny-checkers-01

一个用 Python 3.13 标准库实现的确定性英式跳棋引擎。单文件 `main.py` 通过 `MAKEFUN_ENV_URL` 连接裁判。

32 位位棋盘生成着法。引擎按节点数迭代加深，采用主变搜索、置换表和历史启发。静态搜索走完强制吃子才估分，并考虑 40 个无吃子半步与 400 个总半步的裁定。估值考虑兵王、中心、推进、后排守卫、机动性与兑子。

搜索进入残局后，从规则逆推单王对单王和双王对单王。计入当前无吃子半步，胜着优先缩短到决定性吃子或封锁的距离。吃子进入残局表覆盖的局面时，计数重置。接近总半步上限时由原搜索直接裁定。残局表在进程内首次用到时建立，消耗的节点计入当步预算。残局表未给出结果时，三至四子全王的非对称残局另外用小型整数模型估值。模型结合双方几何距离、行棋方和剩余判和时间。

整个 trial 最多搜索 36,000,000 节点，每步最多 36,000。各局平分剩余预算，单局额度上限为 2,250,000，未用额度留给后续各局。局内为每个可能的剩余回合保留 2,048 节点，唯一着零搜索。第一层未搜完时按快速估值选步。

多选着的 stderr 字段依次是着法、估值、完成深度和实用节点。
