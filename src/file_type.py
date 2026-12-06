



def read_ini(path: str, encoding: str)-> list[tuple[str, str | None]]:
    """
    每行回傳 (格式模板, 待翻譯文字)。
    區段、註解及沒有引號字串值的行，待翻譯文字為 None。
    翻譯後以 template.format(譯文) 還原該行。
    """
    # 保留原始換行，方便重建時不改變檔案排版。
    with open(path, "r", encoding=encoding) as file:
        lines = file.readlines()

    result = []
    for line in lines:
        stripped_line = line.lstrip()
        # 區段、註解和非鍵值行都原樣保留。
        if stripped_line.startswith((";", "[")) or "=" not in line:
            result.append((line, None))
            continue

        # 只在第一個等號後尋找值的引號。
        value_start = line.index("=") + 1
        double_quote = line.find('"', value_start)
        single_quote = line.find("'", value_start)
        if double_quote == -1 and single_quote == -1:
            result.append((line, None))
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
            result.append((line, None))
            continue

        text_start = opening_quote + 1
        # 保留字串前後的行內容，並原有的 {、} 加倍成 {{、}}，避免還原時誤判。
        prefix = line[:text_start].replace("{", "{{").replace("}", "}}")
        suffix = line[closing_quote:].replace("{", "{{").replace("}", "}}")
        # template 保留字串兩側的引號；回傳的 value 只包含引號內文。
        template = f"{prefix}{{0}}{suffix}"
        result.append((template, line[text_start:closing_quote]))
        
    return result
    

def read_json(path: str, encoding: str)-> list[tuple[str, str | None]]:
    """
    每行回傳 (格式模板, 待翻譯文字)。
    只考慮簡單情況的 key:value，且 value 為字串的 JSON。
    只擷取 key:value 中 value 的雙引號內容。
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
                result.append((line, None))
                continue

            text_start = opening_quote + 1
            # 用格式欄位取代 value，其他行內容保留供之後還原。
            prefix = line[:text_start].replace("{", "{{").replace("}", "}}") # 到起始引號
            suffix = line[closing_quote:].replace("{", "{{").replace("}", "}}") # 結尾引號開始
            # template 保留字串兩側的引號；回傳的 value 只包含引號內文。
            template = f"{prefix}{{0}}{suffix}"
            result.append((template, line[text_start:closing_quote]))

    return result
    
