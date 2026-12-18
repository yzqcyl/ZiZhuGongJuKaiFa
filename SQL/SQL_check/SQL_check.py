""""SQL注入功能实现"""
from SQL.SQL_check.SQL_check_boolean_base import boolean_base
from SQL_check.SQL_check_error_base import error_base


def SQL_closed_check():
    _code = input("[+] 请把完整请求写入request.txt文件，注入点用awa占位(已完成输入y继续):")
    if _code == "y":
        with open("request.txt", encoding="utf-8") as f:
            request_full = f.read()
    else:
        print("[-] 已退出程序")
        return False

    # 报错注入检测
    if error_base(request_full):
        return True
    #布尔差分检测
    if boolean_base(request_full):
        return True