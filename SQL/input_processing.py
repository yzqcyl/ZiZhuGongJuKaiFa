"""处理用户输入请求"""
import re
import h11
import requests


#识别awa占位符，换成注入语句
def SQL_point_replace(request, sql):
     return re.sub(r"awa", sql, request)

def match_check(m, sql):
    if "awa" in m:
        return SQL_point_replace(m, sql)
    return m

def input_process(request, sql):
    #创建解析器
    data = request.encode("utf-8")
    conn = h11.Connection(h11.SERVER)
    conn.receive_data(data)

    #拆分方法，路径
    event = conn.next_event()
    method = event.method.decode()
    target = event.target.decode()
    target = match_check(target, sql)

    #拆分请求头，并拼进headers
    headers = {}
    for name, val in event.headers:
        val = match_check(val.decode(), sql)
        headers[name.decode()] = val

    #拼接请求体
    body = b""
    while True:
        event = conn.next_event()
        if isinstance(event, h11.Data):
            t = event.data.decode()
            t = match_check(t, sql)
            body += t.encode()
        elif isinstance(event, h11.EndOfMessage):
            break

        elif event is h11.NEED_DATA:
            print("请求体不完整")
            return None

    #拼接url
    url = "http://" + headers["host"] + target
    headers.pop("host", None)
    headers.pop("content-length", None)

    resp = requests.request(method, url, headers=headers, data = body, timeout = 10)
    return resp

def send(request_full, sql):
    """替换awa为闭合语句，并发送请求"""
    try:
        return input_process(request_full, sql)
    except Exception as e:
        print(f"[-] 请求异常:{e}")
        return None