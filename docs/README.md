# 快速开始 · Quick start

下载仓库 ZIP 并解压，在 [Listing](../skills/listing/README.md) 或 [图片策划](../skills/creative/README.md) 下选择一个直接包含 SKILL.md 的子文件夹，保留 references 与 tests。按下方安装说明加载后，用[日本站案例](../examples/listing-creative.md)验证。若同名技能已存在，先备份并对比版本，避免覆盖。

无需安装即可打开[模拟练习](../examples/README.md)，把输入和任务交给 AI，再用预期结果核对。

## 创建第一个技能

在仓库根目录执行以下命令，或在 GitHub 网页新建同一路径并复制模板内容。

```bash
mkdir -p skills/advertising/ads-acos-review
cp SKILL-TEMPLATE.md skills/advertising/ads-acos-review/SKILL.md
```

将 name 改为 ads-acos-review。description 可写成「用户提供广告花费与归因销售额，要求核算 ACOS 时使用。仅做只读分析」。按练习补全判断规则，删除占位文字。

## 安装与试用

若客户端支持本地 SKILL.md，将完整的 ads-acos-review 文件夹复制到该客户端指定的技能目录，按客户端要求刷新。确认列表中出现该技能，再用模拟数据试跑。不要安装整个分类目录。

若客户端只支持对话，可直接粘贴技能正文与模拟输入，手动验证输出。此方式不能验证自动触发。

[贡献指南](../CONTRIBUTING.md) · [首页](../README.md)
