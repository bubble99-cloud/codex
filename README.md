# codex

一个只用 Python 标准库的示例项目，用于检查本地或云端工作区能否运行 Python、读取项目文件并执行测试。

## 运行

在仓库根目录执行以下命令。若系统使用 `python3` 或 Windows 的 `py` 启动 Python，请替换命令中的 `python`。

```sh
python main.py
python -m unittest -v
```

第一条命令会读取本文件的一级标题，并打印项目名和实际运行的 Python 版本。例如：

```text
Project: codex
Python: 3.12.4
```

第二条命令会检查标题读取、错误处理和命令行输出。测试通过时，最后一行是 `OK`。

## 依赖

使用 Python 3.9 或更高版本即可。当前无需安装第三方包，也无需设置 API 密钥。
