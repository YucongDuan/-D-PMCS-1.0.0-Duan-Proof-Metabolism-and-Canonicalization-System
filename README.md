# D-PMCS 1.0.0: Duan Proof Metabolism and Canonicalization System

Created by Yucong Duan (段玉聪).

Status: This is an independent research prototype built around publicly visible proof-related repositories associated with Yucong Duan. It does not imply endorsement by the repository owner, any prize body, or the mathematical community, and it is not a mathematical correctness certificate.

Purpose: transform a proof from a single file and terminal verdict into a traceable, reconstructible, multi-carrier object that can be reviewed, digested, taught, reused, and inherited.

D-PMCS does not decide mathematical truth or falsity. Natural language, conventional formal systems, proof assistants, executable certificates, and diagrams are treated as carriers with different capabilities and losses; none is installed as the sole semantic sovereign.

The system records ten non-aggregated stages:

1. native closure;
2. carrier replay;
3. domain bridge;
4. formal carrier;
5. exposition;
6. friction visibility;
7. talk/reverse reconstruction;
8. independent review;
9. community digestion;
10. canonicalization.

Statuses are `CLOSED`, `PARTIAL`, `OPEN`, `NOT_OBSERVED`, or `NOT_APPLICABLE`. No overall score is produced.

## Central object: Bidirectional Proof Digestion Packet (BPDP)

A BPDP retains the native record, external mathematical alias and scope, fidelity bridge, novelty kernel, dependency graph, friction map, open-bridge ledger, multi-carrier exposition, reverse reconstruction contract, provenance, review state, canonicalization path, and error/version lineage.

## Run

```bash
python run_demo.py
python -m unittest discover -s tests -v
```

CLI:

```bash
export PYTHONPATH="$PWD/src"
python -m dpmcs scan examples/pilot_twin_prime_carrier --out build
python -m dpmcs verify build/pilot-twin-prime-carrier.bpdp.json
python -m dpmcs explode package.zip --out exploded_review_tree
python -m dpmcs dashboard build/packet.bpdp.json --out build/packet.html
```

## Audit boundary

The bundled public inventory is a repository-root and README-level observation dated 2026-08-10. Many public roots expose a monolithic ZIP together with README and LICENSE. The ZIP contents were not inspected in this web audit. This is recorded as review friction, not as a judgment about the internal mathematical work.


<!-- DIKWP-SOURCE-VISIBILITY-START -->
## Browse source / 浏览源码

[Source index / 源码入口](SOURCE_INDEX.md) expands the retained archive distribution into browsable files, with archive hashes and per-project provenance. Runtime tests: NOT_RUN.

原始压缩包 保留；新增可浏览源码、哈希与来源记录。运行与测试尚未执行，详情见源码入口。
<!-- DIKWP-SOURCE-VISIBILITY-END -->


## Related research navigation / 相关研究导航

Research navigation, not verified software dependencies. / 研究导航，不代表已验证的软件依赖关系。

- [Complete-Information-Theoretic-Mathematics-Problem-to-Certificate-Compiler](https://github.com/YucongDuan/Complete-Information-Theoretic-Mathematics-Problem-to-Certificate-Compiler)
- [Mathematical-Understanding-Genesis-Proof-Metabolism-and-Teachable-Regeneration-System-v1.0.0](https://github.com/YucongDuan/Mathematical-Understanding-Genesis-Proof-Metabolism-and-Teachable-Regeneration-System-v1.0.0)
- [Proof-Metabolism-Canonization-OS-PMCOS-](https://github.com/YucongDuan/Proof-Metabolism-Canonization-OS-PMCOS-)
- [DIKWP-MATH86-NATIVE81-ZERO-PRELOAD-ATLAS-v3.0.0](https://github.com/YucongDuan/DIKWP-MATH86-NATIVE81-ZERO-PRELOAD-ATLAS-v3.0.0)
- [Duan-Proof-Metabolism-Canonicalization-System-DPMCS-](https://github.com/YucongDuan/Duan-Proof-Metabolism-Canonicalization-System-DPMCS-)

## Current interface presentation

See [interface and authorship notes](INTERFACE_NOTES.md) for English coverage, report generation and validation scope.
