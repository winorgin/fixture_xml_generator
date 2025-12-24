夹具 XML 生成器

功能
- 输入夹具编码、夹具编号、厚度、颜色、材料、收缩率(ExpansionFactor)
- 材料下拉框：氧化锆、树脂、Peek、钛合金、铝、钴铬
- 根据输入生成符合格式的 XML 文件

材料映射
- 氧化锆 -> Zirk
- 树脂 -> Pmma
- Peek -> Peek
- 钛合金 -> Ti
- 铝 -> Ti
- 钴铬 -> Cocr

收缩率限制
- ExpansionFactor 的全局取值范围：1.0 到 1.3
- 锆块(氧化锆)收缩率限制：1.0 到 1.3

运行（需要 Python）

1. 直接运行（Linux / macOS / Windows 已安装 Python）

```bash
python fixture_xml_generator.py
```

2. 打包为 exe（Windows）

安装 PyInstaller：

```bash
pip install pyinstaller
```

使用 PyInstaller 打包（在项目目录下执行）：

```bash
pyinstaller --onefile --windowed fixture_xml_generator.py
```

生成的可执行文件位于 `dist/fixture_xml_generator.exe`。

备注
- 脚本使用 Tkinter（Python 标准库）实现 GUI，不需要额外 GUI 库。
- 如果需要更复杂的字段或批量生成，可再扩展。