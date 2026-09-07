# GitHub消化化迁移规范

## 当前常见结构

```text
repository/
  package.zip
  README.md
  LICENSE
```

这种结构适合下载发行，不适合共同体逐文件审阅。推荐保留ZIP，同时新增可浏览镜像：

```text
repository/
  README.md
  CLAIM_LAYERS.md
  OPEN_BRIDGES.json
  FRICTION_MAP.md
  bpdp.json
  reports/
  src/
  formal/              # 可选
  certificates/
  examples/
  figures/
  talks/20min.md
  talks/50min.md
  talks/90min.md
  reviews/
  teaching/
  tests/
  release/package.zip
  MANIFEST.sha256
```

稳定路径使审阅者能够逐行引用、提交Issue、建立PR、运行CI、比较版本和局部复用。`dpmcs explode`可安全展开ZIP到本地审阅树，但发布者仍需在公开仓库提交展开后的结构。
