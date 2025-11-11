# AutoFinderApp: 安卓端动态目标识别工具

一个基于 Kivy 开发的跨平台应用，支持在安卓端动态修改识别目标，无需重新打包或修改代码。


## 🚀 项目功能

- 🔍 **动态目标识别**：用户可在界面输入任意目标文本（如“ADJD”“NEWS”），程序自动在模拟页面中检索匹配内容。
- 💾 **本地配置持久化**：目标内容保存至 `config.json`，下次启动自动加载。
- 📱 **安卓端无缝运行**：通过 Buildozer 打包后，可直接在安卓手机上安装使用。


## 📦 技术栈

- 框架：Kivy `2.3.0`
- 语言：Python `3.8+`
- 打包工具：Buildozer


## 🛠️ 快速使用（本地开发环境）

### 1. 环境搭建

```bash
# 1. 克隆项目（或本地创建）
git clone <你的仓库地址>
cd AutoFinderApp

# 2. 创建虚拟环境（可选但推荐）
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# 3. 安装依赖
pip install kivy==2.3.0
```

### 2. 运行程序

```bash
python main.py
```

启动后界面操作流程：
1. 在“输入要查找的文字”框中输入目标（如“ADJD”）；
2. 点击「保存目标」，此时自动生成 `config.json`；
3. 点击「开始查找」，程序模拟页面滚动并检索目标；
4. 找到目标后自动停止，日志区会输出检测过程。


## 📱 安卓端打包与安装

### 1. 依赖安装（仅 Ubuntu 环境推荐，Windows 需用虚拟机）

```bash
# 安装 Buildozer 及系统依赖
pip install buildozer==1.4.0
sudo apt install python3-pip python3-dev git openjdk-8-jdk android-sdk-platform-tools
```

### 2. 配置 `buildozer.spec`

参考[安卓端打包避坑指南](#)，修改 `buildozer.spec` 中的包名、权限、SDK 版本等配置。

### 3. 打包 APK

```bash
buildozer android debug
```

打包完成后，APK 文件位于 `bin/` 目录下，通过 USB 传输到安卓手机安装即可。


## 📂 项目结构

```
AutoFinderApp/
│
├── main.py          # 核心逻辑（目标识别、配置读写）
├── autofinder.kv    # 界面布局
├── config.json      # （自动生成）存储目标配置
├── buildozer.spec   # 安卓打包配置
└── README.md        # 项目说明（本文档）
```


## 🎯 自定义扩展

- **替换模拟数据为真实识别**：若需对接 OCR 识别真实页面，可修改 `simulate_scroll` 方法，接入 `pytesseract` 等 OCR 库。
- **添加更多界面交互**：在 `autofinder.kv` 中扩展布局，支持目标列表、历史记录等功能。


## 📝 注意事项

- 安卓端 `config.json` 存储在应用私有目录（卸载应用会删除，如需备份可手动导出）。
- 若界面出现文字方块，需[配置中文字体](#)解决 Kivy 字体渲染问题。


---

通过以上 README 文档，用户可快速理解项目功能、部署流程和扩展方向，同时也能清晰感知项目的技术价值和使用场景。