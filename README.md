# shc-yeepay / upjar

一个 Python 命令行包装工具，用于执行同目录下的 `_upjar.sh` 脚本，并可将所有文件打包为单个 Windows 可执行文件 `upjar.exe`。

## 文件说明

| 文件 | 说明 |
| --- | --- |
| `run_upjar.py` | 主脚本：定位并执行 `_upjar.sh`，透传命令行参数 |
| `_upjar.sh` | 实际执行的 shell 脚本（当前为占位实现，替换为真实逻辑） |
| `upjar.spec` | PyInstaller 构建配置（已包含 `_upjar.sh` 数据文件） |
| `build_upjar.cmd` | 一键重新打包脚本 |
| `dist/upjar.exe` | 打包产物（单文件可执行程序，由 `.gitignore` 排除，不纳入版本库） |

## 直接运行（源码方式）

需要 Python 3.10+，以及系统中有 `bash`（Git Bash / WSL / Linux 均可）。

```sh
python run_upjar.py                # 直接执行 _upjar.sh
python run_upjar.py arg1 arg2      # 附加参数原样透传给 _upjar.sh
python run_upjar.py --cwd /some/path arg1   # 指定工作目录（默认：脚本所在目录）
```

## 使用打包后的 exe

```sh
dist\upjar.exe arg1 arg2
dist\upjar.exe --help
```

exe 运行时的行为：

- 优先使用**紧挨着 exe 的同目录 `_upjar.sh`**，便于在不重新打包的情况下修改 shell 逻辑；
- 若不存在，则使用打包进 exe 的内置副本；
- 默认工作目录为 exe 所在目录（可用 `--cwd` 覆盖）；
- 退出码与 `_upjar.sh` 一致。

## 重新打包

修改 `run_upjar.py` 或 `_upjar.sh` 后，运行：

```sh
build_upjar.cmd
```

等价于：

```sh
py -3.12 -m PyInstaller upjar.spec --noconfirm
```

构建产物输出到 `dist\upjar.exe`（Python 版本不同时请调整 `build_upjar.cmd` 中的 `3.12`）。
