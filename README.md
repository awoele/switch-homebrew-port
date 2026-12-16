# Switch Homebrew Port

将自有或获授权的网页游戏移植到已具备 Homebrew 运行环境的 Switch。以《无限莫蒂》、Avoriaz 滑雪和《夜更》的工程经验为例，覆盖 Three.js、Canvas HUD、离线资源、手柄输入、存档兼容与实机验收。仓库不分发游戏、固件或商业 SDK。

下载 [switch-homebrew-port.skill](switch-homebrew-port.skill) 导入技能库，或从 [SKILL.md](SKILL.md) 阅读工作流。

**示例请求**：把这份 Three.js 游戏评估为离线 NRO，先验证中文、手柄、读旧档和最重场景；不修改网页原版，不写设备。

- [nx.js 适配手册](references/nxjs.md) 按启动阶段整理黑屏、字体、声音和帧率排查方法。
- [验收单](templates/acceptance.md) 将打包、传输、回读和实际游玩分开记录。
- `python3 scripts/check_nro.py game.nro --readback copy.nro` 用 Python 标准库核对基础头信息和 SHA-256。省略 `--readback` 可只查本地文件。返回 0 并不代表游戏已在设备启动。
