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

后续候选：操作系统到底在干什么、显卡与 AI 训练、Wi-Fi 为什么会慢。
想听哪个，开 Issue 投票。

## 快速开始

```bash
git clone https://github.com/kinghihido/cs-weekly.git
cd cs-weekly
```

本期讲义有两种读法：

1. **直接看网页**：双击 `index.html`（内含三个可点击的小演示，不需要联网、不需要服务器，所有计算在浏览器本地完成）。
2. **看 Markdown 版**：[`week-05/README.md`](week-05/README.md)。

## 本期速览（Week 05）

| 概念 | 一句话记住 |
| --- | --- |
| 崩的到底是什么 | 程序是操作系统内存里的一间工坊，「崩了」= 这间工坊被迫关门 |
| 三种关门姿势 | 闪退（自己认输）、被处决（OS 击毙）、蓝屏（内核出事整机重启）；前两种占 99% |
| 报错怎么读 | 从下往上：最后一行是死因，上面那坨是案发路线（调用栈） |
| 五种死法 | 空指针 / 栈溢出 / 内存泄漏→OOM / 死锁 / 竞态条件 |
| 崩 vs 卡 vs 坏数据 | 闪退=处决、卡死=死锁（CPU 占用接近 0）、数据悄悄错=竞态（最阴险，不吭声） |
| OS 收尸四步 | 冻结现场 → 写 crash dump（尸检报告）→ 回收内存与文件 → 弹窗公告 |
| 崩溃弹窗 | 「发送错误报告」收集的就是 crash dump，厂商靠它定位是哪行代码的问题 |
| 实用自查 | `perfmon /rel` 看死亡台账、`eventvwr` 看事件日志、`%LOCALAPPDATA%\CrashDumps` 找尸检文件 |

**核心句（唯一需要记的一行）**：程序崩了，操作系统毫发无伤 —— 它是唯一活着给进程收尸的那个。

本地跑参考实现（零依赖）：

```bash
cd week-05
python crash_zoo.py                    # 参观全部五种死法（每次崩溃都被拦下）
python crash_zoo.py --kind recurse     # 单看「栈溢出」
python crash_zoo.py --real index       # 来真的：一次真崩溃（安全，只是退出）
python test_crash_zoo.py               # 10 个行为测试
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
│   ├── README.md           # 第 05 期讲义（程序为什么会崩）
│   ├── CHALLENGE.md        # 本周挑战（电脑死亡档案调查）
│   ├── crash_zoo.py        # 崩溃动物园参考实现（零依赖）
│   ├── test_crash_zoo.py
│   └── submissions/
├── archive/
│   └── bloom-filter/       # 旧版第 01 期（布隆过滤器，技术向，留档）
└── week-NN/ ...            # 后续期数
```

## License

文字 CC BY 4.0，代码 MIT。转载署名即可。
