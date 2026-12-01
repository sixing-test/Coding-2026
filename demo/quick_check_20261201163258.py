"""观察台测试用例：验证自动快评的模型评审链路。"""
from datetime import datetime


def parse_limit(raw, default=10):
    # 演示改动：把字符串形式的条数上限转换成整数
    value = int(raw)
    if value < 0:
        value = default
    return value


def build_report(items, limit="10"):
    # 演示改动：截断列表并附带生成时间
    top = items[:parse_limit(limit)]
    return {"items": top, "generated_at": datetime.utcnow().isoformat()}
