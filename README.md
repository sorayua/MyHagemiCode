# MyHagemiCode

个人代码实验与实用小工具仓库（i and my hagemi），同时用于验证与实践云端 AI 助手的规范化协作开发流程。

## 目录说明

```text
.
├── AI_AGENTS.md           # 云端 AI 自动化协作规范与安全红线
├── README.md              # 项目简介、目录说明与协作流程概览
├── tools/
│   └── crc16_check.py     # 零第三方依赖的 Modbus CRC-16 计算工具
└── tests/
    └── test_crc16.py      # 基于标准库 unittest 的 CRC-16 单元测试
```

## AI 协作流程简述

所有改动均需严格遵循根目录 [`AI_AGENTS.md`](./AI_AGENTS.md) 中的规范与安全红线，核心流程为：

1. **先读 `AI_AGENTS.md` 与 Issues**：拉取最新 `main` 分支，阅读协作规范与所有 `Open` 状态的 Issues，同步项目背景。
2. **建 Issue**：评估需求可行性后新建 Issue，明确记录目标、方案、影响文件与任务拆解。
3. **新分支开发**：从最新 `main` 切出独立功能分支（如 `feat/xxx`、`fix/xxx`、`docs/xxx`）完成最小范围改动与本地/云端自测，禁止直接推送到 `main`。
4. **提 PR 合并**：推送新分支并创建 Pull Request，在描述中注明 `Closes #<Issue编号>` 及验证结果，交由仓库所有者审核合并。

## 快速使用与自测

计算 Modbus CRC-16（支持文本或十六进制输入）：

```bash
python3 tools/crc16_check.py --text "123456789"
python3 tools/crc16_check.py --hex "01 03 00 00 00 0A"
```

运行单元测试：

```bash
python3 -m unittest discover -s tests -v
```
