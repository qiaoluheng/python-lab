"""
🐍 Python 函数式编程 - 30道精选题
日期: 2026-06-08 (周日补练 + 周一)
作者: qiaoluheng

【使用方法】
1. 每题先自己想 30 秒
2. 写完后取消注释下面的 print，跑一下看结果
3. 遇到不会的题，让 Trae 的 Claude/Codex 帮你讲解
4. 全部做完后运行：poetry run python week01-functional/01_exercises.py

【难度】
🟢 简单 (1-10): JS 直译就能写出来
🟡 中等 (11-20): 需要 Python 特性
🔴 进阶 (21-30): 工程级技巧
"""
from collections import defaultdict, Counter
from functools import reduce, partial, lru_cache
from itertools import chain, groupby, accumulate, takewhile


# =================== 🟢 SIMPLE (1-10) ===================


def q01_double_all(nums: list[int]) -> list[int]:
    """题1: 把列表里每个数 ×2 (用 lambda + map 一行)"""
    return list(map(lambda x: x * 2, nums))


def q02_keep_even(nums: list[int]) -> list[int]:
    """题2: 只保留偶数 (用 filter)"""
    return list(filter(lambda x: x % 2 == 0, nums))


def q03_sum_all(nums: list[int]) -> int:
    """题3: 求和 (用 reduce - 故意不用 sum)"""
    return reduce(lambda x, y: x + y, nums)


def q04_list_comp_squares(n: int) -> list[int]:
    """题4: 用列表推导式生成 0~n 的平方数 [0,1,4,9,...]"""
    return [x ** 2 for x in range(n)]


def q05_dict_comp_word_len(words: list[str]) -> dict[str, int]:
    """题5: 字典推导式 - 单词到长度的映射 ['apple','pie'] -> {'apple':5,'pie':3}"""
    # return {w: {'length': len(w), 'first_char': w[0]} for w in words}
    # return {w: {"length": len(w), 'first_char':w[0],'index':ix} for ix,w in enumerate(words)}
    return {w: len(w) for w in words}


def q06_set_comp_unique_lens(words: list[str]) -> set[int]:
    """题6: 集合推导式 - 所有单词的不重复长度"""
    return {len(word) for word in words}


def q07_zip_pairs(names: list[str], ages: list[int]) -> list[tuple]:
    """题7: 把两个列表配对 ['a','b'], [1,2] -> [('a',1),('b',2)]"""
    return list(zip(names, ages))


def q08_enumerate_with_index(arr: list) -> list[tuple]:
    """题8: 给列表加索引 ['x','y'] -> [(0,'x'), (1,'y')]"""
    return [item for item in enumerate(arr)]


def q09_max_by_length(words: list[str]) -> str:
    """题9: 找最长的单词 (用 max + key 参数)"""
    # key 用来指定：按什么规则找最大，而不是直接比大小，可以传入匿名函数
    return max(words, key=len, default='')


def q10_reverse_string(s: str) -> str:
    """题10: 反转字符串 (用切片语法，最 Pythonic)"""
    return s[::-1]


# =================== 🟡 MEDIUM (11-20) ===================


def q11_flatten_2d(matrix: list[list[int]]) -> list[int]:
    """题11: 二维数组展平 [[1,2],[3,4]] -> [1,2,3,4] (用列表推导式)"""
    """
    # 传统写法（你熟悉的）
        result = []
        for sublist in matrix:      # ← 先写这个
            for item in sublist:    # ← 再写这个
                result.append(item)
        # 列表推导式（保持同样顺序！）
        [item for sublist in matrix for item in sublist]
        #      ^^^^^^^^^^^^^^^^^^^^ ^^^^^^^^^^^^^^^^^^
        #      先写的在外层         后写的在内层
    """
    return [item for sublist in matrix for item in sublist]


def q12_count_words(text: str) -> dict[str, int]:
    """题12: 统计单词出现次数 (用 collections.Counter 或字典推导)"""
    # 提示: from collections import Counter
    from collections import Counter
    return Counter(text.split())


def q13_partial_multiplier(factor: int):
    """题13: 用 partial 生成一个倍乘函数 q13_partial_multiplier(3)(10) -> 30"""
    from functools import partial

    return partial(lambda x, y: x * y, factor)


def q14_fib_with_cache(n: int) -> int:
    """题14: 用 @lru_cache 装饰的斐波那契 (跑 fib(50) 应该秒出)"""

    # 提示: 直接在函数上 @lru_cache(maxsize=None)
    # TODO: 把下面的递归加缓存
    @lru_cache(maxsize=None)
    def fib(n):
        return n if n < 2 else fib(n - 1) + fib(n - 2)

    return fib(n)


def q15_sort_by_age(people: list[dict]) -> list[dict]:
    """题15: 按年龄排序 [{'name':'a','age':20},...] (用 sorted + key=lambda)"""
    return sorted(people, key=lambda k: k['age'])


def q16_filter_and_double(nums: list[int]) -> list[int]:
    """题16: 过滤偶数后乘以10 [1,2,3,4] -> [20,40]"""
    # TODO: 一句列表推导式
    return [num * 10 for num in nums if num % 2 == 0]


def q17_accumulate_sum(nums: list[int]) -> list[int]:
    """题17: 累计求和 [1,2,3,4] -> [1,3,6,10] (用 itertools.accumulate)"""
    return list(accumulate(nums))


def q18_group_by_first_letter(words: list[str]) -> dict[str, list[str]]:
    """题18: 按首字母分组 ['apple','ant','bee'] -> {'a':['apple','ant'], 'b':['bee']}"""
    # 提示: 用普通 dict + setdefault，或 collections.defaultdict
    result = defaultdict(list)
    for word in words:
        result[word[0]].append(word)
    return dict(result)


def q19_chain_iterables(*lists) -> list:
    """题19: 把多个列表连接成一个 chain([1,2],[3,4]) -> [1,2,3,4]"""
    return list(chain(*lists))


def q20_pipe_functions(value, *funcs):
    """题20: 管道函数 pipe(5, lambda x: x+1, lambda x: x*2) -> 12"""
    # 等价于函数式编程的 pipe / compose
    return reduce(lambda acc, f: f(acc), funcs, value)


# =================== 🔴 ADVANCED (21-30) ===================


def q21_most_common_word(text: str) -> str:
    """题21: 找出现最多的单词 (一行解决最帅)"""
    # Counter = 快速统计列表 / 字符串里每个元素出现多少次
    # 提示: Counter(...).most_common(1)[0][0]
    # .most_common() 把统计结果 → 按次数从高到低排序，返回列表，.most_common(1)返回最多一个 eg:[('a', 5)]
    return Counter(text.split()).most_common(1)[0][0]

    # c = Counter(text.split())
    # return max(c, key=c.get)


def q22_curry_add(a):
    """题22: 柯里化加法 curry_add(1)(2)(3) -> 6"""

    def add_b(b):
        def add_c(c):
            return a + b + c

        return add_c

    return add_b


def q23_compose(*funcs):
    """题23: 函数组合 compose(f, g, h)(x) == f(g(h(x)))"""

    def composed(x):
        return reduce(lambda acc, f: f(acc), funcs[::-1], x)

    return composed


def q24_unique_preserve_order(arr: list) -> list:
    """题24: 去重保持顺序 [3,1,2,1,3] -> [3,1,2] (不能用 set 因为乱序)"""
    # 提示: dict.fromkeys() 是 Python 3.7+ 神技
    # 因为字典 key 不能重复，使用 fromkeys 创建 dict 的时候，重复的key会 自动被扔掉
    return list(dict.fromkeys(arr))


def q25_partition(pred, arr: list) -> tuple[list, list]:
    """题25: 分区 - 把列表按谓词分成两组 (符合的, 不符合的)"""
    true_list, false_list = [], []
    for item in arr:
        (true_list if pred(item) else false_list).append(item)
    return true_list, false_list


def q26_first_match(pred, arr: list, default=None):
    """题26: 找第一个匹配的元素 (类似 JS 的 find，懒求值)"""
    # 提示: next(filter(...), default)
    return next(filter(pred, arr), default)


def q27_chunk_list(arr: list, size: int) -> list[list]:
    """题27: 分块 chunk([1,2,3,4,5], 2) -> [[1,2],[3,4],[5]]"""
    return [arr[i:i + size] for i in range(0, len(arr), size)]


def q28_run_length_encode(s: str) -> list[tuple]:
    """题28: 游程编码 'aaabbc' -> [('a',3),('b',2),('c',1)] (用 groupby)"""
    return [(char, len(list(group))) for char, group in groupby(s)]


def q29_take_while_positive(nums: list[int]) -> list[int]:
    """题29: 从头取所有连续正数 [1,2,-1,3,4] -> [1,2] (用 takewhile)"""
    return list(takewhile(lambda x: x > 0, nums))


def q30_safe_divide(a, b, default=0):
    """题30: 安全除法 - 返回 a/b，失败给 default (用 try-except 包装成函数式风格)"""
    try:
        return a / b
    except ZeroDivisionError:
        return default


# =================== 🧪 自动测试 ===================
if __name__ == "__main__":
    import sys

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
        ("q14", q14_fib_with_cache(10), 55),
        ("q16", q16_filter_and_double([1, 2, 3, 4]), [20, 40]),
        ("q17", q17_accumulate_sum([1, 2, 3, 4]), [1, 3, 6, 10]),
        ("q19", q19_chain_iterables([1, 2], [3]), [1, 2, 3]),
        ("q20", q20_pipe_functions(5, lambda x: x + 1, lambda x: x * 2), 12),
        ("q23", q23_compose(lambda x: x + 1, lambda x: x * 2)(3), 7),
        ("q24", q24_unique_preserve_order([3, 1, 2, 1, 3]), [3, 1, 2]),
        ("q27", q27_chunk_list([1, 2, 3, 4, 5], 2), [[1, 2], [3, 4], [5]]),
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
