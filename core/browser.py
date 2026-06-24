"""浏览器管理：加载已保存的登录会话（所有数据库共享）"""
import pathlib
from playwright.sync_api import sync_playwright


def launch(auth_file: str = "", headless: bool = False):
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch(headless=headless)
    context = browser.new_context(storage_state=auth_file) if auth_file else browser.new_context()
    return browser, context
