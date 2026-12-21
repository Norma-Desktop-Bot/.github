# 跨仓里程碑

每次联调记录四仓提交版本。软件自测与实物验证分开勾选。

- [x] M0 建立组织导航，分开维护主机、界面、固件、硬件。
- [x] M0 为四个实现仓建立 README 和优先级清单。
- [x] M1 在干净克隆中运行跨仓检查，覆盖协议、模型副本与本地链接。
- [ ] M2 到货核对物料、线序、板卡丝印与屏幕版本。通过后拍摄点屏和三键演示。
- [ ] M3 联调实体按键与电脑，测试中断、掉线、重连和重复帧。
- [ ] M4 实测电源、限位和保护开关，按单轴、双轴、闭壳顺序验收。
- [ ] M5 按两周计划记录记忆误判、自然互动和真实成本，决定是否整合机身音频。

## 陪伴软件的下一轮验收

[Core 任务](https://github.com/Norma-Desktop-Bot/norma-core/blob/main/TODO.md) · [Studio 任务](https://github.com/Norma-Desktop-Bot/norma-studio/blob/main/TODO.md) · [表情动作学习综述](https://github.com/Norma-Desktop-Bot/norma-core/blob/main/docs/13-expression-learning-review.md)

- [ ] 性格与养成。跨天回放同一场景，验证角色稳定、情绪消退、用户专属问候和重置。
- [ ] 长期陪伴。跨仓验证多兴趣、共同经历、纠错与忘记，跟进话题受用户开关、免打扰和拒绝约束。
- [x] [表情训练首选路线](https://github.com/Norma-Desktop-Bot/norma-core/blob/main/docs/14-expression-control.md)已做离线验证。Studio 示范训练，Core 仅用关键词和强度推理，跨仓校验 15 组预测与代码备用方案。
- [ ] 表情与动作验收。盲选条件回归、逐档均值与固定预设。独立评估大模型选词和强度，核对起播、打断、超时和禁动后再接入聊天。直接读取语境的小模型留作探索。

## 2026-12-21 复测记录

以下版本从 GitHub 克隆到新目录后复测，沿用本机依赖和权重缓存。macOS ARM64，Python 3.13，Node 22，Zig 0.14.1 提供 C 编译器，PlatformIO espressif32 6.12.0。硬件模型另用 Python 3.12 重建。

| 仓库 | 提交 | 已核实 |
|---|---|---|
| Core | [f93b3aa](https://github.com/Norma-Desktop-Bot/norma-core/commit/f93b3aa) | 15 项单测、HTTP 与伪终端、本机合成语音往返、外部接口模拟测试 |
| Studio | [9e13227](https://github.com/Norma-Desktop-Bot/norma-studio/commit/9e13227) | 9 个动作、取消与授权竞态、按键事件、离线包重建 |
| Firmware | [674c8f8](https://github.com/Norma-Desktop-Bot/norma-firmware/commit/674c8f8) | 1,000 组表情对照、C 状态机、S3 交叉编译 |
| Hardware | [f4b9d4a](https://github.com/Norma-Desktop-Bot/norma-hardware/commit/f4b9d4a) | 36 实体静态干涉、采样角度、重新生成与运行副本对照 |

本机小模型偶有答非所问，开放式对话质量待评测。模拟接口不计真实服务质量，合成输入不计真人识别率，交叉编译不计实物验收。下一个验收点是点屏与摸头反馈。
