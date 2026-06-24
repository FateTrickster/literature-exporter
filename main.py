"""文献批量导出工具 —— 统一入口"""
import pathlib
import yaml
from core import browser
from databases.wos import enter_wos, first_search, next_search, export_ris


def run(cfg: dict):
    db = cfg.get("active_database", "wos")
    queries = cfg[db]["queries"]
    record_count = cfg[db].get("test_size", 5)
    auth_file = str((pathlib.Path(__file__).parent / cfg["auth"]["state_file"]).resolve())
    headless = cfg["safety"].get("headless", False)

    print(f"目标数据库: {db}")
    print("启动浏览器...")
    b, ctx = browser.launch(auth_file=auth_file, headless=headless)
    page = ctx.new_page()

    try:
        print("进入数据库...")
        db_page = enter_wos(page)

        for i, query in enumerate(queries):
            print(f"\n--- 第 {i+1}/{len(queries)} 轮 ---")
            print(f"检索: {query}")

            if i == 0:
                first_search(db_page, query)
            else:
                next_search(db_page, query)

            print(f"导出 {record_count} 条...")
            path = export_ris(db_page, record_count, batch=i+1)
            print(f"文件: {path}")

    finally:
        ctx.close()
        b.close()


if __name__ == "__main__":
    cfg_path = pathlib.Path(__file__).parent / "config.yaml"
    with open(cfg_path, encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    run(cfg)
