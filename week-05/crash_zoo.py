"""Week 05 参考实现：崩溃动物园 —— 五种常见死法的安全演示。零依赖，只用标准库。

用法：
    python crash_zoo.py                    # 参观全部五种死法（每次崩溃都被拦下）
    python crash_zoo.py --kind recurse     # 单看某一种
    python crash_zoo.py --real index       # 来真的：一次不被拦截的真崩溃

它不会伤到系统：默认模式用 try/except 接住每个崩溃，只留一份现场报告；
--real 模式只是让 Python 进程以报错退出，等价于日常程序闪退的微缩版。
"""

import argparse

DEATHS = {
    "zerodiv": ("逻辑漏洞", "程序算不出来除以零，自己认输"),
    "index":   ("越界", "伸手去拿第 100 格，柜子只有 3 格"),
    "key":     ("找不到东西", "字典里没有这把钥匙，程序拒绝瞎猜"),
    "recurse": ("栈溢出", "便利贴一张摞一张，摞穿了天花板"),
    "alarm":   ("主动报警", "程序发现情况不对，宁可死也不带病运行"),
}


def die(kind):
    """按剧本制造一次崩溃（不捕获，原样抛出）。"""
    if kind == "zerodiv": return 1 / 0
    if kind == "index":   return [1, 2, 3][99]
    if kind == "key":     return {"a": 1}["b"]
    if kind == "recurse": return die("recurse")
    raise RuntimeError("假装发现了严重问题，主动报警")


def safe_demo(kind):
    """拦截式演示：崩溃被接住，返回一份 (死法, 人话, 异常名) 现场报告。"""
    label, human = DEATHS[kind]
    try:
        die(kind)
    except Exception as e:
        return label, human, type(e).__name__


def report(kind):
    """打印一种死法的现场报告。"""
    label, human, exc = safe_demo(kind)
    print(f"【{kind}】{label}（{exc}）")
    print(f"   死因人话：{human}")
    print(f"   读报错口诀：最后一行是死因，往上几行是案发路线")


def main():
    ap = argparse.ArgumentParser(description="崩溃动物园：五种常见死法的安全演示")
    ap.add_argument("--kind", choices=list(DEATHS), default=None, help="只看某一种死法")
    ap.add_argument("--real", choices=list(DEATHS), default=None, help="来真的：不被拦截地崩一次")
    a = ap.parse_args()
    if a.real:
        die(a.real)          # 不捕获 —— 这就是真崩溃
        return
    print("崩溃动物园 · 五种常见死法（全部被拦截，只留现场报告）")
    print("=" * 52)
    for kind in (a.kind and [a.kind] or list(DEATHS)):
        report(kind)
        print("-" * 52)


if __name__ == "__main__":
    main()
