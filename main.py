"""工具第一级主菜单"""
from menu.SQL_menu import SQL_menu

def main():
    print("---主菜单---")
    print("1.SQL注入")

    i = input("[+] 请输入序号:")
    match i:
        case "1":
            SQL_menu()

if __name__ == "__main__":
    main()