BLOCK_CODES = {403, 406, 429, 501, 999}
BLOCK_WORDS = ["拦截", "blocked", "forbidden", "安全狗", "云锁", "非法请求", "waf"]

def WAF_cheak(resq):
    """用于引入检测WAF拦截"""
    if resq is None:
        return False
    if resq.status_code in BLOCK_CODES:
        return True
    for w in BLOCK_WORDS:
        if w in resq.text.lower():
            return True
    return False