# SUSFS（simonpunk 上游，vendored）

来源：GitLab `simonpunk/susfs4ksu`，分支 `gki-android15-6.6`，commit `27dd26e169d1ccec7b4d48bb2d157aaa90bb18a5`
（拉取时间 2026-12-02）。

本目录是上游文件的 vendored 拷贝；其中 `10_enable_susfs_for_ksu.patch` 因为要追
tiann/KernelSU main 的接口变化，在本仓库内做过最小适配（见下）。其余文件和 50
号内核补丁保持上游原样，便于：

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
- `10_...patch` 在 tiann/KernelSU `main`（091ed0a7）上 **0 失败**（2026-12-02 记录；上游后续变动见下）；
- 叠加仓库自带的 `other_patch/69_hide_stuff.patch` 仍然 0 失败。

已适配（2026-12-16）：

- tiann/KernelSU `main` 提交 `6f02d30148555d8bed2ac4a2da8e8063013bfa59`
  （#4099 将 KSU 进程标记从 `TIF_SYSCALL_TRACEPOINT` 拆成独立标记）改了
  `kernel/hook/setuid_hook.c` 和 `kernel/policy/app_profile.c` 中补丁依赖的上下文。
  `10_enable_susfs_for_ksu.patch` 已同步适配这两个文件，现在对该提交
  `patch -p1 -F3 --dry-run` 为 **0 失败**；
- mt6991 的 `fastbuild_mt6991_ace5_ultra.yml` 在启用 SUSFS 且 `ksu_ref` 留空时，
  默认使用上述已验证提交，避免上游 main 再次变动导致构建被预检拦下。
  需要追新时显式填 `ksu_ref=main`；
  2026-12-16 全量构建验证通过：workflow run `49756414094`。
