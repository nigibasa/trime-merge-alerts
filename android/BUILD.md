# 编译合并提醒版 APK

版本 v1.0.1，应用版本 3.3.13-alerts.1，包名 `com.osfans.trime.mergealerts`。签名证书 SHA-256 为 `f53157a8bb2fad9aafd6fc1673576dacaca6f809734a2b8af19c9fbf0ff93efa`。

## 输入文件与构建

本版在 [Trime v3.3.13](https://github.com/osfans/trime/tree/b5cad1a49095a3652e9188982de400ca3a653f37) 上应用 [功能补丁](../merge-alerts.patch) 和 [打包补丁](release.patch)。前者处理后台合并提醒和诊断摘要，后者分配独立的应用 ID、版本和显示名称，并允许直接使用官方已经编译的引擎。Gradle 不读取本机 Git 姓名或私人远程地址。

使用 Python 3.10+、Git、JDK 21、Android SDK Platform 37 和 Build Tools 37.0.0。设置 `JAVA_HOME` 和 `ANDROID_HOME`。本次发布使用 Gradle 9.8.2。请在干净的本仓库目录中执行以下命令。

```sh
python android/prepare.py
cd trime
gradle :app:assembleRelease
```

脚本校验源码和四个 APK 的 SHA-256，应用补丁并生成编译目录。缓存放在 `cache/`。如有现成的缓存可传入 `--cache`，如需保留上次结果可用 `--out` 指定另一个不存在的目录。Gradle 初次运行需获取依赖。生成的未签名文件位于 `app/build/outputs/apk/release/app-release-unsigned.apk`。请在本地使用自己的密钥和 Android SDK 的 apksigner 签名。密钥不同无法覆盖本项目的签名版本。

发布附件中的源码归档包含本仓库文件和 `trime/` 下已应用补丁的 Android 工程。可直接进入 `trime/` 编译。目录中保留了四种 ABI 的官方原生库和内置数据。构建输出、个人设置以及签名材料不在归档内。

## 上游源码与许可

安装包使用[同文 v3.3.13 官方发行文件](https://github.com/osfans/trime/releases/tag/v3.3.13)内的 `librime_jni.so`，覆盖 arm64-v8a、armeabi-v7a、x86_64 和 x86。内置方案、词库、OpenCC 数据、校验清单和 Android 依赖清单取自同版本 arm64-v8a 包。每份 APK 的文件名与摘要见 [prepare.py](prepare.py)。应用的 Kotlin 代码和 Android 资源由本项目重新编译。版本时间是固定的发布日时间，重新构建的签名和 ZIP 字节可能不同。

未修改的引擎、插件和内置数据可从[对应版本的源码列表](notices/README.md)取得。以下命令在一个独立目录中获取上游记录的全部子模块和原生构建脚本。使用上游要求的 NDK、CMake、Gradle 和 Make 环境，详见[上游说明](https://github.com/osfans/trime/blob/b5cad1a49095a3652e9188982de400ca3a653f37/README_sc.md)。

```sh
git clone --branch v3.3.13 https://github.com/osfans/trime.git trime-native
cd trime-native
git checkout --detach b5cad1a49095a3652e9188982de400ca3a653f37
git submodule update --init --recursive
make release
```

上游 Makefile 会应用 Lua 补丁。若要使用自行修改的原生库，请将新的各架构库放入本工程的 `app/src/main/jniLibs/<ABI>/` 并重新编译。修改词库时还需重新生成数据校验清单。

本项目为非官方修改版。保留上游版权及许可，详见 [GPL](../LICENSE) 与[第三方许可](notices/README.md)。
