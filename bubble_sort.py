#!/usr/bin/env python3
"""冒泡排序脚本。"""

from __future__ import annotations

import argparse
from typing import List


def bubble_sort(nums: List[int]) -> List[int]:
    """返回一个新的升序数组（冒泡排序）。"""
    arr = nums[:]
    n = len(arr)

    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="使用冒泡排序对整数列表进行升序排序")
    parser.add_argument("numbers", nargs="+", type=int, help="待排序的整数")
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    print(bubble_sort(args.numbers))
