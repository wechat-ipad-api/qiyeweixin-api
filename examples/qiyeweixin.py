#!/usr/bin/env python3
"""企业微信 API 最小示例：统一网关封装 + 发群消息 + 建群。

依赖：pip install requests
先填好下面 4 个变量（字段名与网关地址见 https://post.wecomapi.com）。
"""
import requests

GATEWAY = "https://<网关地址>"
TOKEN_HEADER = "<鉴权Token头>"
TOKEN = "<你的Token>"
GUID = "<账号实例ID>"            # 一个企业微信账号 = 一个 guid


def call(method, **params):
    """统一调用：POST /api/qw/doApi，body = {method, params:{guid, ...}}。"""
    params.setdefault("guid", GUID)
    resp = requests.post(
        f"{GATEWAY}/api/qw/doApi",
        headers={"Content-Type": "application/json", TOKEN_HEADER: TOKEN},
        json={"method": method, "params": params},
        timeout=15,
    )
    return resp.json()


if __name__ == "__main__":
    # 1) 给外部群发文本（toId 填群 ID）
    print(call("/msg/sendText", toId="<外部群ID>", content="hello from API", isNoNeedRead=False))

    # 2) 建群并拿 roomId
    res = call("/room/createRoom", memberList=["userId1", "userId2"])
    room_id = (res.get("data") or {}).get("roomId")
    print("roomId:", room_id)

    # 3) 改群名 + 群公告
    if room_id:
        call("/room/modifyRoomName", roomId=room_id, name="VIP 客户群")
        call("/room/modifyRoomNotice", roomId=room_id, notice="欢迎加入，有问题随时反馈")
