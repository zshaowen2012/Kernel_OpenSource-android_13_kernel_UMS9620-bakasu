# UMS9620 (iFLY V1.06.5) Android 13 Kernel 5.4.210 + BakaSU

> **Fork 声明 / Attribution**
>
> 本仓库 Fork 自 **科大讯飞（iFLYTEK）开源的 UMS9620 Android 13 内核源码**
> `Kernel_OpenSource-android_13_kernel_UMS9620`（Linux 5.4.210）。
> 原内核源码及其中所有版权、SPDX / 许可证声明归科大讯飞及原权利人所有；
> 本仓库仅在其基础上进行下述修改，不代表科大讯飞官方发布或认可。

基于展锐开源内核 `Kernel_OpenSource-android_13_kernel_UMS9620`（Linux 5.4.210）
为 iFLYTEK UMS9620 SE50（固件 iFLY V1.06.5）定制的内核源码。

## 本仓库修改内容

1. `Makefile`：兼容 Clang 21 / LLD 21，仅对 Clang < 14 传递已移除的
   `-plugin-opt=-warn-stack-size` / `-fatal-warnings`。
2. `arch/arm64/Kconfig`：`STACKPROTECTOR_PER_TASK` 改为可关闭选项（默认关闭），
   保持与设备原厂 vendor 模块兼容（继续导出 `__stack_chk_guard`）。
3. `drivers/power/supply/cw221x_battery.c`：补齐 `read_cycle_from_sys` /
   `write_cycle_to_sys` 的 `int` 返回值类型。
4. 集成 BakaSU（原 ReSukiSU，https://github.com/Baka-SU/BakaSU ，
   commit `3048ad8f`，内核侧 GPL-2.0）非 GKI 手动 hook：
   - `drivers/kernelsu -> ../KernelSU/kernel`，修改 `drivers/Makefile`、`drivers/Kconfig`
   - `fs/stat.c`、`fs/exec.c`、`fs/open.c`、`kernel/reboot.c` 添加 `CONFIG_KSU_MANUAL_HOOK` 钩子
   - 内核配置：`CONFIG_KSU=y`、`CONFIG_KSU_MANUAL_HOOK=y`、
     `CONFIG_KSU_MANUAL_HOOK_AUTO_{SETUID,INITRC,INPUT}_HOOK=y`
5. 完整内核配置见 `arch/arm64/configs/ums9620_se50_ksu_defconfig`。
   `build_env.sh`、`pack_bootimg.py` 为构建与 boot 镜像打包脚本。

## 构建方法

工具链：Android NDK r29（Clang 21 / LLD 21）

```sh
export PATH=$HOME/android-ndk-r29/toolchains/llvm/prebuilt/linux-x86_64/bin:$PATH
export ARCH=arm64 LLVM=1 LLVM_IAS=1
export CROSS_COMPILE=aarch64-linux-gnu- CLANG_TRIPLE=aarch64-linux-gnu-
export KCFLAGS="-Wno-error -Wno-error=implicit-int"

make O=out_device ums9620_se50_ksu_defconfig
make -j$(nproc) O=out_device Image
```

生成 `out_device/arch/arm64/boot/Image`。

> 设备上的 vendor `.ko` 模块来自原厂固件，编译出的 `Image` 内核版本为
> `5.4.210-android12-9-668732-gb286db7ac1f5-dirty`，vermagic 与原厂模块匹配。

## 获取完整对应源码（含 BakaSU）

本仓库通过 git submodule 引用 BakaSU（固定 commit `3048ad8f707e6b72bb9f49da910a1a8e703f085a`）。
GitHub 自动生成的 ZIP / “Download source”包**不包含** submodule 内容，请使用：

```sh
git clone --recursive https://github.com/zshaowen2012/Kernel_OpenSource-android_13_kernel_UMS9620-bakasu.git
# 或者
git clone https://github.com/zshaowen2012/Kernel_OpenSource-android_13_kernel_UMS9620-bakasu.git
cd Kernel_OpenSource-android_13_kernel_UMS9620-bakasu
git submodule update --init --recursive
```

克隆并初始化后，`KernelSU/` 下即为完整 BakaSU 源码，其中 `KernelSU/kernel`
和 `KernelSU/uapi` 参与本内核编译（`drivers/kernelsu -> ../KernelSU/kernel`、
`KernelSU/kernel/include/uapi -> ../../uapi`）。

## 打包 boot 镜像（不随仓库分发）

`boot.img` 内含原厂 ramdisk / vbmeta，属于设备固件内容，本仓库**不包含**任何
原厂镜像或备份。请自行从自己的设备备份原厂当前槽位的 boot 镜像（slot a 用 `boot_a.img`，slot b 用 `boot_b.img`）后：

```sh
python3 pack_bootimg.py --template /path/to/stock/boot_b.img \
  --kernel out_device/arch/arm64/boot/Image \
  --out boot_custom_64M.img --keep-avb-footer
```

## 许可协议（GPLv2）

- Linux 内核源码：GPL-2.0 WITH Linux-syscall-note（见 `COPYING`、`LICENSES/`）。
- BakaSU 内核部分：GPL-2.0（见 `KernelSU/kernel/LICENSE`）；
  其用户态管理器为 GPL-3.0（见 `KernelSU/LICENSE`）。
- 本仓库对内核的修改同样以 GPL-2.0 发布，修改时间为 2026-12，
  修改者 zshaowen2012。保留原文件中的所有版权与 SPDX 声明。

## 未包含的内容

- 原厂 `boot.img` / `vendor_boot.img` / `dtbo.img` / `vbmeta*.img` / 任何设备分区备份
- 原厂 firmware、vendor 二进制与专有工具（spd_dump、FDL 等）
- 预编译的 boot 镜像或 kernel Image 二进制（如发布 Release，请在同一页面提供
  对应源码 tag 的获取方式以符合 GPLv2）
