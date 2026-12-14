""""SQL注入功能实现"""
from input_processing import input_process

CLOSURES = ["", "'", '"', ")", "')", '")', "'))", "%'"]

def SQL_closed_check():
    request_full = input("请输入完整请求（注入点用awa占位）:")
    #开始尝试注入
    for c in CLOSURES:
        resp = input_process(request_full, c)

    return