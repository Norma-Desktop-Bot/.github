# Norma Desktop Bot

[组织首页](profile/README.md) · [项目调研](https://github.com/Norma-Desktop-Bot/norma-core/blob/main/docs/01-research.md) · [总体架构](https://github.com/Norma-Desktop-Bot/norma-core/blob/main/docs/03-architecture.md) · [联调计划](TODO.md)

组织代码由四个仓库组成。把它们并排克隆，保留目录名。获取私有仓库需先有组织相应权限。只看三维试演时单独克隆 Studio 即可。

```sh
mkdir -p Norma && cd Norma
for repo in .github norma-core norma-studio norma-firmware norma-hardware
do
  git clone "https://github.com/Norma-Desktop-Bot/$repo.git"
done
```

在 Apple Silicon Mac 上用 Finder 双击 Core 根目录的「启动 Norma.command」。首次启动会联网准备本地模型。电脑聊天需要 Core 和 Studio。Studio 中的 design/preview.html 可直接用支持 WebGL 2 的浏览器打开。

| 阶段 | 任务入口 | 交付标准 |
|---|---|---|
| M0–1 | [Core](https://github.com/Norma-Desktop-Bot/norma-core/blob/main/TODO.md) | 可聊、可打断、可撤回偏好 |
| M0–2 | [Studio](https://github.com/Norma-Desktop-Bot/norma-studio/blob/main/TODO.md) | 对话、表情、动作与模拟器一致 |
| M2–3 | [Firmware](https://github.com/Norma-Desktop-Bot/norma-firmware/blob/main/TODO.md) | 上电静止，点屏，三键，串口联调 |
| M2–4 | [Hardware](https://github.com/Norma-Desktop-Bot/norma-hardware/blob/main/TODO.md) | 首批选型、试装、单轴测试再上双轴 |

变更串口字段先更新 Core 协议与样例，同步 Firmware 测试。更改硬件孔位后重新生成模型，同步到 Studio 并重建预览。开源许可和再分发范围由项目所有者确定。请勿提交私人对话、模型权重、凭证、签名文件或个人配置。

## 复测

在五个仓库的父目录运行 `python3 -B .github/verify.py`。基础项要求 Python 3.11+ 与 Node 22，检查跨仓文档、GLB 与两个离线页面、Core 单元测试及 Studio 的动作、按键、录音状态。另用模拟示范核对[三维练习室](https://github.com/Norma-Desktop-Bot/norma-studio/blob/main/design/expression.html)与 Core 的 15 组预测和备用预设。详见[训练方案](https://github.com/Norma-Desktop-Bot/norma-core/blob/main/docs/14-expression-control.md)。

可独立追加下列选项。检查不会自动连接或刷写板卡。

| 参数 | 准备工作 | 内容 |
|---|---|---|
| --host | C99 编译器，用 CC 可指定 zig cc | Python 与 C 表情比对、去抖和看门狗 |
| --usb | macOS 或 Linux，pyserial 3.5 | 真实 HTTP 与虚拟串口 |
| --voice | Apple Silicon Mac，启动器安装的 Python 环境、中文声音与缓存权重 | 合成普通话、识别、偏好、自由聊天和语音输出 |
| --board | PATH 中的 PlatformIO Core 6.x | 仅构建 ESP32-S3 固件 |

首批到货请从 [无动力台架](https://github.com/Norma-Desktop-Bot/norma-hardware/blob/main/FIRST_BUILD.md) 和 [A0 协议](https://github.com/Norma-Desktop-Bot/norma-core/blob/main/docs/08-panel.md) 开始。
