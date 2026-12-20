# SPDX-License-Identifier: GPL-2.0-only

export PATH=$HOME/android-ndk-r29/toolchains/llvm/prebuilt/linux-x86_64/bin:$PATH
export ARCH=arm64
export LLVM=1
export LLVM_IAS=1
export CROSS_COMPILE=aarch64-linux-gnu-
export CLANG_TRIPLE=aarch64-linux-gnu-
export KCFLAGS="-Wno-error -Wno-error=implicit-int"
