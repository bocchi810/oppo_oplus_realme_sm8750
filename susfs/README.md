# SUSFS（simonpunk 上游，vendored）

来源：GitLab `simonpunk/susfs4ksu`，分支 `gki-android15-6.6`，commit `27dd26e169d1ccec7b4d48bb2d157aaa90bb18a5`
（拉取时间 2026-12-02）。

本目录是**原样拷贝**，不做二次修改，便于：

1. 构建时不依赖第三方仓库可用性（GitHub/GitLab 抖动不再影响出包）；
2. 版本可追溯——升级只需替换本目录内容并更新本文件的 commit。

| 文件 | 作用 |
|---|---|
| `50_add_susfs_in_gki-android15-6.6.patch` | 内核侧 SUSFS 补丁（27 个文件） |
| `fs/susfs.c` | SUSFS 内核实现，patch 依赖，需先落到 `fs/susfs.c` |
| `include/linux/susfs.h`、`susfs_def.h` | SUSFS 头文件 |
| `10_enable_susfs_for_ksu.patch` | 原版 KernelSU(tiann) 侧接入补丁 |

已验证（2026-12-02）：

- `50_...patch` 在 6.6.118 OKI 源码上 `patch --dry-run` **0 失败**（cctv18 旧分支版本有 2 处失败）；
- `10_...patch` 在 tiann/KernelSU `main`（091ed0a7）上 **0 失败**，因此不再需要把 KernelSU 回退到旧提交；
- 叠加仓库自带的 `other_patch/69_hide_stuff.patch` 仍然 0 失败。
