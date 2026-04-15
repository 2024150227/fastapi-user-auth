from config.cache_config import get_json_cache,set_cache
from typing import List,Dict
from typing import Optional
#新闻分类的缓存
CATEGORY_KEY='news:categories'
async def get_cache_categories():
    return await get_json_cache(CATEGORY_KEY)
async def set_cache_categories(data:List[Dict[str,any]],expire:int=7200):
    return await set_cache(CATEGORY_KEY,data,expire)
# 新闻列表分类的缓存
LIST_PREFIX='news_list'
async def set_cache_news_list(
        category_id:Optional[int],
        page:int,
        page_size:int,
        news_list:List[Dict[str,any]],
        expire:int=8900
):
    category_part=category_id if category_id is not None else "all"
    key=f'{LIST_PREFIX}:{category_part}:{page}:{page_size}'
    result=await set_cache(key,news_list,expire)
    return result

# 读取新闻列表的缓存
async def get_cache_news_list(
        category_id:Optional[int],
        page:int,
        page_size:int
):
    category_part = category_id if category_id is not None else "all"
    key=f'{LIST_PREFIX}:{category_part}:{page}:{page_size}'
    result=await get_json_cache(key)
    return result
# 查询新闻详情
NEWS_DETAILS_KEY='news:news_id'
# 读取新闻详情
async def get_cache_news_details(news_id:int):
    return await get_json_cache(NEWS_DETAILS_KEY)
# 设置新闻详情
async def set_cache_news_details(news_id:int,news_detail:Dict[str,any]):
    return await set_cache(NEWS_DETAILS_KEY,news_detail,expire=60000)