# 🚀 Python 函数式 - 前端老兵速成版（30分钟读完）

> 你已经会 JS 函数式，这份笔记只讲**差异点**和**Python独有特性**

## 1️⃣ Lambda（匿名函数）

```python
# Python                          # JavaScript
add = lambda x, y: x + y          # const add = (x, y) => x + y
add(1, 2)  # 3                    # add(1, 2)
```

⚠️ **Python lambda 只能写单个表达式**，不能写多行（JS 箭头函数可以）。
所以复杂逻辑用 `def`，简单转换用 `lambda`。

---

## 2️⃣ map / filter / reduce

```python
nums = [1, 2, 3, 4, 5]

# map
list(map(lambda x: x * 2, nums))           # [2, 4, 6, 8, 10]
# JS: nums.map(x => x * 2)

# filter
list(filter(lambda x: x > 2, nums))        # [3, 4, 5]
# JS: nums.filter(x => x > 2)

# reduce（要 import）
from functools import reduce
reduce(lambda acc, x: acc + x, nums, 0)    # 15
# JS: nums.reduce((acc, x) => acc + x, 0)
```

⚠️ **关键差异**：
- Python 的 `map/filter` 返回**迭代器**（lazy），需要 `list()` 转成列表
- Python 的 `reduce` 在 `functools` 模块里，不是内置
- **Pythonic 风格更推荐列表推导式**（见下）

---

## 3️⃣ 列表推导式（Python 之魂 ⭐⭐⭐）

```python
# 三种写法都是 [2, 4, 6, 8, 10]
list(map(lambda x: x*2, nums))             # 函数式风格（不推荐）
[x*2 for x in nums]                        # 列表推导式 ✅ Pythonic
[x*2 for x in nums if x > 1]               # 带过滤的推导式

# 字典推导式
{x: x**2 for x in range(5)}                # {0:0, 1:1, 2:4, 3:9, 4:16}

# 集合推导式
{x % 3 for x in range(10)}                 # {0, 1, 2}

# 生成器表达式（[]改成()）- 不占内存
sum(x*2 for x in nums)                     # 30，无需建列表，[2, 4, 6, 8, 10]
```

> 💡 **金句**："能用推导式就别用 map/filter" - Pythonic 风格

---

## 4️⃣ 高阶函数工具箱

```python
from functools import reduce, partial, lru_cache
from itertools import chain, groupby, takewhile, accumulate

# partial: 偏函数（柯里化）
add_10 = partial(lambda x, y: x+y, 10)
add_10(5)  # 15

# lru_cache: 自动缓存（神器）
# @lru_cache 一加，相同参数不执行。直接返回上次结果，速度快到爆炸！
@lru_cache(maxsize=128)
def fib(n):
    return n if n < 2 else fib(n-1) + fib(n-2)
fib(100)  # 极快，因为缓存
fib.cache_clear()  # 清空所有缓存，下次调用重新计算
print(fib.cache_info())  # 查看缓存信息，misses=1, hits=1, maxsize=128, currsize=1

# itertools.accumulate: 累计（像 JS 的 scan）
# accumulate：累加器，返回累计结果的迭代器
list(accumulate([1,2,3,4]))  # [1, 3, 6, 10]
```

---

## 5️⃣ Pythonic 思维转换（核心对照表）

| 你想做的 | JS 写法 | Python 写法（推荐） |
|---|---|---|
| 找最大值 | `Math.max(...arr)` | `max(arr)` |
| 求和 | `arr.reduce((a,b)=>a+b,0)` | `sum(arr)` |
| 排序 | `arr.sort((a,b)=>a-b)` | `sorted(arr)` |
| 反转 | `arr.reverse()` | `arr[::-1]，从最后一个元素开始遍历，往前一个一个取,arr [ 开始索引 : 结束索引(不包含) : 步长 ]` |
| 去重 | `[...new Set(arr)]` | `list(set(arr))` |
| 平铺 | `arr.flat()` | `list(chain(*arr)) ,chain(arr) = 拍平嵌套列表` |
| 配对遍历 | `arr1.map((v,i)=>[v,arr2[i]])` | `zip(arr1, arr2) ,zip = 拉拉链，一对一配对` |
| 索引遍历 | `arr.forEach((v,i)=>{...})` | `for i, v in enumerate(arr):` |
| any/all | `arr.some(fn) / arr.every(fn)` | `any(...) / all(...)，any() = 有任意一个为 True返回 True，all() = 所有为 True返回 True，` |

---

## 6️⃣ 容易踩坑的 3 个地方

### 坑1：lambda 闭包延迟绑定
```python
# 错误！全部输出 4
funcs = [lambda: i for i in range(5)]
print([f() for f in funcs])  # [4, 4, 4, 4, 4]

# 正确：用默认参数绑定
funcs = [lambda i=i: i for i in range(5)]
print([f() for f in funcs])  # [0, 1, 2, 3, 4]
```

### 坑2：map 是迭代器，只能消费一次
```python
m = map(lambda x: x*2, [1,2,3])
list(m)  # [2, 4, 6]
list(m)  # [] ❌ 第二次空了！
```

### 坑3：sorted vs sort
```python
arr.sort()           # 原地修改，返回 None
new = sorted(arr)    # 不修改原数组，返回新数组
```

---

## 🎯 今天的目标

- [ ] 读完这份速成笔记（约15分钟）
- [ ] 完成 `01_exercises.py` 中的 30 道题（约60分钟）
- [ ] git commit 推送（约5分钟）
- [ ] 总结：哪些 Python 写法比 JS 优雅？（思考题）

> 💪 你前端 10 年的函数式直觉就是答案的捷径。