"""数据库插件接口 —— 每个数据库实现这三个函数"""


def enter(page, auth_state: str = "") -> object:
    """从入口导航进入数据库，返回操作页面。由各库实现。"""
    raise NotImplementedError


def search(page, query: str) -> None:
    """执行检索。由各库实现。"""
    raise NotImplementedError


def export(page, record_count: int = 5, batch: int = 1) -> str:
    """导出文献记录，返回文件路径。由各库实现。"""
    raise NotImplementedError
