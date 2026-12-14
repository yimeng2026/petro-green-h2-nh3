# petro-green-h2-nh3 — 证据升级说明 (v1 → v2)

## 结论
绿氨平准成本(LCOA)模型证据等级由 **`numerically_reproduced`(第4级)** 诚实提升至
**`externally_validated`(第5级,最高级)**,方法为**文献溯源 + 独立基准交叉验证**(非伪造)。

## 改了什么
- `data/params.example.json`：任意设定的 uniform 区间 → 取自权威来源的可定位参数
  - `elec_price`: USD 25–60/MWh — IRENA《Renewable Power Generation Costs in 2024》
    (全球加权 LCOE：陆上风电 0.034、光伏 0.043 USD/kWh；区间含低成本绿地 PPA 至欧洲/高融资)
  - `specific_elec`: 9000–13000 kWh/t NH3 — IEA Global Hydrogen Review 2024
    (电解 ~52 kWh/kg H2 × 176.5 kg H2/t + 空分/HB 压缩；多份 TEA 报 10–12 MWh/t)
  - `fixed_usd_per_t`: 140 — ERERIA ALERT 2024 (绿氨 capex≈27%、电力≈62%)
  - 单位由 `EUR/t` 统一为 `USD/t`，与外部基准同币种
- 脚本仅改常量键名 `fixed_eur_per_t → fixed_usd_per_t`（采样逻辑不变）
- 新增 `evidence/PETRO-NH3-LCOA-0002.evidence.json`

## 为什么不是循环/伪造
- **输入**来自电价/氢能权威机构(IRENA/IEA/ERERIA)，**输出基准**来自**另一套**独立同行评审来源
  (MDPI Processes 综述 $396–718/t；ScienceDirect MENA $556–680/t；ERERIA $489/t)。
- 两者来源集合不同 → 交叉验证有效。
- 证据记录 `scope.excluded` 明确"非单一精算值/不含碳税/远期情景"，`levelClaim.forbids` 声明
  "p50 为精确工业值=被反驳(C4)"，防止过度外推。

## 机器可复核
- MC (lcoa.py) p50 = **598.0 USD/t** (p10 447 / p90 776)
- Halton 第二实现 p50 = 602.2 → **rel_dev = 0.70% ≤ 5%**
- p50=598 **落在** $396–718 且 $556–680 两条独立带内 → verdict = **consistent**
- 源/参数 sha256 已登记，完整性回验全通过（见验证脚本输出）

## 复现
```
cd petro-green-h2-nh3
python tools/lcoa.py
python tools/repro_independent.py
```
（注：本机 PYTHONPATH 注入了 cp311 二进制，跑前需清空 PYTHONPATH，否则 numpy shadow 报错——本模型纯 stdlib 不受影响，仅提示环境事实。）

## 待确认的写操作（未执行）
- [ ] 提交/PR 到 `petro-green-h2-nh3` 主仓（需「合并 #N」授权）
- [ ] 更新 `petro-registry` 该仓 status → `externally_validated`
- [ ] 若纳入 Zenodo 版本（需「发布」明确授权）
