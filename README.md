# Linux Kernel for iFLYTEK UMS9620_SE50_S30PRO with BakaSU

## 警告 / WARNING

> 这是一个 AI 辅助完成的项目（内核修改、编译与打包过程有 AI 参与，包括这个 README.md），按现状提供。
> 不保证可用性，刷机风险自负。
> 如果你是来尝试构建一个原版的 kernel（不含 BakaSU），建议你去源头
> https://github.com/iflytek/Kernel_OpenSource/tree/android_13_kernel_UMS9620
> 那里下载编译。

- **构建必须 `git clone --recursive`。GitHub 的 "Download ZIP" 以及 Release 自动生成的
  "Source code (zip/tar.gz)" 都不包含子模块，源码不完整。**
- **BakaSU 的源码不直接存放在本仓库的对象库中**：本仓库通过 git submodule 引用
  `KernelSU -> https://github.com/Baka-SU/BakaSU`，固定 commit
  `3048ad8f707e6b72bb9f49da910a1a8e703f085a`。
  克隆后 `KernelSU/` 目录下是 BakaSU 对应 commit 的完整源码；本内核构建只使用其中的
  `kernel/` 和 `uapi/` 部分。
- **没有关闭 AVB 校验的情况下，不要把 boot 镜像尾部的 vbmeta / `AVBf` footer 删掉**，
  否则 Android 第一阶段 `libfs_avb` 会报 `avb_slot_verify failed, result: 6`，导致无法开机。
- 本内核只在我的设备 **iFLYTEK UMS9620_SE50_S30PRO（iFLY V1.06.5，Android 13）** 上测试能开机，
  **不保证能在其他设备/其他固件上运行**。
- 本仓库只包含内核源码与构建脚本，**不包含** 原厂 `boot.img`、`vendor_boot.img`、`vbmeta*.img`、
  设备分区备份或专有固件/工具。
- 详细修改内容、构建方法、Fork 声明与 GPLv2 许可说明见
  [`README_UMS9620_SE50.md`](README_UMS9620_SE50.md)。

## 许可证 / License

本仓库是 **科大讯飞（iFLYTEK）开源的 UMS9620 Android 13 内核源码**
（`Kernel_OpenSource-android_13_kernel_UMS9620`）的修改版，并集成了 BakaSU 的内核部分。

- **Linux 内核源码**：整体按 **GPL-2.0 WITH Linux-syscall-note** 提供
  （见 `COPYING` 和 `LICENSES/`；个别文件头部另有 SPDX 标识的以文件自身声明为准）。
- **UAPI 头文件**：`GPL-2.0-only WITH Linux-syscall-note`。
- **本仓库对内核的修改**：按 **GPL-2.0-only** 发布（修改者 zshaowen2012，2026-12）。
- 本仓库中由本项目编写的 `build_env.sh`、`pack_bootimg.py` 按 **GPL-2.0-only** 发布。
- 本仓库的 git 对象库不包含 BakaSU 源码文件；`KernelSU/` 由接收者通过 `git submodule`
  从上游获取。本内核构建只使用 `KernelSU/kernel/` 和 `KernelSU/uapi/`。
- **BakaSU 子模块**：按其自身仓库的许可证提供。
  - `KernelSU/kernel/`：GPL-2.0-only，用于本内核构建。
  - `KernelSU/uapi/`：GPL-2.0-only WITH Linux-syscall-note，用于本内核构建。
  - `KernelSU` 的 manager/userspace 部分：GPL-3.0-or-later。该部分**不参与本内核构建，
    不链接进内核二进制，也不作为本内核的一部分分发**。接收者如使用 BakaSU manager，
    应遵守 BakaSU 仓库自身的许可证。
  - BakaSU 的美术/视觉文件：按其 `ASSETS_LICENSE.md` / `ASSETS_LICENSE.zh-CN.md` 提供。
- 本仓库新增修改的版权归相应修改者所有，并按 GPL-2.0-only 许可。
- 本仓库**不包含**原厂 `boot.img`、`vendor_boot.img`、`vbmeta*.img`、设备分区备份或专有固件/工具。

如果你分发编译好的内核镜像，GPLv2 要求你同时让接收者能够获得**完整对应源码**。
对应源码包括：本仓库当前 commit 的完整内核源码、上述 BakaSU 子模块的固定 commit、
构建所用的 defconfig/.config、构建脚本以及 `pack_bootimg.py`。

## 获取完整对应源码

本仓库通过 git submodule 引用 BakaSU。要获得完整源码：

```bash
git clone --recursive https://github.com/zshaowen2012/Kernel_OpenSource-android_13_kernel_UMS9620-bakasu.git
cd Kernel_OpenSource-android_13_kernel_UMS9620-bakasu
```
如果已经 clone 但没加 --recursive：
```bash
git submodule update --init --recursive
```
克隆完成后，KernelSU/ 目录下即为 BakaSU 对应 commit 的源码
本内核二进制对应的源码版本 = 本仓库当前 commit + BakaSU 子模块 commit 3048ad8f707e6b72bb9f49da910a1a8e703f085a
> 分享编译好的镜像时，请给出本仓库固定 tag/commit 的链接，
> 并注明 BakaSU 子模块 commit `3048ad8f707e6b72bb9f49da910a1a8e703f085a`；
> 不要只给 `main` 分支链接。

## Q1: 为什么有这个仓库？

我想给亲戚分享编译好的成品镜像，但按照 **GPL v2** 协议，分发二进制时必须同时提供对应的完整源码，
每次分享都发一个至少 500MB 的源码压缩包不现实，所以把源码放在这里，到时候直接给这个链接即可（克隆时记得 `--recursive`）

## Q2: 为什么说不一定能在所有设备上运行？

因为我只在自己的设备上测试过（能开机），没有在其他设备/固件版本上验证过，之后就把这份源码放到这里了
不同固件版本的 vendor 模块、dtbo、分区布局或内核配置可能存在差异，
所以刷机前请务必备份原厂当前槽位boot镜像，比如 `boot_a.img` 或 `boot_b.img` ，
在fastboot模式里用fastboot getvar current-slot获取，并确认可以回刷

---

## 构建方法（简要）
需要：Android NDK r29（Clang 21 / LLD 21）、`aarch64-linux-gnu-` binutils、GNU make

```bash
# 1. 克隆源码（必须带 --recursive 拉取 BakaSU 子模块）
git clone --recursive https://github.com/zshaowen2012/Kernel_OpenSource-android_13_kernel_UMS9620-bakasu.git
cd Kernel_OpenSource-android_13_kernel_UMS9620-bakasu
# 如果已经 clone 但没加 --recursive：
# git submodule update --init --recursive
# 2. 配置工具链
export PATH=/path/to/android-ndk-r29/toolchains/llvm/prebuilt/linux-x86_64/bin:$PATH
export ARCH=arm64 LLVM=1 LLVM_IAS=1
export CROSS_COMPILE=aarch64-linux-gnu- CLANG_TRIPLE=aarch64-linux-gnu-
export KCFLAGS="-Wno-error -Wno-error=implicit-int"
# 3. 编译内核 Image
make O=out_device ums9620_se50_ksu_defconfig
make -j$(nproc) O=out_device Image
# 产物：out_device/arch/arm64/boot/Image
# 4. 打包 boot 镜像（把 --template 换成你自己设备备份的原厂 boot 镜像）
#    先 fastboot getvar current-slot 确认槽位：
#    slot b 用 boot_b.img；slot a 用 boot_a.img，不要跨槽混用
python3 pack_bootimg.py \
  --template /path/to/stock/boot_b.img \
  --kernel out_device/arch/arm64/boot/Image \
  --out boot_ksu_64M.img \
  --keep-avb-footer
```

> 注意：`--template` 必须使用你自己设备备份的原厂当前槽位镜像（`boot_a.img` 或 `boot_b.img`）；
> `--keep-avb-footer` 必须保留，否则未关闭 AVB 时无法开机。
> 本构建只编译 `Image`，设备上的 vendor 模块仍使用原厂固件自带的 `.ko`，因此不需要 `make modules`
> 详细修改说明与完整构建文档见 [`README_UMS9620_SE50.md`](README_UMS9620_SE50.md)。

---

<以下是原内核源码自带的 README.md 内容>


# How do I submit patches to Android Common Kernels

1. BEST: Make all of your changes to upstream Linux. If appropriate, backport to the stable releases.
   These patches will be merged automatically in the corresponding common kernels. If the patch is already
   in upstream Linux, post a backport of the patch that conforms to the patch requirements below.

2. LESS GOOD: Develop your patches out-of-tree (from an upstream Linux point-of-view). Unless these are
   fixing an Android-specific bug, these are very unlikely to be accepted unless they have been
   coordinated with kernel-team@android.com. If you want to proceed, post a patch that conforms to the
   patch requirements below.

# Common Kernel patch requirements

- All patches must conform to the Linux kernel coding standards and pass `script/checkpatch.pl`
- Patches shall not break gki_defconfig or allmodconfig builds for arm, arm64, x86, x86_64 architectures
(see  https://source.android.com/setup/build/building-kernels)
- If the patch is not merged from an upstream branch, the subject must be tagged with the type of patch:
`UPSTREAM:`, `BACKPORT:`, `FROMGIT:`, `FROMLIST:`, or `ANDROID:`.
- All patches must have a `Change-Id:` tag (see https://gerrit-review.googlesource.com/Documentation/user-changeid.html)
- If an Android bug has been assigned, there must be a `Bug:` tag.
- All patches must have a `Signed-off-by:` tag by the author and the submitter

Additional requirements are listed below based on patch type

## Requirements for backports from mainline Linux: `UPSTREAM:`, `BACKPORT:`

- If the patch is a cherry-pick from Linux mainline with no changes at all
    - tag the patch subject with `UPSTREAM:`.
    - add upstream commit information with a `(cherry-picked from ...)` line
    - Example:
        - if the upstream commit message is
```
        important patch from upstream

        This is the detailed description of the important patch

        Signed-off-by: Fred Jones <fred.jones@foo.org>
```
        - then Joe Smith would upload the patch for the common kernel as
```
        UPSTREAM: important patch from upstream

        This is the detailed description of the important patch

        Signed-off-by: Fred Jones <fred.jones@foo.org>

        Bug: 135791357
        Change-Id: I4caaaa566ea080fa148c5e768bb1a0b6f7201c01
        (cherry-picked from c31e73121f4c1ec41143423ac6ce3ce6dafdcec1)
        Signed-off-by: Joe Smith <joe.smith@foo.org>
```

- If the patch requires any changes from the upstream version, tag the patch with `BACKPORT:`
instead of `UPSTREAM:`.
    - use the same tags as `UPSTREAM:`
    - add comments about the changes under the `(cherry-picked from ...)` line
    - Example:
```
        BACKPORT: important patch from upstream

        This is the detailed description of the important patch

        Signed-off-by: Fred Jones <fred.jones@foo.org>

        Bug: 135791357
        Change-Id: I4caaaa566ea080fa148c5e768bb1a0b6f7201c01
        (cherry-picked from c31e73121f4c1ec41143423ac6ce3ce6dafdcec1)
        [ Resolved minor conflict in drivers/foo/bar.c ]
        Signed-off-by: Joe Smith <joe.smith@foo.org>
```

## Requirements for other backports: `FROMGIT:`, `FROMLIST:`,

- If the patch has been merged into an upstream maintainer tree, but has not yet
been merged into Linux mainline
    - tag the patch subject with `FROMGIT:`
    - add info on where the patch came from as `(cherry picked from commit <sha1> <repo> <branch>)`. This
must be a stable maintainer branch (not rebased, so don't use `linux-next` for example).
    - if changes were required, use `BACKPORT: FROMGIT:`
    - Example:
        - if the commit message in the maintainer tree is
```
        important patch from upstream

        This is the detailed description of the important patch

        Signed-off-by: Fred Jones <fred.jones@foo.org>
```
        - then Joe Smith would upload the patch for the common kernel as
```
        FROMGIT: important patch from upstream

        This is the detailed description of the important patch

        Signed-off-by: Fred Jones <fred.jones@foo.org>

        Bug: 135791357
        (cherry picked from commit 878a2fd9de10b03d11d2f622250285c7e63deace
         https://git.kernel.org/pub/scm/linux/kernel/git/foo/bar.git test-branch)
        Change-Id: I4caaaa566ea080fa148c5e768bb1a0b6f7201c01
        Signed-off-by: Joe Smith <joe.smith@foo.org>
```


- If the patch has been submitted to LKML, but not accepted into any maintainer tree
    - tag the patch subject with `FROMLIST:`
    - add a `Link:` tag with a link to the submittal on lore.kernel.org
    - if changes were required, use `BACKPORT: FROMLIST:`
    - Example:
```
        FROMLIST: important patch from upstream

        This is the detailed description of the important patch

        Signed-off-by: Fred Jones <fred.jones@foo.org>

        Bug: 135791357
        Link: https://lore.kernel.org/lkml/20190619171517.GA17557@someone.com/
        Change-Id: I4caaaa566ea080fa148c5e768bb1a0b6f7201c01
        Signed-off-by: Joe Smith <joe.smith@foo.org>
```

## Requirements for Android-specific patches: `ANDROID:`

- If the patch is fixing a bug to Android-specific code
    - tag the patch subject with `ANDROID:`
    - add a `Fixes:` tag that cites the patch with the bug
    - Example:
```
        ANDROID: fix android-specific bug in foobar.c

        This is the detailed description of the important fix

        Fixes: 1234abcd2468 ("foobar: add cool feature")
        Change-Id: I4caaaa566ea080fa148c5e768bb1a0b6f7201c01
        Signed-off-by: Joe Smith <joe.smith@foo.org>
```

- If the patch is a new feature
    - tag the patch subject with `ANDROID:`
    - add a `Bug:` tag with the Android bug (required for android-specific features)

