#!/usr/bin/env python3
from collections import Counter
import re

def extract_ip(line: str) -> str:
    """
    从日志行中提取 IP。这里的实现假设 IP 为行首的部分。
    可以根据实际日志格式调整正则。
    """
    # 常用做法：行首就是 IP
    m = re.match(r'^\s*([0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3})', line)
    if m:
        return m.group(1)
    return ""

def top_n_ips(log_path: str, top_n: int = 10) -> list:
    """
    统计日志中出现次数最多的 IP，返回一个 (ip, count) 的列表，按次数降序排序
    """
    counts = Counter()
    total = 0

    with open(log_path, 'r', encoding='utf-8', errors='ignore') as f:
        for line in f:
            ip = extract_ip(line)
            if ip:
                counts[ip] += 1
                total += 1

    most_common = counts.most_common(top_n)
    return most_common

def main():
    import argparse

    parser = argparse.ArgumentParser(description="分析 nginx access.log，找出最常访问的 IP")
    parser.add_argument("logfile", help="路径到 nginx 的 access.log 文件")
    parser.add_argument("-n", "--top", type=int, default=10, help="输出前 N 个最常访问的 IP，默认为 10")
    args = parser.parse_args()

    results = top_n_ips(args.logfile, args.top)

    print(f"总访问行数（提取 IP 的行数）约为：{sum(c for _, c in results)}（示例：请以实际统计为准）")
    print("Top IPs:")
    for ip, count in results:
        print(f"{ip}\t{count}")

if __name__ == "__main__":
    main()