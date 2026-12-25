# audio-script-to-video

把旁白音频和文案制作为本地 MG 风格讲解视频的 Skill，默认交付 3:4 竖版，也可按需输出 4:3 横版。本文是项目入口；Agent 执行时从 [SKILL.md](SKILL.md) 的流程开始。

![横版四张版式参考帧：开场、税率比较、测算列表、提醒](reference/sheets/overview-horizontal.png)

> 上图是横版速览。竖版预览见 [竖版速览](reference/sheets/overview-vertical.png)，画面解读见 [版式标准](reference/README.md)。

## 交付内容

| 内容 | 用在哪里 | 说明 |
| --- | --- | --- |
| [SKILL.md](SKILL.md) | 给 Agent 的主入口 | 输入、对轴、分镜、出片与验收 |
| [setup.md](setup.md) | 首次环境配置与运行 | FFmpeg、Whisper、字体、合成及归档 |
| [storyboard.md](storyboard.md) | 分镜 | 逐拍、构图、字重、字号、安全区 |
| [illustration.md](illustration.md) | 图表与图标 | 流程、时间线、对比图 |
| [palette.md](palette.md) | 配色 | 颜色角色、对比度与风险提示 |
| [audio.md](audio.md) | 配乐与音效 | 5 个内置 WAV 的用途与混音 |
| [使用说明.docx](使用说明.docx) | 桌面端使用参考 | 原使用说明文档，保留原始内容 |
| [reference/](reference/README.md) | 版式标准 | 9 张代表帧、2 张速览及使用说明，不打包成片 |

## 标准画幅与代表帧

两支成片共四个标准依据：金额焦点、同尺度比较、分层提醒、独立双画幅。下表列出目标画幅及静态参考：

| 版式 | 横版 4:3 | 竖版 3:4 |
| --- | --- | --- |
| 输出像素 | 1440×1080 | 1080×1440 |
| 取景标准 | [横版 4 张速览](reference/sheets/overview-horizontal.png) | [竖版 4 张速览](reference/sheets/overview-vertical.png) |
| 同口径测算 | ![横版四方案测算](reference/frames/horizontal-4x3-t140.png) | ![竖版四方案测算](reference/frames/vertical-3x4-t140.png) |

**先看金额焦点。** 年缴额度用大字号和中轴排法，单位、口径与数值有明确层级。[横版开场](reference/frames/horizontal-4x3-t0.png) · [竖版开场](reference/frames/vertical-3x4-t0.png)。

**再看同尺度比较。** 单行给费率与金额配对，列表让方案、累计缴费、条形和测算结果一一对应；示例说明在相同条件下比较。图中是演示数据，不是收益承诺；这些画面用于参考标准，并非必须逐字复刻的模板。[横版税率](reference/frames/horizontal-4x3-t47.png) · [横版测算](reference/frames/horizontal-4x3-t140.png) · [竖版测算](reference/frames/vertical-3x4-t140.png) · [测算条件](reference/frames/vertical-3x4-t100.png)。

**最后看风险分层。** 保证利益和非保证利益用文字兼底色区分；横版并列卡、竖版上下叠放，排版变了，语义和阅读层级保留。[横版提醒](reference/frames/horizontal-4x3-t172.png) · [竖版提醒](reference/frames/vertical-3x4-t158.png)。

这里只保留 9 张不同画面的说明帧和 2 张速览图作版式参考，**交付包不包含完整 MP4**。抽帧用于提取标准，不是整片分镜；其余版式规则及文件索引见 [版式标准](reference/README.md)。

## 环境与运行

环境起点见 [setup.md](setup.md)。下面的命令仅用于新拉取的仓库：先创建 `.venv`，再明确向该环境安装所需的转写、图像处理依赖；对应入口若叫 `uv.exe`，也可在 PowerShell 中使用同名 `uv` 命令。

```powershell
uv venv --python 3.11
uv pip install --python .venv/Scripts/python.exe faster-whisper Pillow -i https://pypi.tuna.tsinghua.edu.cn/simple
```

```bash
uv venv --python 3.11
uv pip install --python .venv/bin/python faster-whisper Pillow -i https://pypi.tuna.tsinghua.edu.cn/simple
```

镜像仅作为优先项；若包缺失、元数据过期或校验失败，去掉 `-i` 使用官方 PyPI。已有工作区虚拟环境或共享 Whisper 时按 [setup.md](setup.md) 复用，不必重建。模型应按首次所选来源取得；不要将下载权重、本机路径或临时文件提交到仓库。

在当前目录打开支持本地命令的 Agent，给出旁白音频和文案的绝对路径，例如：

```text
先读取 audio-script-to-video/SKILL.md，用这份音频和文案制作本地 MG 讲解视频，
并默认交付 1080×1440 的 3:4 竖版 MP4。旁白：<音频文件的绝对路径>；文案：<文案文件的绝对路径>。
```

按流程先确认右上角名称或留空，再由 Agent 准备独立制作目录、转写并对轴、制定分镜、渲染和验收。本仓库提供通用导出与转写工具，不含指定产品的成品渲染器：

```text
# 画面为无声、等长的目标画幅视频；旁白由用户提供
python scripts/export_mp4.py 画面.mp4 旁白.mp3 成片.mp4 --ratio 3:4
python scripts/export_mp4.py --help

# 单独运行本地转写，需已安装 faster-whisper；JSON 输出路径需为新文件
python scripts/transcribe.py 旁白音频 词时间.json --model small --language zh --cache 本机模型目录
python scripts/transcribe.py --help
```

在项目 `.venv` 中执行时，把 `python` 换成对应解释器路径。`export_mp4.py` 检查比例和总时长（允许 120 ms 差值），合成后做完整解码；`transcribe.py` 提供词级时间供后续对轴。实际分镜、动画、字幕和混音按语料制作，这些静帧只用来参考版式，不是已完成的渲染输入。Windows 上 `setup.md` 指定的 FFmpeg 工具可用 `--ffmpeg`、`--ffprobe` 显式覆盖。

## 素材和许可

- 本仓库的 Skill 文档和脚本以 [MIT License](LICENSE) 提供；`assets/audio/` 为项目随附的原创合成配乐、音效素材，[audio.md](audio.md) 记录其用途。
- [reference/](reference/README.md) 是用户提供的第三方产品样片静帧。仅作项目参考，不纳入 MIT 授权范围；如需再使用，请先确认相关权利和授权范围。`使用说明.docx` 保留原作者版本。
- 项目不含两支完整参考视频；其余抽样预览也不进入交付。更少文件减少无关素材，但不能替代对参考图中产品名称、品牌或画面使用的授权确认。模板 MIT 许可不等于该成片的商业使用许可。
- `使用说明.docx` 中出现的第三方软件以文档描述为准，文档内容不改变本仓库的 MIT 许可范围。运行新生成的视频前，请用户提供授权使用的音频、文案和参考素材。

## 已做的核验

- 已发布到公开仓库：[skills / video / audio-script-to-video](https://github.com/ej7038825-cpu/skills/tree/main/video/audio-script-to-video)。仓库根目录是多个 Skill 的集合，本项目位于 `video/audio-script-to-video/`。
- 原目录的 `SKILL.md`、`setup.md`、`storyboard.md`、`audio.md`、`illustration.md`、`palette.md`、`使用说明.docx`、两份脚本与 5 个 WAV 均按内容核对保留原样，原文件未改动。
- 参考画面来自用户提供的横竖成片，只将精选的 9 张单帧及 2 张速览放入交付；抽帧仅缩小，不含放大修复。本次没有新制作成片。
