# literature-exporter

文献批量导出工具，插件化架构。

## 已支持

| 数据库 | 入口 | 状态 |
|--------|------|------|
| WOS | wxy88 → CARSI | ✅ |

## 安装

```bash
pip install -r requirements.txt
playwright install chromium
```

## 配置

1. 编辑 `config.yaml`，设置 `active_database` 和检索式
2. 将登录会话文件放入 `auth/` 目录

## 使用

```bash
python main.py
```

## 架构

```
literature_exporter/
├── main.py              # 入口
├── config.yaml          # 统一配置
├── core/
│   └── browser.py       # 浏览器 + 登录态（共享）
├── databases/
│   ├── base.py          # 插件接口
│   └── wos/             # WOS 插件
│       ├── navigate.py
│       ├── search.py
│       └── exporter.py
├── auth/                # 登录会话（.gitignore）
└── output/              # 导出文件（.gitignore）
```

## 添加新数据库

1. 新建 `databases/<name>/` 目录
2. 实现 `navigate.py`, `search.py`, `exporter.py`
3. 在 `config.yaml` 添加配置段
4. 在 `main.py` 注册导入
