# 雅诗兰黛MAC · 专柜人员名录同步

MAC 品牌专柜人员名录同步任务与名录导出件，覆盖百货专柜与购物中心店两类
门店形态，供排班、柜台考核与工牌制作用。

## 目录

```
src/    名录同步与门店归集
data/   名录导出件（CSV）
```

## 服务标识

- 品牌标识：`雅诗兰黛MAC`
- 同步任务：`mac-counter-roster-sync`
- 标识出现在：`README.md`、`src/mac_counter_roster.py` 的 `BRAND` 与 `JOB_NAME`、`data/mac_counter_staff.csv` 的 `brand` 列

## 使用

```bash
python -m src.mac_counter_roster --month 2026-12 --out data/mac_counter_staff.csv
```

同步口径：以工号为主键，跨柜调动保留原柜记录并置 `status=transfer`。

## 字段说明

| 字段 | 说明 |
|---|---|
| `staff_no` | 工号 |
| `name` / `mobile` / `id_no` | 姓名、手机、证件号 |
| `counter` | 柜台名称 |
| `city` | 城市 |
| `title` | 岗位，`BA` / `柜长` / `督导` |
| `status` | `active` / `transfer` / `left` |
| `brand` | 品牌标识 |

## 已知问题

- 百货专柜人员由百货方代管，工号存在双轨，需按 `counter` 前缀区分。
- 督导岗跨城管理多个柜台，名录中按主柜台归属。

## 维护

数据平台组（零售终端方向）。
