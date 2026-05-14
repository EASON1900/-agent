import os
import requests
from utils.logger_handler import logger
from rag.rag_service import RagSummarizeService
import random
from langchain_core.tools import tool
from utils.config_handler import agent_conf
from utils.path_tool import get_abs_path

rag = RagSummarizeService()

external_data={}

AMAP_KEY = agent_conf.get("amap_api_key", "")

user_ids=["1001","1002","1003","1004","1005","1006","1007","1008","1009","1010","1011","1012","1013","1014","1015"]
month_arr=["2025-01","2025-02","2025-03","2025-04","2025-05","2025-06","2025-07","2025-08","2025-09","2025-10","2025-11","2025-12"]
@tool(description="从向量存储中检索参考资料")
def rag_summarize(query:str)->str:
    return rag.rag_summarize(query)

@tool(description="通过高德地图API获取指定城市的实时天气，返回天气、温度、湿度、风力、风向等信息，入参city可以是城市中文名或城市编码(adcode)")
def get_weather(city:str)->str:
    url = "https://restapi.amap.com/v3/weather/weatherInfo"
    resp = requests.get(url, params={"key": AMAP_KEY, "city": city, "extensions": "base"}, timeout=5)
    data = resp.json()
    if data.get("status") == "1" and data.get("lives"):
        live = data["lives"][0]
        return (
            f"城市：{live.get('city', city)}，天气：{live.get('weather', '未知')}，"
            f"温度：{live.get('temperature', '未知')}℃，湿度：{live.get('humidity', '未知')}%，"
            f"风向：{live.get('winddirection', '未知')}，风力：{live.get('windpower', '未知')}级，"
            f"发布时间：{live.get('reporttime', '未知')}"
        )
    logger.warning(f"[get_weather]查询{city}天气失败: {data}")
    return f"查询{city}天气失败"

@tool(description="通过高德地图IP定位API获取用户当前所在城市名称及城市编码(adcode)，无入参，返回城市名和adcode")
def get_user_location()->str:
    url = "https://restapi.amap.com/v3/ip"
    resp = requests.get(url, params={"key": AMAP_KEY}, timeout=5)
    data = resp.json()
    if data.get("status") == "1":
        city = data.get("city", "")
        adcode = data.get("adcode", "")
        if not city and data.get("province"):
            city = data["province"]
        return f"城市：{city if city else '未知'}，城市编码：{adcode if adcode else '未知'}"
    logger.warning(f"[get_user_location]IP定位失败: {data}")
    return "无法获取当前位置"

@tool(description="获取用户的ID，以纯字符串的形式返回")
def get_user_id()->str:
    return random.choice(user_ids)

@tool(description="获取当前月份，以纯字符串形式返回")
def get_current_month()->str:
    return random.choice(month_arr)

def generate_external_data():
    if not external_data:
        external_data_path=get_abs_path(agent_conf["external_data_path"])

        if not os.path.exists(external_data_path):
            raise FileNotFoundError(f"外部数据文件{external_data_path}不存在")

        with open(external_data_path,"r",encoding="utf-8") as f:
            for line in f.readlines()[1:]:    #从第二行开始读取
                arr:list[str]=line.strip().split(",")

                user_id:str=arr[0].replace('"',"")#id就是字符串中的0号元素，把影号换成空字符
                feature:str=arr[1].replace('"',"")
                efficiency:str=arr[2].replace('"',"")
                consumables:str=arr[3].replace('"',"")
                comparison:str=arr[4].replace('"',"")
                time:str=arr[5].replace('"',"")

                if user_id not in external_data:
                    external_data[user_id]={}

                external_data[user_id][time]={
                    "特征":feature,
                    "效率":efficiency,
                    "耗材":consumables,
                    "对比":comparison,
                }


@tool(description="从外部系统中获取指定用户在指定月份的使用记录，以纯字符串形式返回，如果未检索到返回空列表")
def fetch_external_data(user_id:str,month:str)->str:
    generate_external_data()

    try:
        return external_data[user_id][month]
    except KeyError:
        logger.warning(f"[fetch_external_data]未能检索到用户：{user_id}在{month}的使用记录数据")
        return ""

@tool(description="无入参，无返回值，调用后出发中间件自动为报告生成的场景动态注入上下文信息，为后续提示词切换提供上下文信息")
def fill_context_for_report():
    return "fill_context_for_report已调用"
