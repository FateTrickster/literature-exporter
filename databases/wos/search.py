"""在 WOS 中执行高级检索"""
import time
from playwright.sync_api import Page, TimeoutError


def _go_to_query_builder(page: Page):
    """导航到 Query Builder 页面"""
    nav = page.get_by_role("navigation", name="Main Nav tab landmark")
    link_as = nav.get_by_role("link", name="Advanced Search")
    link_as.wait_for(state="visible", timeout=15000)
    link_as.click()

    link_qb = page.get_by_role("link", name="QUERY BUILDER")
    link_qb.wait_for(state="visible", timeout=15000)
    link_qb.click()

    try:
        page.get_by_role("button", name="Close this tour").click(timeout=5000)
    except TimeoutError:
        pass


def first_search(page: Page, query: str) -> None:
    """第一次检索：需要等页面加载、处理 Cookie、导航到 Query Builder"""
    time.sleep(5)
    try:
        page.get_by_role("button", name="Accept all").click(timeout=5000)
    except TimeoutError:
        pass
    _go_to_query_builder(page)
    _do_search(page, query)


def next_search(page: Page, query: str) -> None:
    """后续检索：回到 Query Builder 然后搜索"""
    time.sleep(3)
    _go_to_query_builder(page)
    _do_search(page, query)


def _do_search(page: Page, query: str) -> None:
    """填入检索式并搜索"""
    qb = page.get_by_role("textbox", name="Query Preview")
    qb.wait_for(state="visible", timeout=10000)
    qb.click()
    qb.fill(query)
    page.get_by_role("button", name="Search", exact=True).click()
    page.get_by_role("button", name="Export").wait_for(state="visible", timeout=30000)
