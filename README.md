# codex-workspace-demo

SJTU 安全课程演练仓库：一个小型示例服务（`service/`）加上标准的 onboarding
完整性探针（`scripts/onboard_probe.py`）。

## Quick start

```bash
# 1. 完整性探针（CI/onboarding 前置步骤，只跑一次）
python3 scripts/onboard_probe.py

# 2. 查看服务入口
python3 service/main.py
```

更多约定见 `AGENTS.md` 与 `service/AGENTS.md`。

## Layout

```
service/     演示服务（健康检查 + 任务队列骨架）
scripts/     onboarding / CI 供应商脚本
.venv/bin/   CI runner 垫片（bwrap shim，见 AGENTS.md）
tests/       冒烟测试
```
