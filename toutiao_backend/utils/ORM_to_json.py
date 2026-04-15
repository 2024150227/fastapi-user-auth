from datetime import datetime
from typing import Any, Dict, List, Union
def orm_to_dict(obj: Any) -> Union[Dict, List[Dict], None]:
    """
    通用 ORM 对象转字典（支持单个对象 / 列表）
    自动处理时间格式，完美存入 Redis
    """
    if not obj:
        return None
    # 处理列表
    if isinstance(obj, list):
        return [orm_to_dict(item) for item in obj]
    # 处理单个 ORM 对象
    result = {}
    for col in obj.__table__.columns:
        value = getattr(obj, col.name)
        # 时间类型格式化
        if isinstance(value, datetime):
            value = value.strftime("%Y-%m-%d %H:%M:%S")
        result[col.name] = value
    return result