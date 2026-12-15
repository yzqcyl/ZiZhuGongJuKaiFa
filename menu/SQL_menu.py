"""SQL注入相关功能菜单"""
from SQL.SQL_check import *

def SQL_menu():
    print("---SQL注入---")
    print("1.闭合条件判断")

    i = input("[+] 请输入序号:")
    match i:
        case "1":
            SQL_closed_check()
    return