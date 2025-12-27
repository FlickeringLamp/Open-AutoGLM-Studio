# Open-AutoGLM-Studio

## 项目介绍

这是一个个人学习项目，当前完成度较低。项目的核心之一 `phone_agent` 来自智谱开源的 [Open-AutoGLM](https://github.com/zai-org/Open-AutoGLM.git)。

本项目计划为 `phone_agent` 增加以下功能：
- 会话管理
- 上下文管理
- 前端界面
- 其他

## 部署

### 1. 克隆项目

```bash
git clone git@github.com:FlickeringLamp/Open-AutoGLM-Studio.git
cd Open-AutoGLM-Studio
```

### 2. 创建虚拟环境并安装依赖

```bash
# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
# Windows
venv\Scripts\activate

# 安装后端依赖
pip install -r requirements.txt
```

### 3. 安装前端依赖

```bash
cd frontend
npm install
cd ..
```

### 4. 创建环境配置文件

在项目根目录创建 `.env` 文件，并填写必要的配置（不需要""包裹）：

```
# 模型配置
OPENAI_API_KEY=your_api_key_here
BASE_URL=your_model_base_url
MODEL_NAME=your_model_name

# 其他配置...
```

### 5. 启动服务

启动后端服务：
```bash
python main.py
```

启动前端服务（新开一个终端）：
```bash
cd frontend
npm start
```

## 使用

### 1. 安卓环境准备

在使用本项目前，请确保您已准备好安卓环境：

1. **安装 ADB 工具**：
   - 下载官方 ADB [安装包](https://developer.android.com/tools/releases/platform-tools?hl=zh-cn)
   - 配置环境变量

2. **手机设置**：
   - 启用开发者模式：`设置-关于手机-版本号` 连续快速点击 10 次左右
   - 启用 USB 调试：`设置-开发者选项-USB 调试`
   - 部分机型可能需要重启设备才能生效

3. **安装 ADB Keyboard**：
   - 下载 [安装包](https://github.com/senzhk/ADBKeyBoard/blob/master/ADBKeyboard.apk)
   - 在手机设置中启用 ADB Keyboard

4. **连接设备**：
   - 使用 USB 数据线连接手机和电脑
   - 确认手机上点击「允许 USB 调试」
   - 运行 `adb devices` 确认设备已连接

详细环境准备步骤请参考：[backend/autoglm/README.md](backend/autoglm/README.md)

### 2. 使用前端界面

1. 确保后端服务已启动（运行在 `http://localhost:8001`）
2. 确保前端服务已启动（运行在 `http://localhost:3000`）
3. 在浏览器中打开 `http://localhost:3000`
4. 在前端界面输入指令即可与手机进行交互

**注意**：当前版本消息显示功能尚未完成，暂时需要开控制台或直接阅读后端输出。

## 项目结构

```
Open-AutoGLM-Studio/
├── main.py                 # FastAPI 后端入口
├── requirements.txt        # Python 依赖
├── backend/                # 后端代码
│   ├── autoglm/           # 智谱开源的 phone_agent
│   └── langgraph/         # 会话管理相关代码
└── frontend/              # React 前端代码
    ├── public/
    └── src/
        ├── components/    # React 组件
        └── services/      # API 服务
```

## 许可证

本项目采用 MIT 许可证，详见 [LICENSE](LICENSE) 文件。

**注意**：`backend/autoglm/` 目录下的代码来自智谱开源的 [Open-AutoGLM](https://github.com/zai-org/Open-AutoGLM.git)，该部分代码采用 Apache License 2.0 许可证，详见 [backend/autoglm/LICENSE](backend/autoglm/LICENSE) 文件。

## 注意事项

- 本项目仅供学习和研究使用
- 当前处于开发早期阶段，功能可能不完善
- 使用前请确保已正确配置手机环境和相关工具

## 贡献

欢迎提交 Issue 和 Pull Request！