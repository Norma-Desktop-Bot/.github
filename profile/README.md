# Norma · 芽芽猫

一只会说普通话、能记住偏好、摸摸头就有回应的 DIY 桌面宠物。先用电脑跑通对话和三维表情，再把眼神、按键和动作逐步搬进实体。

[表情训练与本机实验](https://github.com/Norma-Desktop-Bot/norma-core/blob/main/docs/14-expression-control.md) · [三维练习室](https://github.com/Norma-Desktop-Bot/norma-studio/blob/main/design/expression.html) · [学习综述](https://github.com/Norma-Desktop-Bot/norma-core/blob/main/docs/13-expression-learning-review.md) · [跨仓待办](https://github.com/Norma-Desktop-Bot/.github/blob/main/TODO.md)

```mermaid
flowchart LR
    Person["你"] -->|语音或文字| Studio["Studio · 聊天与三维预览"]
    Studio <--> Core["Core · 语音、对话与记忆"]
    Core -->|表达状态| Board["Firmware · 表情与按键"]
    Board -->|显示与反馈| Pet["Hardware · 桌宠本体"]
    Pet -->|轻触或按键| Board
    Board -->|事件| Core
```

| 仓库 | 从这里开始 |
|---|---|
| [norma-core](https://github.com/Norma-Desktop-Bot/norma-core) | 项目设计、语音识别、本机对话、记忆与养成 |
| [norma-studio](https://github.com/Norma-Desktop-Bot/norma-studio) | 可旋转、可拆壳的三维预览和聊天界面 |
| [norma-firmware](https://github.com/Norma-Desktop-Bot/norma-firmware) | ESP32-S3、表情分类、屏幕和按键 |
| [norma-hardware](https://github.com/Norma-Desktop-Bot/norma-hardware) | 元件选型、接线、外壳试配件和实尺纸模 |

图中包含规划中的实体交互。当前在电脑验证语音与表情，硬件待实物联调。部分仓库可能需要组织权限。各仓的 TODO.md 记录已验证的结果和下一项实验。
