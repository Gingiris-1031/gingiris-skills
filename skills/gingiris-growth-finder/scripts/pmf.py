"""Offline first experiment selector. USD and team hours are upper bounds."""
import argparse
import json
from math import isfinite

# (full cycle hours, first tranche USD, recruitment task, evidence for review)
CARDS = {
    "proc": [
        (10, 0, "从最近交过两次作品的人里约5位复做旧任务", "3人独立完成，再向带新任务回来的人试报单次价"),
        (24, 100, "约10位自付者，用现有样例演示一次导出", "5人独立完成才测复用，补贴组分列"),
        (70, 500, "同价试两种职业任务，各观察10人", "一组至少6人完成且2人实付"),
        (120, 1000, "同一来源随机展示两种预览，各观察30人", "完成率差至少10个百分点且首付人数不降，再独立复验"),
        (200, 2000, "同一语言市场两类职业各观察50人", "一组至少25人完成且5人首付，再测续费"),
    ],
    "smb": [
        (16, 0, "从10家同业约5家，员工演示，老板确认", "3家有同一周任务，再换项目独立交付"),
        (36, 100, "用一份脱敏样稿约访5家团队", "3家有同一问题且2位负责人允许使用样本"),
        (80, 500, "筛30家约8家，先请员工引荐老板，核对旧稿工时", "4家给基线且3位老板排复盘"),
        (150, 1500, "两行业各约8家，记录同一工作流的返工", "一行业4家给基线且3家确认价格范围"),
        (240, 3000, "三行业各访10家，按公司去重", "一组5家给基线且3位老板同意评估报价"),
    ],
    "enterprise": [
        (18, 0, "从10家目标账户约3位业务发起人", "2家确认同一损失，再核采购角色"),
        (45, 100, "查10家入库流程，约3次业务会", "1家确认基线和业务负责人"),
        (100, 500, "筛20家同场景账户，做一次合成演示", "2家同痛点且1家确认验收人和采购日"),
        (220, 2000, "找两家行业伙伴分别引荐买方", "3家确认同一损失且2家给预算人和时间表"),
        (360, 4000, "按两个行业筛30家，核对谁能否决", "同一行业3家有同需求且明确预算来源"),
    ],
}
TIERS = (0, 1000, 10000, 50000, 100000)


def select(payer, cash=None, hours=None):
    if payer not in (*CARDS, "unknown"):
        raise ValueError("invalid payer")
    for n in (cash, hours):
        if n is not None and (type(n) not in (int, float) or not isfinite(n) or n < 0):
            raise ValueError("expected a finite nonnegative number")
    if hours == 0:
        return dict(status="blocked", cap=0, action="先落实负责人和可用时间")
    if payer == "unknown":
        return dict(status="clarify", cap=0, action="确认最近一次谁付款、谁能否决")
    idx = max(i for i, floor in enumerate(TIERS) if floor <= (cash or 0))
    required, cap, task, gate = CARDS[payer][idx]
    if hours is None or hours < required:
        return dict(status="scope", cap=0, cycle_hours=required,
                    action="首周只核一条近期任务和付款角色，先不启动整轮",
                    max_hours=min(hours, 1) if hours is not None else None)
    return dict(status="plan", tier=TIERS[idx], cycle_hours=required, cap=cap,
                cash_unknown=cash is None, action=task, gate=gate)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("payer", choices=[*CARDS, "unknown"])
    parser.add_argument("--usd", type=float)
    parser.add_argument("--hours", type=float)
    args = parser.parse_args()
    print(json.dumps(select(args.payer, args.usd, args.hours), ensure_ascii=False))
