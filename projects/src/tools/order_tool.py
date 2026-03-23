"""
报单信息存储工具
"""
from langchain.tools import tool, ToolRuntime
from storage.database.supabase_client import get_supabase_client
from typing import Dict, Any


@tool
def save_order(
    vehicle_number: str,
    driver_name: str,
    id_card: str,
    phone: str,
    category: str,
    has_manifest: str,
    smelter: str,
    runtime: ToolRuntime = None
) -> str:
    """
    将报单信息存储到数据库
    
    Args:
        vehicle_number: 车号
        driver_name: 司机姓名
        id_card: 身份证号
        phone: 司机电话
        category: 品类
        has_manifest: 是否自带联单
        smelter: 冶炼厂
    
    Returns:
        存储结果信息
    """
    try:
        client = get_supabase_client()
        
        order_data = {
            "vehicle_number": vehicle_number,
            "driver_name": driver_name,
            "id_card": id_card,
            "phone": phone,
            "category": category,
            "has_manifest": has_manifest,
            "smelter": smelter
        }
        
        response = client.table('orders').insert(order_data).execute()
        
        if response.data and isinstance(response.data, list) and len(response.data) > 0:
            first_item = response.data[0]
            if isinstance(first_item, dict):
                order_id = first_item.get('id', '未知')
            else:
                order_id = str(first_item)
            return f"报单成功！订单ID: {order_id}"
        else:
            return "报单失败：数据库未返回数据"
            
    except Exception as e:
        return f"报单失败：{str(e)}"
