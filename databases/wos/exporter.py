"""从 WOS 导出 RIS 文件"""
import pathlib
from playwright.sync_api import Page

OUTPUT_DIR = pathlib.Path(__file__).parent.parent.parent / "output"


def export_ris(page: Page, record_count: int = 5, batch: int = 1) -> pathlib.Path:
    # 勾选"Select all"使 Export 按钮可用
    select_all = page.get_by_role("checkbox", name="Select all records")
    select_all.wait_for(state="visible", timeout=10000)
    select_all.check()

    # Export → RIS
    page.get_by_role("button", name="Export", exact=True).click()
    page.get_by_role("menuitem", name="RIS (other reference software)").click()

    # 选择导出范围
    page.get_by_role("radio", name="Records from:").check()

    # Full Record
    page.get_by_role("combobox", name="Filter by, Author, Title,").click()
    page.get_by_role("option", name="Full Record").click()

    # 设置数量
    rb = page.get_by_role("spinbutton", name="Input ending record range. A")
    rb.click()
    rb.press("ControlOrMeta+a")
    rb.fill(str(record_count))

    # 下载（等文件完整保存，大导出也不会丢）
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    with page.expect_download(timeout=300000) as dl:  # 等最多 5 分钟
        page.locator("#exportButton").click()
    download = dl.value
    path = OUTPUT_DIR / download.suggested_filename
    download.save_as(path)
    # 加批次编号防覆盖
    new_path = path.parent / f"batch_{batch:03d}_{path.name}"
    new_path.unlink(missing_ok=True)  # 删掉旧文件（如果有）
    path.rename(new_path)
    print(f"  ({new_path.stat().st_size:,} bytes)")
    return new_path
