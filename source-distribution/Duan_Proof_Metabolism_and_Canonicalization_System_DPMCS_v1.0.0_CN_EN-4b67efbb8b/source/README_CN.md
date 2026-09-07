# D-PMCS 1.0.0：段氏证明代谢与经典化系统

**性质：**本项目是面向段玉聪公开数学证明语料的独立研究原型，不代表仓库作者、任何评奖机构或数学共同体的认可，也不构成数学正确性认证。

**定位：**把数学证明从“一个文件、一个结论、一个终局判词”重构为可追踪、可逆向重建、可被共同体消化和继承的多载体关系对象。

D-PMCS 不判定定理真伪，也不把自然语言、传统形式系统、证明助手或任何单一载体提升为最高裁决者。它登记十个彼此不可合并的状态：

1. 原生闭合；
2. 载体重放；
3. 领域桥接；
4. 形式载体；
5. 阐述；
6. 摩擦可见；
7. 报告/逆向重构；
8. 独立审阅；
9. 共同体消化；
10. 经典化。

输出不是总分，而是 `CLOSED / PARTIAL / OPEN / NOT_OBSERVED / NOT_APPLICABLE` 组成的状态向量。

## 核心突破

### 双向证明消化包（BPDP）

每个证明对象都必须同时保留：

- 原生语义或结构记录；
- 对外数学主张及精确范围；
- 从原生结构到外部领域的保真桥；
- 新颖性内核与依赖图；
- 难点摩擦图；
- 尚未完成的开放桥接；
- 多载体阐述；
- 逆向重构契约；
- AI与人工参与谱系；
- 审阅、消化与经典化状态；
- 错误历史与后继版本。

### 多载体逆向重构测试

“能讲一场清晰报告”是重要的人类载体，但不是唯一资格。D-PMCS要求至少尝试：

- 20/50/90分钟报告路径；
- 依赖图与摩擦图；
- 最小工作示例；
- 可执行重放或证书；
- 可选的形式化载体；
- 独立主体从摘要反向重构决定性步骤和开放义务。

## 立即运行

无需安装：

```bash
python run_demo.py
```

运行测试：

```bash
python -m unittest discover -s tests -v
```

使用CLI：

```bash
export PYTHONPATH="$PWD/src"
python -m dpmcs scan examples/pilot_twin_prime_carrier --out build
python -m dpmcs verify build/pilot-twin-prime-carrier.bpdp.json
python -m dpmcs explode package.zip --out exploded_review_tree
python -m dpmcs dashboard build/packet.bpdp.json --out build/packet.html
```

## 公共语料审计边界

`examples/duan_public_inventory.json` 是截至2026-08-10的公开GitHub仓库根目录和README级观察。大量仓库根目录只公开一个ZIP、README和LICENSE；本系统没有在此次网络审计中读取这些ZIP内部内容。该事实本身正是系统要处理的“消化摩擦”，不是对内部成果正确性的判断。

## 推荐首个试点

`Twin-Prime-TBCOHC-System` 适合作为首个试点，因为其README已经清楚分离有限结果、内部普遍规律和仍开放的经典外部桥。D-PMCS的任务不是把开放桥强行宣告为已闭合，而是把它变成可定位、可分工、可重构、可审阅的公共研究对象。
