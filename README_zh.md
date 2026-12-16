# 利用同步自动机与 Walnut 8 自动证明 OEIS 猜想

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25286367.svg)](https://doi.org/10.5281/zenodo.25286367)

[English](README.md) | **简体中文**

本仓库收录了使用 **Walnut 8** 自动定理证明器完成的完整、自包含、可独立复现的机器形式化证明，解决了在线整数数列百科（OEIS）上的多组开放猜想，涵盖 **N. J. A. Sloane（OEIS 创始人）**、**Clark Kimberling** 与 **Peter Kagey** 提出的贪心序列与互补序列猜想，以及 Fibonacci 同步的广义 Hofstadter 嵌套递推序列。

📄 **完整英文技术报告（8 页 PDF）：** [`paper/walnut_oeis_proofs.pdf`](paper/walnut_oeis_proofs.pdf)（LaTeX 源码：[`paper/walnut_oeis_proofs.tex`](paper/walnut_oeis_proofs.tex)）

## 方法简介（为什么是严格的无穷证明，而非暴力枚举？）

所有证明严格遵循 **三步机械验证流程**：
1. **自动机学习与盲测**：利用 Myhill–Nerode 划分细化算法，从原数列的前缀拟合出二进制（`msd_2`）或斐波那契 Zeckendorf 进制（`msd_fib`）下的双变量**同步确定有限自动机（Synchronized DFA）**，并在完全未见的后半段数据上验证 100% 准确率与函数唯一性；
2. **原定义等价性认证**：基于 Büchi 一阶算术可判定性，在 **Walnut 8** 中证明该有限自动机对**所有无穷多个 $n \ge 0$** 严格满足原数列的数学定义（初值、总函数性、贪心 `mex` 规则、Beatty 区间刻画或嵌套递推方程）；
3. **猜想机械判定**：将目标 OEIS 猜想翻译为一阶逻辑谓词交给 Walnut 8 判定，全部返回 **`TRUE`** 即构成 100% 严格的数学证明。

## 已认证定理总览（83/83 条 Walnut 谓词全为 `TRUE`，总耗时约 2 秒）

| Walnut 证明脚本 | 涉及 OEIS 序列 | 进制 | 自动机状态数 | 主要证明成果 |
| :--- | :--- | :---: | :---: | :--- |
| [`01_A328190_A328196.walnut`](walnut_scripts/01_A328190_A328196.walnut) | **[A328190](https://oeis.org/A328190), [A328196](https://oeis.org/A328196)** | `msd_2` | 22 | 完整证明 Sloane (2019 年 11 月 4–6 日) 的猜想（包含此前缺失的**字典序最小性证明**）与 Peter Kagey 的斜率 $5/4, 5/2$ 猜想；指出 A328190 标题中遗漏了“有符号一阶差分互异”的前提条件。 |
| [`02_A297469_A298468.walnut`](walnut_scripts/02_A297469_A298468.walnut) | **[A297469](https://oeis.org/A297469), [A298468](https://oeis.org/A298468), [A047218](https://oeis.org/A047218)** | `msd_2` | 11, 10, 8 | 完整证明 Sloane (2019 年 11 月 5 日) 与 Kimberling (2018) 关于三序列贪心 `mex` 互补系统的全部猜想；澄清 Kimberling 原注释 (1) 和 (3) 中的 1-indexed 下标偏移。 |
| [`03_A060144.walnut`](walnut_scripts/03_A060144.walnut) | **[A060144](https://oeis.org/A060144), [A001950](https://oeis.org/A001950), [A003849](https://oeis.org/A003849)** | `msd_fib` | 8, 9 | 证明 Sloane (2025 年 3 月 29 日) 关于 $\lfloor n/\phi^2 \rfloor$ 的 RUNS 变换猜想：$r(0)=3$，且对所有 $k \ge 1$ 恒有 $r(k) = \text{A001950}(k+1)-\text{A001950}(k) = 3 - F[k-1]$。 |
| [`04_A163801_A163873.walnut`](walnut_scripts/04_A163801_A163873.walnut) | **[A163801](https://oeis.org/A163801), [A163873](https://oeis.org/A163873), [A005206](https://oeis.org/A005206)** | `msd_fib` | 26, 40 | 证明广义 Hofstadter 嵌套递推 $a(n)=n-a(a(n-2))$ 的 Fibonacci 同步性、精确重数 $\{1,3\}$、连续三连块 $(m,m,m)$ 与穿插块 $(m,m+1,m,m)$ 结构、A163873 中数字 $1$ 永不出现（修正原注释疏漏），以及全局误差 $|a(n) - \text{A005206}(n)| \le 1$。 |

## 一键独立复现全部证明

1. 从 [Walnut-Theorem-Prover/Walnut](https://github.com/Walnut-Theorem-Prover/Walnut) 克隆并编译 **Walnut 8**（需要 JDK 17+）。
2. 运行零外部依赖的验证脚本（仅需 Python 3.10+ 标准库）：
   ```bash
   python verify_all.py --walnut-dir /你的路径/Walnut
   ```
   *(也可手动将 `automata/*.txt` 复制到 `Walnut/Automata Library/` 目录，在 Walnut 中直接加载运行 `walnut_scripts/` 下的 4 个脚本。)*

在普通笔记本电脑 CPU 上，全部 **83/83** 条一阶逻辑 `eval` 谓词会在 **2 秒内全部返回 `TRUE`**。

## 仓库目录说明

- `automata/` — 8 台经过认证的 Walnut 8 同步自动机文件（`.txt`）
- `walnut_scripts/` — 4 份纯文本、零依赖的 Walnut 8 形式化证明脚本（`.walnut`）
- `oeis_supporting_files/` — 4 份可直接作为 OEIS 站内附件归档的单文件英文证明说明
- `paper/` — 英文完整技术报告（`walnut_oeis_proofs.pdf` 与 `walnut_oeis_proofs.tex`）
- `verify_all.py` — 一键全量自动化验证脚本

## 引用方式（Citation）

```bibtex
@software{ji_2026_oeis_walnut,
  author       = {Ji, Wangkailai},
  title        = {Automated Proofs of OEIS Conjectures Using Synchronized Automata and Walnut 8},
  month        = dec,
  year         = 2026,
  publisher    = {Zenodo},
  version      = {v1.0.0},
  doi          = {10.5281/zenodo.25286367},
  url          = {https://doi.org/10.5281/zenodo.25286367}
}
```

## 开源协议

MIT License（详见 [`LICENSE`](LICENSE)）。
