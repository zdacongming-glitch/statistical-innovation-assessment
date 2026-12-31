# 固定材料下的独立重复评分

本规范供组织者使用。数值创新性评价默认五轮，每轮分别评各项贡献和整篇创新性。按请求在整篇对象增加重要性等维度，完整审稿同轮评四维。用户指定次数或只要快速定性判断时遵从。材料不足就保留区间或不赋分。

## 1．冻结证据与协议

- 给证据包分配 `packet_id`，可用清单与文件摘要或版本号。固定稿件版本、原始问题、贡献编号及相互依赖、实际核查范围、最邻近原始工作、具体差异和未决事实。记录检索限制。整篇保留完整问题和贡献关系，拆分重叠的成果只计一次。
- 保存可核查的基线、候选增量及证据。发现型工作分开列出已有工具与已有认识，核对命题、证据、适用边界及未排除的解释。框架型工作记录已有分散解法、共同结构、分析步骤、新增判断及边界。允许每轮独立判断这些主张是否成立。不要在证据包中预填主类、核心归属、层级或分数。
- 用 `protocol_id` 固定判据版本、锚点、模型及可获知的快照、可控设置、任务文字、维度与追加规则。当前贡献和每种条件性情景分别建批，不混用旧版本记录。

## 2．在隔离上下文中独立评分

优先用独立评估子代理，本 skill 允许此委派。使用空白上下文，按并发能力分批执行。也可用已获授权的独立 API 请求。每轮模型与可控设置相同，保存工具实际返回的执行标识和上下文或请求标识。不要编造标识。缺少独立调用能力时只报告实际完成的判断和“未完成独立重复”。同一回复内多次自评、反思或列出五个数字不算独立样本。部分失败时补足真实调用或报告实际次数。

**只向评分者发送同一证据包、所需评分判据、下列任务与第 5 节的输出字段。** 隔离历史分数、其他轮次、投稿目标、排名、内部投稿参考线和汇总示例。不要把本文件或完整历史对话转交盲评者。创新性判据中的理论升级条件须保留。

1. 先从整篇判断相对最强合理基线新增了什么、抽掉哪项贡献会改变主结论。再逐项分型，对不可拆分的共同增量记录联合主类，区分辅助贡献，最后复核整篇归类。说明为何选择该主类而非最相邻的另一类，改类时指明先前遗漏的证据。按[创新性判据](rubric.md)在相应形式内定级、用相邻锚点给一位小数分数。不要给所有形式试分再挑最高分。
2. 对框架解释原有分散方法尚不能给出什么统一判断。对新认识解释最邻近成果是否已覆盖该命题。工具已有、证明长、覆盖场景多都不能单独决定分数。理论为主类或联合主类且达到 6.0 时，写明关键机制、实质边界、可迁移的分析原则、长期障碍的解决或对一类问题认识的改变中至少一项，并说明为何有实质后果。
3. 给出核心贡献编号、整篇直接判断、逐项证据与简短判据依据。整篇分数不能由单项均分、相加或取最大值得到。其他维度独立评价，可靠性需给核验范围与缺陷状态。只输出可核查依据，无需内部推理过程。

## 3．先复核分歧再决定追加

- 对照每轮主类与联合主类次数、辅助类型、核心编号组合及理由。标签不同而实质增量相同，说明差异即可。若核心编号组合变化，或编号相同却对核心增量、关键机制或突破依据有实质分歧，即使分数完全相同也须复核。组织者可在相关记录标记 `core_review_required=true`，保留原始评分。脚本不能判断理由在语义上是否一致。
- 若遗漏贡献、发现新文献、事实错误、核验不足或可靠性缺陷状态不一致，先核实。证据或规则改变时更新相应标识另建批次，保留旧记录但不混算。缺材料或未赋分不能靠追加解决。
- 默认五轮完成后，任一对象或维度的未舍入样本标准差达到 0.4，或创新性跨层级、核实重复与新增贡献之间有分歧，先检查原因。条件不变时保留原五轮并追加到十轮。若复核后核心实质分歧仍未消除，同样可按此规则追加。仅名称差别不触发追加。尊重用户指定次数。十轮后仍有分歧就列出各方依据和次数，不能选择性删轮或反复追加。
- 若同时有复核与追加提示，先处理 `review_flags`，再看 `repeat_flags`。脚本只建议动作。均值和多数票不能代替层级判定、创新门槛或已核实的可靠性缺陷。无法定级时明确说明。

## 4．跨轮次统计

同一对象同一维度有 $R$ 个有效点分 $x_1,\ldots,x_R$ 时，使用算术均值与样本方差。

$$
\bar{x}=\frac{1}{R}\sum_{r=1}^{R}x_r,
\qquad
s^2=\frac{1}{R-1}\sum_{r=1}^{R}(x_r-\bar{x})^2.
$$

点分和均值显示一位小数，样本方差三位，标准差两位。计算使用未舍入值。报告范围、层级和缺陷状态次数、有效次数／实际执行次数及未赋分原因。至少两个有效点分才计算方差和标准差。暂无法判断、未核验或只有区间的轮次不填零分或区间中点。部分轮次未赋分时仅作部分描述。不同对象、情景、维度、模型或协议不合并。

虚构示例中，6.2、6.4、6.3、6.5、6.4 的均值显示为 6.4，样本方差为 0.013，标准差为 0.11，范围为 6.2–6.5。3.9 与 4.0 的均值虽可显示为 4.0，仍有二、三级分歧。统计量只描述固定条件下的判断波动，低方差不保证结论正确。不给未经校准的真实创新性置信区间或录用概率。

## 5．记录格式与脚本

新记录使用 `schema_version=2`。脚本兼容旧版 1，不为旧记录补造类型或突破证据。每批只有一个 `overall`，所有对象 `basis` 一致，取 `current` 或 `conditional`。`contribution` 只评 `innovation`。完整审核在整篇 `dimensions` 另列 `importance`、`reliability`、`presentation`。每轮须显式覆盖所有声明对象与维度。

- 每个维度记录 `status`、`rationale` 和 `score`。`scored` 给点分。`undetermined` 或 `unverified` 给 null 并说明原因。仅有区间时用前者并在依据中保留区间。创新性点分带 `tier`，核实重复的 0.0 用 `tier=null` 和 `duplicate_verified=true`。其他维度不使用层级或 0.0。
- 每条创新性记录含 `primary_types`、`secondary_types`、`type_rationale`。主类为 A–H 的非空去重列表，无法归入时单列 `["other"]` 并解释，材料不足难以分型时单列 `["undetermined"]`。辅类为与主类不重叠的 A–H 去重列表，可为空。主类含 F 且点分至少 6.0 时须另写非空 `breakthrough_evidence`。脚本只检查字段，证据是否成立须复核。
- 整篇创新性的 `core_ids` 列出支撑结论的贡献编号，不重复。无单项对象或未赋分时可为空列表，单项记录可省略此字段。`core_review_required` 可选，值为布尔。按全部已执行轮次统计，联合主类与核心组合各按无序集合计一次，辅类逐个计数。JSON 返回 `primary_type_counts`、`secondary_type_counts`、`core_id_counts`、`core_disagreement`。
- 可靠性点分另写 `verification_scope` 与 `verification_state`。`core_refuted` 限 1.0–3.9，`major_gap` 限 4.0–5.9，`supported` 限 6.0–10.0。尚未核验不可填成支持。8.0 以上仍须按完整判据核查针对性记录。

下面仅示范一轮的字段，数据为虚构示例。实际填写可获知的模型与设置，未知快照用 null 并说明局限。API 独立调用的 `execution_method` 用 `independent_api_calls`。各轮 `context_id` 和 `round_id` 分别唯一，包与协议标识一致。

~~~json
{
  "schema_version": 2,
  "batch_id": "format-example-not-a-real-evaluation",
  "packet_id": "frozen-evidence-version",
  "protocol_id": "fixed-rubric-model-and-task-version",
  "protocol": {
    "rubric_version": "0.4.0",
    "model_id": "actual-runtime-reported-model",
    "model_snapshot": null,
    "settings": {},
    "execution_method": "isolated_agents"
  },
  "planned_rounds": 5,
  "objects": [
    {
      "id": "c1",
      "label": "两种抽样方案的比较",
      "kind": "contribution",
      "basis": "current",
      "dimensions": ["innovation"]
    },
    {
      "id": "overall",
      "label": "整篇工作",
      "kind": "overall",
      "basis": "current",
      "dimensions": ["innovation", "importance"]
    }
  ],
  "rounds": [
    {
      "round_id": "r1",
      "context_id": "actual-execution-context-or-request-id",
      "packet_id": "frozen-evidence-version",
      "protocol_id": "fixed-rubric-model-and-task-version",
      "scores": {
        "c1": {
          "innovation": {
            "status": "scored",
            "score": 6.2,
            "tier": 2,
            "rationale": "已有分析只描述各方案误差，新分解在同一损失与固定预算下给出排序反转条件。",
            "primary_types": ["H"],
            "secondary_types": [],
            "type_rationale": "以同一分解比较两类抽样方案。"
          }
        },
        "overall": {
          "innovation": {
            "status": "scored",
            "score": 6.2,
            "tier": 2,
            "rationale": "去掉 c1 仍能分别求误差，但失去判断何时切换方案的共同准则。",
            "primary_types": ["H"],
            "secondary_types": [],
            "type_rationale": "主要增量是可复用的比较规则。排序反转这一发现只是比较规则的一个推论。",
            "core_ids": ["c1"]
          },
          "importance": {
            "status": "scored",
            "score": 6.8,
            "rationale": "直接影响常见抽样方案的预算分配，其他成本结构中的影响仍待核实。"
          }
        }
      }
    }
  ]
}
~~~

在稿件工作目录保存证据包、批次 JSON、汇总与实际执行日志，不默认提交到 skill 仓库。脚本校验字段并计算统计量，不调用模型，也不能证明执行真实性。跨对话复用证据时仍对新轮次隐藏历史成绩。若用户允许复用已有批次，注明来源、实际新增次数，不重复计算同一调用。

~~~text
python "<skill-dir>/scripts/summarize_assessments.py" "<paper-dir>/assessment-batch.json" --output "<paper-dir>/assessment-summary.json" --markdown "<paper-dir>/assessment-summary.md"
~~~

## 6．可选四大参考线，仅在评分结束后使用

只在用户询问统计学四大期刊潜力或明确要求比较这两条线时，给上面的命令追加 `--top-four`。同一批次的整篇对象必须同时声明创新性和重要性。若用户只要求一个维度，保留单维评价，不加此参数，另一维和双线结论留待判断。不要向盲评者透露投稿比较，不用比较结果改变评分、选择轮次或追加次数。

- 所有创新形式共用整篇创新性均值至少 6.0、重要性均值至少 7.0 的内部参考。两项须同时满足，互不抵消。按未舍入均值比较，5.96 即使显示 6.0 仍未达线。
- 仅将同一轮两项都有点分的记录配对。报告 `both_met_rounds`／`paired_rounds`、缺失配对原因与未执行轮数。不能跨轮次拼接或混合当前与条件性结果。未完成计划或有缺失配对时，`status` 为 `incomplete`，`means_met` 为 null，暂不下完整结论。
- 若两项均值达线但同轮双达线为 0，`unstable` 为 true，须提示不稳定。其余情况也报告实际次数。若有 `core_disagreement`、其他复核或追加提示，先处理分歧，再解释数值。均值双达线只提供内部参考，不能视为官方标准、录用概率或单刊契合度。只有用户请求选刊时才另做契合分析。

## 7．设计依据与局限

[Evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices) 与 [Prompt engineering](https://developers.openai.com/api/docs/guides/prompt-engineering) 提供明确判据、参照案例、人工校准与固定可用快照的参考。具体设置依实际模型和接口而定，参见 [Chat Completions API reference](https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create)。不依赖固定 seed，不将同一次输出回放计作独立采样。五轮、追加至十轮、0.4 分与内部参考线是本 skill 的设计约定。
