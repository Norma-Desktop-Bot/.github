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
