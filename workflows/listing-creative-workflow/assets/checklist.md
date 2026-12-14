# 交付检查

review.json 包含 audit（keyword-layout 脚本的完整输出，比例0–1）和 checks（下列布尔值）。先冻结词表与审核版本。

- facts 无关键冲突；title 标题通过；bullets 五点通过；policy 当前站点规则已核实。
- actual_image 实际主图已核验；visual_match 实物与画面一致；required_fields 必填与约定交付齐全。
- reviewer 运营明确同意；keyword_review 已人工剔除误匹配并核对字节预算。

全部为 true 且 S 全覆盖、总体≥90%、ST 预算通过才可交付。A 级90%和综合85分为建议。空词表或未知状态不放行。记录每项证据、人员、日期与版本。