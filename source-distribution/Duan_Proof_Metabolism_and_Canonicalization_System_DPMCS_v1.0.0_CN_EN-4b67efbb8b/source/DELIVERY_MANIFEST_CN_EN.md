# D-PMCS 1.0.0 Delivery Manifest / 交付清单

## Project status / 项目性质

D-PMCS is an independent research prototype for proof metabolism and canonicalization. It does not certify the truth or falsity of any theorem and does not imply endorsement by Yucong Duan, Terence Tao, the International Mathematical Union, the Clay Mathematics Institute, any journal, or any mathematical community.

D-PMCS 是面向证明代谢与经典化的独立研究原型。它不认证任何定理的真伪，也不代表段玉聪、陶哲轩、国际数学联盟、Clay 数学研究所、任何期刊或数学共同体的认可。

## Included / 包含内容

- `src/dpmcs/`: standard-library Python kernel and CLI / Python 标准库内核与命令行接口
- `schemas/`: BPDP and public-inventory JSON Schemas / BPDP 与公开语料清单模式
- `examples/duan_public_inventory.json`: 15-repository root/README-level public snapshot / 15 个仓库的根目录与 README 级公开快照
- `examples/pilot_twin_prime_carrier/`: synthetic, metadata-derived Twin-Prime TBCOHC pilot carrier; not the original package / 基于公开元数据构造的双生素数试点载体，并非原始发布包
- `demo_output/`: dashboards, BPDP, open bridges, friction map, reconstruction contract, canonicalization plan, verification receipt, and SHA-256 ledger / 仪表盘、BPDP、开放桥、摩擦图、重构契约、经典化计划、验证回执与 SHA-256 账本
- `docs/`: bilingual method, migration, review, and canonicalization protocols / 中英文方法、迁移、审阅与经典化协议
- `tests/`: automated tests / 自动化测试

## Run / 运行

```bash
python run_demo.py
python -m unittest discover -s tests -v
```

CLI / 命令行：

```bash
export PYTHONPATH="$PWD/src"
python -m dpmcs scan examples/pilot_twin_prime_carrier --out build
python -m dpmcs verify build/pilot-twin-prime-carrier.bpdp.json
python -m dpmcs dashboard build/pilot-twin-prime-carrier.bpdp.json --out build/pilot.html
python -m dpmcs explode package.zip --out exploded_review_tree
```

## Verified in this delivery / 本次交付验证

- Automated tests: 8/8 passed / 自动化测试 8/8 通过
- Demo verification: `pass: true` / 演示验证 `pass: true`
- Integrity algorithm: SHA-256 / 完整性算法：SHA-256
- External dependencies: none for the runtime / 运行时无第三方依赖

## Audit boundary / 审计边界

The public corpus inventory records repository roots and README text visible on 2026-08-10. Packaged ZIP contents in the audited GitHub repositories were not inspected. Repository state may change after the snapshot date. The included pilot is synthetic and must not be represented as a review of the original proof package.

公开语料清单记录的是 2026-08-10 可见的仓库根目录与 README 文本。审计对象中的 ZIP 内部未被读取；仓库状态可能在快照日期后变化。随附试点是合成载体，不得被表述为对原始证明包的审阅。
