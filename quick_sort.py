#!/usr/bin/env python3
"""快速排序脚本。"""

from __future__ import annotations

import argparse
from typing import List


def quick_sort(nums: List[int]) -> List[int]:
    """返回一个新的升序数组（快速排序）。"""
    if len(nums) <= 1:
        return nums

    pivot = nums[len(nums) // 2]
    left = [x for x in nums if x < pivot]
    middle = [x for x in nums if x == pivot]
    right = [x for x in nums if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="使用快速排序对整数列表进行升序排序")
    parser.add_argument("numbers", nargs="+", type=int, help="待排序的整数")
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    print(quick_sort(args.numbers))
