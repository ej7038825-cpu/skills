# 首次运行

- **FFmpeg**。依序查项目配置、Windows 的 E:\common\video\ffmpeg\bin 和 PATH。确认 ffmpeg、ffprobe 及 libx264 可用。缺失时用系统包管理器安装或从 FFmpeg 官网指向的构建源下载便携版到制作目录，并显式记录二进制路径。Windows 可用 Gyan FFmpeg，macOS 可用 Homebrew，Linux 可用发行版包管理器。
- **Whisper**。已有 Windows 共享环境时，用 E:\common\video\whisper\.venv\Scripts\python.exe 单独执行本 Skill 的 scripts/transcribe.py，并用 --model 指向 E:\common\video\whisper\models 下现存的 small。先确认模型完整可读。只需普通文字时可用共享 whisper.cmd。
- **无 Whisper 时**。优先使用工作区已有 .venv，缺失时用 uv venv --python 3.11 创建，解释器不兼容时在制作目录建独立 .venv。uv 缺失时先按平台用 Astral 官方安装方式配置到当前用户。用 uv pip install --python <venv-python> faster-whisper Pillow 安装实际需要的包；中国大陆优先加 -i https://pypi.tuna.tsinghua.edu.cn/simple，失败再试 PyPI。复用共享 Whisper 时渲染环境只需安装渲染依赖。
- **运行与预检**。用相应 .venv 的解释器运行 scripts/transcribe.py <audio> <new-json> --model small --cache <local-model-directory>，按需要加 --language zh。缺少模型时脚本会下载，音频在本机推理。模型源不可达时，尝试可信镜像取得同一 Faster Whisper 模型，再把 --model 指向完整模型目录。确认输出出现正常时间戳，并试渲染一帧，随后做全片。记录可复用配置，后续复用已成功的路径和模型。

## 安装思源字体

用简体中文版思源黑体和思源宋体（SC）。开工前从项目字体目录及系统已安装字体中检查实际可用的字体文件和所需字重。思源黑体用于中文字幕和图表文字，中文标题按视觉方向选思源黑体或思源宋体。数字和西文按画面风格选用合适的字体。

缺少字体或字重时，直接从 Adobe 官方的 SC 静态 OTF 目录下载本项目所需文件，至少准备黑体 Regular 与 Bold，以及选用宋体时的宋体 Medium。将文件安装到制作目录的 assets/fonts，渲染器显式加载实际文件路径。需要让桌面应用识别时，再按平台注册到当前用户的字体目录。重复使用时复用已验证的字体文件。

- [思源黑体 SC 官方 OTF](https://github.com/adobe-fonts/source-han-sans/tree/release/OTF/SimplifiedChinese)
- [思源宋体 SC 官方 OTF](https://github.com/adobe-fonts/source-han-serif/tree/release/OTF/SimplifiedChinese)

下载后用本次渲染器加载字体，渲染含标题、中文字幕、数字、西文和单位的代表帧，核对字形、字重和宽度。Pillow 用 ImageFont.truetype 按路径加载。记录通过验证的文件路径，两个画幅共用。

## 本地渲染

由执行制作的模型按分镜创建本地画面渲染脚本，或在兼容时复用已有渲染器。可用 Pillow 逐帧绘制并交给 FFmpeg 编码。把时间轴、各版布局、素材和字体路径集中在项目配置或脚本中。制作完成后保留配置、素材和运行命令，便于换模型接手。

画面可以直接带旁白导出，也可先生成与旁白等长的目标画幅画面，再用包内的 scripts/export_mp4.py 合成并验收。

## 合成与验收

将每种画幅的画面按实际口播时长渲染成视频。然后用项目虚拟环境的 Python 运行下面的命令，用 --ratio 传入当前画幅。输出脚本会合成旁白并完整解码验证。渲染器已经直接导出成片时，按主流程用 ffprobe 和 FFmpeg 核验即可。

```text
python scripts/export_mp4.py 画面.mp4 旁白.mp3 成片.mp4 --ratio 3:4
```

非默认位置用 --ffmpeg 和 --ffprobe 指定。将整个 Skill 目录解压到可读位置，在其他支持文件访问和命令执行的模型中，提供音频、文案和该目录，要求从 SKILL.md 开始执行。脚本参数接受本机路径。

## 成片归档

遵循当前工作区约定。未指定路径时，在工作区根目录的 output_video/ 归档已验收的 MP4，命名为 NN_yyyymmdd_片名 竖版.mp4 或 NN_yyyymmdd_片名 横版.mp4。日期取 Asia/Shanghai 的实际导出日。同一天从 01 开始，取该日现有最高编号加一。超过 99 时继续用三位或更多位。追加版本使用新的编号，保留既有文件。渲染中间件、审片文件和素材留在制作目录。交付前确认归档文件可读，在对话中提供该文件的绝对路径链接。
