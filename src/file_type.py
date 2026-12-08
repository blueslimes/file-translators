



def read_ini(path: str, encoding: str) -> list[tuple[list[str], list[bool]]]:
    """
    每行回傳 (segments, translate)，兩個 list 以相同索引互相對應。
    segments 保存原行切分後的文字；translate 為 True 的片段需要翻譯。
    區段、註解及沒有引號字串值的行，整行標記為不需翻譯。
    """
    # 逐行讀取，保留每行內容供之後重建。
    with open(path, "r", encoding=encoding) as file:
        lines = file.readlines()

    result = []
    for line in lines:
        stripped_line = line.lstrip()
        # 區段、註解和非鍵值行都原樣保留。
        if stripped_line.startswith((";", "[")) or "=" not in line:
            result.append(([line], [False]))
            continue

        # 只在第一個等號後尋找值的引號。
        value_start = line.index("=") + 1
        double_quote = line.find('"', value_start)
        single_quote = line.find("'", value_start)
        if double_quote == -1 and single_quote == -1:
            result.append(([line], [False]))
            continue

        # 以最先出現的引號作為字串邊界類型。
        if double_quote == -1 or (
            single_quote != -1 and single_quote < double_quote
        ):
            opening_quote, quote = single_quote, "'"
        else:
            opening_quote, quote = double_quote, '"'

        # 使用同種引號最後一次出現的位置，界定要翻譯的內容。
        closing_quote = line.rfind(quote)
        if closing_quote <= opening_quote:
            result.append(([line], [False]))
            continue

        text_start = opening_quote + 1
        # 切出引號前、待翻譯內容和引號後的文字，原樣保留其餘部分。
        segments = [
            line[:text_start],
            line[text_start:closing_quote],
            line[closing_quote:],
        ]
        translate = [False, True, False]
        result.append((segments, translate))
        
    return result
    

def read_json(path: str, encoding: str) -> list[tuple[list[str], list[bool]]]:
    """
    每行回傳 (segments, translate)，兩個 list 以相同索引互相對應。
    segments 保存原行切分後的文字；translate 為 True 的片段需要翻譯。
    目前只處理簡單的 key:value 字串格式，JSON key 不翻譯。
    """
    result = []
    # 保留原始換行，重建時不改變行格式。
    with open(path, "r", encoding=encoding) as file:
        for line in file:
            # 只檢查冒號後的 value，不處理前面的 key。
            colon = line.find(":")
            opening_quote = line.find('"', colon + 1)
            closing_quote = line.rfind('"')

            # 沒有符合 key: "value" 格式的行，保留原文。
            if colon == -1 or opening_quote == -1 or closing_quote <= opening_quote:
                result.append(([line], [False]))  # 對應 segments，False 表示不需要翻譯
                continue

            text_start = opening_quote + 1
            # # 用格式欄位取代 value，其他行內容保留供之後還原。
            # prefix = line[:text_start].replace("{", "{{").replace("}", "}}") # 到起始引號
            # suffix = line[closing_quote:].replace("{", "{{").replace("}", "}}") # 結尾引號開始
            # template 保留字串兩側的引號；回傳的 value 只包含引號內文。
            # template = f"{prefix}{{0}}{suffix}"
            # template = f"{prefix}$value{suffix}" # $value 為佔位符，之後用翻譯結果取代。 string.Template
            segments = [
                line[:text_start],
                line[text_start:closing_quote],
                line[closing_quote:],
            ]
            translate =[False, True, False] # 對應 segments，True 表示需要翻譯
            
            result.append((segments, translate))

    return result
    
