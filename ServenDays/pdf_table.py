import pdfplumber

pdf_path = r"C:\Users\马\Desktop\软件24302马俊捷寒假社会实践.pdf"

with pdfplumber.open(pdf_path) as pdf:
    page = pdf.pages[0]

    # 针对有实线、但格子奇形怪状的表格设置
    my_settings = {
        "vertical_strategy": "lines",  # 纵向：严格按照 PDF 里的【实线】来切分列
        "horizontal_strategy": "lines",  # 横向：严格按照 PDF 里的【实线】来切分行

        # 下面这两个是终极武器：防切碎、防错位
        "snap_tolerance": 3,  # 把靠得很近的线段自动磁吸合并（防止线没接上导致漏格）
        "join_tolerance": 3,  # 把断开的线头连起来
    }

    tables = page.extract_tables(table_settings=my_settings)

    print("--- 针对有线表格优化后的结果 ---")
    for table_idx, table in enumerate(tables, 1):
        print(f"\n【表格 {table_idx}】")
        for row in table:
            # 数据清洗：干掉 [SOH]，去除多余空格
            clean_row = [str(cell).replace("\x01", "").strip() if cell else "" for cell in row]

            # 过滤掉完全是空盒子的废行，只打印有内容的行
            if any(clean_row):
                print(clean_row)