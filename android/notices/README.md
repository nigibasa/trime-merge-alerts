# Third-party sources and notices

Trime Merge Alerts is an independent modification of [Trime v3.3.13](https://github.com/osfans/trime/releases/tag/v3.3.13). Copyright belongs to the upstream authors. See [Trime contributors](trime-AUTHORS.txt) and the license texts below. The public patch, build instructions and source package are available from the release that provides this APK.

## Source revisions

The Trime source tree pins the native and Rime data submodules. The librime revision in turn pins its C++ dependencies. Boost 1.92.0 follows the version in [Boost.cmake](https://github.com/osfans/trime/blob/b5cad1a49095a3652e9188982de400ca3a653f37/app/src/main/jni/cmake/Boost.cmake). Use this revision list for native sources where the generated Android library inventory differs. The app also provides an Android dependency inventory in its open source licenses screen.

| Component and source revision | Terms | Local notice |
| --- | --- | --- |
| [osfans/trime @ b5cad1a49095](https://github.com/osfans/trime/tree/b5cad1a49095a3652e9188982de400ca3a653f37) | GPL-3.0 or later | [trime-LICENSE.txt](trime-LICENSE.txt) |
| [WhiredPlanck/StorageAccess @ 2.0.0](https://github.com/WhiredPlanck/StorageAccess/tree/2.0.0) | Apache-2.0 | [StorageAccess-LICENSE.txt](StorageAccess-LICENSE.txt) |
| [rime/rime-essay @ 0766c929ec3e](https://github.com/rime/rime-essay/tree/0766c929ec3e578c2c80861e988decd3703a1c3d) | LGPL-3.0 | [essay-LICENSE.txt](essay-LICENSE.txt) |
| [rime/rime-luna-pinyin @ 46acf03142c1](https://github.com/rime/rime-luna-pinyin/tree/46acf03142c12b5aeed7002675046bf7255eed35) | LGPL-3.0 | [luna-pinyin-LICENSE.txt](luna-pinyin-LICENSE.txt) |
| [rime/rime-prelude @ 3803f0945807](https://github.com/rime/rime-prelude/tree/3803f09458072e03b9ed396692ce7e1d35c88c95) | LGPL-3.0 | [prelude-LICENSE.txt](prelude-LICENSE.txt) |
| [rime/rime-stroke @ 7c9874c6b2e0](https://github.com/rime/rime-stroke/tree/7c9874c6b2e0b94947653e9a7de6f99623ff27e4) | LGPL-3.0 | [stroke-LICENSE.txt](stroke-LICENSE.txt) |
| [BYVoid/OpenCC @ 025f371dc76b](https://github.com/BYVoid/OpenCC/tree/025f371dc76b598d77384fbdab90c937471844d8) | Apache-2.0 | [opencc-LICENSE.txt](opencc-LICENSE.txt) |
| [rime/librime @ 56737cd29a4d](https://github.com/rime/librime/tree/56737cd29a4d393a104a2098ece3697aa2810465) | BSD-3-Clause | [librime-LICENSE.txt](librime-LICENSE.txt) |
| [hchunhui/librime-lua @ 6da5d6cedb85](https://github.com/hchunhui/librime-lua/tree/6da5d6cedb853380ed1b5b9b6979cb1a9c028353) | BSD-3-Clause | [librime-lua-LICENSE.txt](librime-lua-LICENSE.txt) |
| [hchunhui/librime-lua @ 9e5bb71db154](https://github.com/hchunhui/librime-lua/tree/9e5bb71db1544913f8005dadc3df8439c00d08b7) | Lua 5.4 (MIT) | [lua-LICENSE.txt](lua-LICENSE.txt) |
| [lotem/librime-octagram @ bd12863f45fb](https://github.com/lotem/librime-octagram/tree/bd12863f45fbbd5c7db06d5ec8be8987b10253bf) | GPL-3.0 | [librime-octagram-LICENSE.txt](librime-octagram-LICENSE.txt) |
| [rime/librime-predict @ 67c2881914a0](https://github.com/rime/librime-predict/tree/67c2881914a0242fc14ec7d6877782771b75800c) | BSD-3-Clause | [librime-predict-LICENSE.txt](librime-predict-LICENSE.txt) |
| [boostorg/boost @ boost-1.92.0](https://github.com/boostorg/boost/tree/boost-1.92.0) | BSL-1.0 | [boost-LICENSE_1_0.txt](boost-LICENSE_1_0.txt) |
| [google/glog @ 7b134a5c82c0](https://github.com/google/glog/tree/7b134a5c82c0c0b5698bb6bf7a835b230c5638e4) | BSD-3-Clause | [glog-COPYING.txt](glog-COPYING.txt) |
| [google/leveldb @ bb74ef739973](https://github.com/google/leveldb/tree/bb74ef739973a70ca9f0d90788a1da89b788c0ad) | BSD-3-Clause | [leveldb-LICENSE.txt](leveldb-LICENSE.txt) |
| [s-yata/marisa-trie @ 3e87d53b78e1](https://github.com/s-yata/marisa-trie/tree/3e87d53b78e15f2f43783d5e376561a8c9722051) | BSD-2-Clause option | [marisa-trie-COPYING.md](marisa-trie-COPYING.md) |
| [google/snappy @ 9c28114a3886](https://github.com/google/snappy/tree/9c28114a38866f6deeaa826db918293bc28ae410) | BSD and bundled notices | [snappy-COPYING.txt](snappy-COPYING.txt) |
| [jbeder/yaml-cpp @ 56e3bb550c91](https://github.com/jbeder/yaml-cpp/tree/56e3bb550c91fd7005566f19c079cb7a503223cf) | MIT | [yaml-cpp-LICENSE.txt](yaml-cpp-LICENSE.txt) |

## Additional acknowledgements

- Darts-clone notices from [librime](librime-COPYING.darts-clone.txt) and [OpenCC](opencc-darts-COPYING.md).
- The [Lua license](lua-LICENSE.txt) is extracted from [lua5.4/lua.h](https://raw.githubusercontent.com/hchunhui/librime-lua/9e5bb71db1544913f8005dadc3df8439c00d08b7/lua5.4/lua.h). Trime applies [lua.patch](https://github.com/osfans/trime/blob/b5cad1a49095a3652e9188982de400ca3a653f37/patches/lua.patch) in its release build.
- The bundled dictionaries and schemes retain their own credits in the original text files. See the [OpenCC source tree](https://github.com/BYVoid/OpenCC/tree/025f371dc76b598d77384fbdab90c937471844d8/data) for conversion data and [Unicode data terms](https://www.unicode.org/license.txt).
- [Unicode license](Unicode-LICENSE.txt).
