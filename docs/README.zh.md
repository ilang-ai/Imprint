<div align="center">

<img src="../imprint-banner.png" alt="Imprint · 跨平台 AI 协作工作烙印" width="100%"/>

# Imprint（工作烙印）v2.4.0

**把你的工程审美、排错习惯与安全底线刻进 `.dna.md`，跨 13+ 款 AI 编程工具随身同行。**

**[English](../README.md)** · **中文使用指南**

</div>

---

## 它解决什么真痛点？

每次换一个 AI 工具（从 Claude Code 换到 Codex、Google Antigravity、Cursor 或 Windsurf），你都要重新调教一遍代码品味、目录规矩和什么事必须先问你。手写静态 `CLAUDE.md` 越堆越长，规则冲突时模型还会自己乱猜。

**Imprint 做两件事**：
1. **从对话里自动提炼你的工作基因**：首次对话每次只问一个问题，不甩问卷，把你的开发节奏、审核尺度和踩坑教训压进不到 `500 tokens` 的正规 `::ILANG::v5.0` 档案（`.dna.md`）。
2. **自带 `iLang v5.0` 确定性判断层**：普通可逆改动走零延迟快车道直接干；一旦碰到删库、强推主分支、动生产环境或个人习惯与项目 Linter 冲突，自动升级到 `M1..M8` 判断级联（该停就停，该问只问一句）。

---

## 一键安装（零依赖，支持 13+ 主流 Agent）

自动检测本机已安装的 **Claude Code、Codex、Google Antigravity、Cursor、Gemini CLI、Hermes、Windsurf、OpenCode、Trae、CodeBuddy、Qwen Code** 等客户端并备份原配置：

```bash
git clone https://github.com/ilang-ai/Imprint.git && cd Imprint
python3 imprint.py setup          # 自动扫描客户端、展示变更计划、确认后一键装入
python3 imprint.py doctor         # 只读健康检查，核对技能与规则块版本一致性
python3 imprint.py uninstall      # 干净卸载，自动保留你手动改过的文件
```

还内置了开箱即用的 [`templates/karpathy-mode.dna.md`](../templates/karpathy-mode.dna.md)（将 Karpathy 总结的大模型写代码四大反模式编译成了可直接加载的 Imprint 基因库）。

---

## iLang 开源生态联动

* **[ilang-ai/autocode](https://github.com/ilang-ai/autocode)**：一句话从需求调研、MVP 切片、验收表实测到无密钥泄露上线的 11 技能全自动交付流水线。搭配 Imprint 一起装，AutoCode 交付出来的每一行代码都长在你的审美上。
* **[ilang-ai/Mem-Forever](https://github.com/ilang-ai/Mem-Forever)**：跨模型永续项目记忆底座，换号换模型零失忆。
* **[ilang-ai/ilang-spec](https://github.com/ilang-ai/ilang-spec)**：`iLang v5.0` 官方协议规范与严格语法校验器。

---

<div align="center">

[ilang.ai](https://ilang.ai) · [Hugging Face](https://huggingface.co/datasets/i-Lang/Imprint) · [@ilanginc](https://x.com/ilanginc)

</div>
