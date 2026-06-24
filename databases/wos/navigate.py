"""从 wxy88 进入 WOS 数据库"""
import time
from playwright.sync_api import Page, TimeoutError


def _next(page: Page, role: str, name: str, exact: bool = False, timeout: int = 15000):
    """等目标出现 → 点击"""
    el = page.get_by_role(role, name=name, exact=exact)
    el.wait_for(state="visible", timeout=timeout)
    el.click()


def enter_wos(page: Page) -> Page:
    page.goto("http://www.wxy88.top/")

    _next(page, "link", "英文数据库")
    with page.expect_popup() as popup:
        _next(page, "link", "WOS入口1", exact=True)
    wos = popup.value

    with wos.expect_popup():
        _next(wos, "button", "第一步点我")
    time.sleep(5)
    _next(wos, "button", "第二步点我")

    _next(wos, "button", "Accept")

    try:
        _next(wos, "button", "Accept all", timeout=5000)
    except TimeoutError:
        pass

    return wos
