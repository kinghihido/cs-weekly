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

后续候选：程序为什么会崩、操作系统到底在干什么、显卡与 AI 训练。
想听哪个，开 Issue 投票。

## 快速开始

```bash
git clone https://github.com/kinghihido/cs-weekly.git
cd cs-weekly
```

本期讲义有两种读法：

1. **直接看网页**：双击 `index.html`（内含三个可点击的小演示，不需要联网、不需要服务器，所有计算在浏览器本地完成）。
2. **看 Markdown 版**：[`week-04/README.md`](week-04/README.md)。

## 本期速览（Week 04）

| 概念 | 一句话记住 |
| --- | --- |
| 顺序 vs 随机 | 顺序速度决定「搬箱子」，随机速度决定「日常手感」；HDD 与 NVMe 顺序差 30 倍，随机差 2000 倍 |
| 机械硬盘 | 寻道（摆臂几 ms）+ 旋转等待（平均半圈）；对 CPU 来说等一次寻道等于人类等三个星期 |
| 固态硬盘 | 没有任何需要先「走到」那里才能干活的东西；读哪格只是问一句电还在不在 |
| 接口 | SATA 是给 HDD 设计的老车道（600 MB/s 封顶）；NVMe 走 PCIe，限速牌撕掉 |
| 并行 | SSD 的顺序速度靠「多芯片多通道」堆出来 —— 超市多开几个收银台 |
| 块擦除 | 能按「页」写、只能按「块」擦；改一页要先搬一串家再擦一整块 → 装满就慢 |
| 寿命 | TBW 是终身写入量，日用十年摸不到线；「SSD 用几年会坏」对普通人基本是谣言 |
| TRIM / SLC 缓存 | TRIM 让删除真的生效；SLC 缓存解释「拷到一半速度突然掉」 |

**核心句（唯一需要记的一行）**：SSD 赢在日常手感，根源是它没有机械部件 —— 快，是因为没有东西需要先「走到」那里。

本地跑参考实现（零依赖）：

```bash
cd week-04
python copy_time.py                              # 一张复制账单：顺序时间 + 随机时间
python copy_time.py --media hdd --size 2 --files 10000
python test_copy_time.py                         # 7 个行为测试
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
│   ├── README.md           # 第 04 期讲义（SSD 为什么快）
│   ├── CHALLENGE.md        # 本周挑战（硬盘身份与速度体检）
│   ├── copy_time.py        # 复制账单参考实现（零依赖）
│   ├── test_copy_time.py
│   └── submissions/
├── archive/
│   └── bloom-filter/       # 旧版第 01 期（布隆过滤器，技术向，留档）
└── week-NN/ ...            # 后续期数
```

## License

文字 CC BY 4.0，代码 MIT。转载署名即可。
