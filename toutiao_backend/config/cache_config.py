import redis.asyncio as redis
from typing import Any
import json
REDIS_HOST="redis://redis:6379"
REDIS_PORT=6379
REDIS_DB=0
redis_client = redis.Redis(
    host=REDIS_HOST,
    port=REDIS_PORT,
    db=REDIS_DB,
    decode_responses=True
)
# 读取缓存,当数据是字符串
async def get_cache(key:str):
    try:
        data = await redis_client.get(key)
        return data
    except Exception as e:
        print(f"读取缓存失败,详细信息是{e}")
    return None
# 读取缓存,当数据是列表，字典
async def get_json_cache(key:str):
    try:
        data=await redis_client.get(key)
        if data:
            return json.loads(data)
        return None
    except Exception as e:
        print(f"读取缓存失败,详细信息是{e}")
        return None
# 设置缓存
async def set_cache(key:str, value:Any,expire:int):
    try:
        if isinstance(value,(list,dict)):
            value = json.dumps(value,ensure_ascii=False)
        await redis_client.setex(key,expire,value)
        return True
    except Exception as e:
        print(f"设置缓存失败,详细信息是{e}")
        return False