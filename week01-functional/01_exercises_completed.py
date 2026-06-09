"""
🐍 Python 函数式编程 - 30道精选题（已完成版）
日期: 2026-06-08 
作者: qiaoluheng
状态: 全部完成
"""

from functools import reduce, partial, lru_cache
from itertools import chain, groupby, accumulate, takewhile
from collections import Counter, defaultdict
import sys


# =================== 🟢 SIMPLE (1-10) ===================

def q01_double_all(nums: list[int]) -> list[int]:
    """题1: 把列表里每个数 ×2"""
    return list(map(lambda x: x * 2, nums))

def q02_keep_even(nums: list[int]) -> list[int]:
    """题2: 只保留偶数"""
    return list(filter(lambda x: x % 2 == 0, nums))

def q03_sum_all(nums: list[int]) -> int:
    """题3: 求和 (用 reduce)"""
    return reduce(lambda acc, x: acc + x, nums, 0)

def q04_list_comp_squares(n: int) -> list[int]:
    """题4: 用列表推导式生成 0~n 的平方数"""
    return [x ** 2 for x in range(n)]

def q05_dict_comp_word_len(words: list[str]) -> dict[str, int]:
    """题5: 字典推导式 - 单词到长度的映射"""
    return {word: len(word) for word in words}

def q06_set_comp_unique_lens(words: list[str]) -> set[int]:
    """题6: 集合推导式 - 所有单词的不重复长度"""
    return {len(word) for word in words}

def q07_zip_pairs(names: list[str], ages: list[int]) -> list[tuple]:
    """题7: 把两个列表配对"""
    return list(zip(names, ages))

def q08_enumerate_with_index(arr: list) -> list[tuple]:
    """题8: 给列表加索引"""
    return list(enumerate(arr))

def q09_max_by_length(words: list[str]) -> str:
    """题9: 找最长的单词"""
    return max(words, key=len)

def q10_reverse_string(s: str) -> str:
    """题10: 反转字符串"""
    return s[::-1]


# =================== 🟡 MEDIUM (11-20) ===================

def q11_flatten_2d(matrix: list[list[int]]) -> list[int]:
    """题11: 二维数组展平"""
    return [item for sublist in matrix for item in sublist]

def q12_count_words(text: str) -> dict[str, int]:
    """题12: 统计单词出现次数"""
    from collections import Counter
    return dict(Counter(text.split()))

def q13_partial_multiplier(factor: int):
    """题13: 用 partial 生成一个倍乘函数"""
    return partial(lambda x, y: x * y, factor)

def q14_fib_with_cache(n: int) -> int:
    """题14: 用 @lru_cache 装饰的斐波那契"""
    @lru_cache(maxsize=None)
    def fib(n):
        return n if n < 2 else fib(n-1) + fib(n-2)
    return fib(n)

def q15_sort_by_age(people: list[dict]) -> list[dict]:
    """题15: 按年龄排序"""
    return sorted(people, key=lambda p: p['age'])

def q16_filter_and_double(nums: list[int]) -> list[int]:
    """题16: 过滤偶数后乘以10"""
    return [x * 10 for x in nums if x % 2 == 0]

def q17_accumulate_sum(nums: list[int]) -> list[int]:
    """题17: 累计求和"""
    return list(accumulate(nums))

def q18_group_by_first_letter(words: list[str]) -> dict[str, list[str]]:
    """题18: 按首字母分组"""
    result = defaultdict(list)
    for word in words:
        result[word[0]].append(word)
    return dict(result)

def q19_chain_iterables(*lists) -> list:
    """题19: 把多个列表连接成一个"""
    return list(chain(*lists))

def q20_pipe_functions(value, *funcs):
    """题20: 管道函数"""
    return reduce(lambda acc, f: f(acc), funcs, value)


# =================== 🔴 ADVANCED (21-30) ===================

def q21_most_common_word(text: str) -> str:
    """题21: 找出现最多的单词"""
    return Counter(text.split()).most_common(1)[0][0]

def q22_curry_add(a):
    """题22: 柯里化加法"""
    def add_b(b):
        def add_c(c):
            return a + b + c
        return add_c
    return add_b

def q23_compose(*funcs):
    """题23: 函数组合"""
    def composed(x):
        return reduce(lambda acc, f: f(acc), funcs[::-1], x)
    return composed

def q24_unique_preserve_order(arr: list) -> list:
    """题24: 去重保持顺序"""
    return list(dict.fromkeys(arr))

def q25_partition(pred, arr: list) -> tuple[list, list]:
    """题25: 分区"""
    true_list, false_list = [], []
    for item in arr:
        (true_list if pred(item) else false_list).append(item)
    return true_list, false_list

def q26_first_match(pred, arr: list, default=None):
    """题26: 找第一个匹配的元素"""
    return next(filter(pred, arr), default)

def q27_chunk_list(arr: list, size: int) -> list[list]:
    """题27: 分块"""
    return [arr[i:i+size] for i in range(0, len(arr), size)]

def q28_run_length_encode(s: str) -> list[tuple]:
    """题28: 游程编码"""
    return [(char, len(list(group))) for char, group in groupby(s)]

def q29_take_while_positive(nums: list[int]) -> list[int]:
    """题29: 从头取所有连续正数"""
    return list(takewhile(lambda x: x > 0, nums))

def q30_safe_divide(a, b, default=0):
    """题30: 安全除法"""
    try:
        return a / b
    except ZeroDivisionError:
        return default


# =================== 🧪 自动测试 ===================
if __name__ == "__main__":
    tests = [
        ("q01", q01_double_all([1, 2, 3]), [2, 4, 6]),
        ("q02", q02_keep_even([1, 2, 3, 4]), [2, 4]),
        ("q03", q03_sum_all([1, 2, 3, 4, 5]), 15),
        ("q04", q04_list_comp_squares(4), [0, 1, 4, 9]),
        ("q05", q05_dict_comp_word_len(["pie"]), {"pie": 3}),
        ("q06", q06_set_comp_unique_lens(["a", "bb", "cc"]), {1, 2}),
        ("q07", q07_zip_pairs(["a"], [1]), [("a", 1)]),
        ("q08", q08_enumerate_with_index(["x", "y"]), [(0, "x"), (1, "y")]),
        ("q09", q09_max_by_length(["a", "bbb", "cc"]), "bbb"),
        ("q10", q10_reverse_string("abc"), "cba"),
        ("q11", q11_flatten_2d([[1, 2], [3]]), [1, 2, 3]),
        ("q12", q12_count_words("a b a"), {"a": 2, "b": 1}),
        ("q13", q13_partial_multiplier(3)(10), 30),
        ("q14", q14_fib_with_cache(10), 55),
        ("q15", q15_sort_by_age([{"name":"a","age":20},{"name":"b","age":18}]), 
                [{"name":"b","age":18},{"name":"a","age":20}]),
        ("q16", q16_filter_and_double([1, 2, 3, 4]), [20, 40]),
        ("q17", q17_accumulate_sum([1, 2, 3, 4]), [1, 3, 6, 10]),
        ("q18", q18_group_by_first_letter(['apple','ant','bee']), {'a':['apple','ant'],'b':['bee']}),
        ("q19", q19_chain_iterables([1, 2], [3]), [1, 2, 3]),
        ("q20", q20_pipe_functions(5, lambda x: x+1, lambda x: x*2), 12),
        ("q21", q21_most_common_word("a b a c b a"), "a"),
        ("q22", q22_curry_add(1)(2)(3), 6),
        ("q23", q23_compose(lambda x: x+1, lambda x: x*2)(3), 7),
        ("q24", q24_unique_preserve_order([3, 1, 2, 1, 3]), [3, 1, 2]),
        ("q25", q25_partition(lambda x: x > 2, [1, 2, 3, 4]), ([3, 4], [1, 2])),
        ("q26", q26_first_match(lambda x: x > 3, [1, 2, 3, 4, 5]), 4),
        ("q27", q27_chunk_list([1, 2, 3, 4, 5], 2), [[1, 2], [3, 4], [5]]),
        ("q28", q28_run_length_encode('aaabbc'), [('a', 3), ('b', 2), ('c', 1)]),
        ("q29", q29_take_while_positive([1, 2, -1, 3]), [1, 2]),
        ("q30", q30_safe_divide(10, 0, -1), -1),
    ]

    passed, failed = 0, []
    for name, got, expected in tests:
        if got == expected:
            print(f"✅ {name} PASS")
            passed += 1
        else:
            print(f"❌ {name} FAIL: got {got}, expected {expected}")
            failed.append(name)

    print(f"\n{'=' * 40}")
    print(f"通过 {passed}/{len(tests)}")
    if failed:
        print(f"失败题号：{', '.join(failed)}")
        sys.exit(1)
    else:
        print("🎉 全部通过！函数式编程入门成功！")
