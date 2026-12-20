# 每周一个计算机小知识 · CS Weekly

> 给**爱好者**的计算机常识课：不懂算法没关系，会开机就能读。
> 每周一期：讲清一个「天天在用但说不明白」的东西 + 一个动手小挑战。

🔗 在线讲义：<https://kinghihido.github.io/cs-weekly/>

---

## 定位（重要）

这不是程序员培训，也不打算教你刷题。

- ✅ 讲硬件怎么分工、软件为什么这么设计、电脑坏了怎么判断
- ✅ 每期都有能在浏览器里点的小演示，看完就有体感
- ✅ 挑战以「观察 + 10 行以内代码」为主，零基础能做
- ❌ 不推导复杂数学，不要求手写算法 —— 那些交给 AI

**为什么还值得学？** 因为 AI 能替你写代码，但替不了你「把问题说清楚」。
懂结构、会看资源在哪儿排队、能读懂报错最后一行 —— 这三件事决定你用 AI 的效率。

## 期数索引

| # | 主题 | 一句话 | 讲义 | 挑战 |
| --- | --- | --- | --- | --- |
| 01 | 你的代码是怎么跑起来的 | CPU / 内存 / 硬盘怎么分工，一行 `print` 走完六站 | [week-01](week-01/README.md) | [Lv1-3](week-01/CHALLENGE.md) |
| 02 | 你的密码，网站到底怎么存的 | 指纹（哈希）、加盐、慢哈希，以及为什么网站只能让你「重置密码」 | [week-02](week-02/README.md) | [Lv1-3](week-02/CHALLENGE.md) |
| 03 | 一个网址，从按下回车到看见页面 | DNS / 握手 / HTTP / CDN / 渲染，把打开网页的 0.4 秒拆成五段 | [week-03](week-03/README.md) | [Lv1-3](week-03/CHALLENGE.md) |
| 04 | SSD 为什么快 | 顺序 30 倍、随机 2000 倍：寻道延迟、并行收银台、块擦除与 TRIM | [week-04](week-04/README.md) | [Lv1-3](week-04/CHALLENGE.md) |
| 05 | 程序为什么会崩 | 闪退 / 被处决 / 蓝屏三种关门姿势，五种常见死法与操作系统四步收尸 | [week-05](week-05/README.md) | [Lv1-3](week-05/CHALLENGE.md) |
| 06 | 操作系统到底在干什么 | 它是不干活的大管家：时间片调度、虚拟内存、文件系统与设备驱动 | [week-06](week-06/README.md) | [Lv1-3](week-06/CHALLENGE.md) |
| 07 | 显卡与 AI 训练 | 画图的手怎么算起了 AI：并行、显存、精度、训练与推理 | [week-07](week-07/README.md) | [Lv1-3](week-07/CHALLENGE.md) |

后续候选：Wi-Fi 为什么会慢、浏览器是怎么工作的、鼠标和键盘是怎么把动作告诉电脑的。
想听哪个，开 Issue 投票。

## 快速开始

```bash
git clone https://github.com/kinghihido/cs-weekly.git
cd cs-weekly
```

本期讲义有两种读法：

1. **直接看网页**：双击 `index.html`（内含三个可点击的小演示，不需要联网、不需要服务器，所有计算在浏览器本地完成）。
2. **看 Markdown 版**：[`week-07/README.md`](week-07/README.md)。

## 本期速览（Week 07）

| 概念 | 一句话记住 |
| --- | --- |
| 核心句 | AI 训练就是海量、重复、简单的乘加运算 —— 正好是显卡「人海战术」的老本行 |
| CPU vs GPU | CPU 是几个博学的教授（强、会指挥）；GPU 是几千个小学生（多、只会算同类题） |
| 并行 | 同一时刻干很多同类小事；GPU 把海量简单题分给几千只手同时算 |
| 分工 | CPU 当总指挥（准备数据、调度），GPU 当计算大队（埋头猛算） |
| 显存是什么 | 显卡自带的高速内存，和内存条两码事；模型参数必须装进去才够得着 |
| 显存公式 | 参数量 × 每参数字节 ÷ 1024³ × 开销系数（推理 ×1.2，训练 ×3.5） |
| 训练 vs 推理 | 训练要反复调参数、吃三四倍显存；推理只用现成模型，轻得多 |
| 精度/量化 | FP32=4字节、FP16=2、INT8=1；降精度显存减半/减4倍，准确率几乎不掉 |
| 装不下的后果 | 报 out of memory，或把数据挪到内存/硬盘来回搬 —— 慢到没法用 |
| 实用自查 | 任务管理器看 GPU：利用率贴 100%=算力不够；显存爆满=装不下；忽高忽低=数据在拖后腿 |

**核心句（唯一需要记的一行）**：AI 训练的本质是海量、重复、简单的乘加运算 —— 这恰好是显卡「人海战术」的老本行。

本地跑参考实现（零依赖）：

```bash
cd week-07
python vram_budget.py                                       # 默认 7B / FP16 / 推理，看要多少显存
python vram_budget.py --params 70 --prec fp32 --mode train  # 大模型 + 高精度 + 训练
python vram_budget.py --table                               # 横扫各规模 × 精度，看总账
python test_vram_budget.py                                  # 11 个行为测试
```

## 参与

- 讲错了、说不明白：直接开 Issue，欢迎打脸。
- 完成挑战：开 Issue 打卡（标题「Week02 打卡」，以此类推），贴观察或数字就行。
- 提主题：开 Issue 说「我想搞懂 XX」，附一句你为什么好奇。

## 目录约定

```
cs-weekly/
├── index.html              # 当期交互讲义（GitHub Pages 入口）
├── week-01/
│   ├── index.html          # 第 01 期交互讲义（存档）
│   ├── README.md           # 讲义正文（Markdown 版）
│   ├── CHALLENGE.md        # 本周挑战
│   └── submissions/        # 挑战提交（可选）
├── week-02/
│   ├── index.html          # 第 02 期交互讲义（存档）
│   ├── README.md           # 第 02 期讲义（密码是怎么存的）
│   ├── CHALLENGE.md
│   ├── salt_demo.py
│   ├── test_salt_demo.py
│   └── submissions/
├── week-03/
│   ├── index.html          # 第 03 期交互讲义（存档）
│   ├── README.md           # 第 03 期讲义（网址从输入到出现）
│   ├── CHALLENGE.md        # 本周挑战（网速分段体检）
│   ├── latency_budget.py   # 时间账单参考实现（零依赖）
│   ├── test_latency_budget.py
│   └── submissions/
├── week-04/
│   ├── index.html          # 第 04 期交互讲义（存档）
│   ├── README.md           # 第 04 期讲义（SSD 为什么快）
│   ├── CHALLENGE.md        # 本周挑战（硬盘身份与速度体检）
│   ├── copy_time.py        # 复制账单参考实现（零依赖）
│   ├── test_copy_time.py
│   └── submissions/
├── week-05/
│   ├── index.html          # 第 05 期交互讲义（存档）
│   ├── README.md           # 第 05 期讲义（程序为什么会崩）
│   ├── CHALLENGE.md        # 本周挑战（电脑死亡档案调查）
│   ├── crash_zoo.py        # 崩溃动物园参考实现（零依赖）
│   ├── test_crash_zoo.py
│   └── submissions/
├── week-06/
│   ├── index.html          # 第 06 期交互讲义（存档）
│   ├── README.md           # 第 06 期讲义（操作系统到底在干什么）
│   ├── CHALLENGE.md        # 本周挑战（抓住看不见的大管家）
│   ├── round_robin.py      # CPU 时间片轮转参考实现（零依赖）
│   ├── test_round_robin.py
│   └── submissions/
├── week-07/
│   ├── README.md           # 第 07 期讲义（显卡与 AI 训练）
│   ├── CHALLENGE.md        # 本周挑战（给显卡做体检）
│   ├── vram_budget.py      # 显存账本参考实现（零依赖）
│   ├── test_vram_budget.py
│   └── submissions/
├── archive/
│   └── bloom-filter/       # 旧版第 01 期（布隆过滤器，技术向，留档）
└── week-NN/ ...            # 后续期数
```

## License

文字 CC BY 4.0，代码 MIT。转载署名即可。
