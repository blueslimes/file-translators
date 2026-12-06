import googletrans

from opencc import OpenCC


def opencc_translator(data:list[tuple[str, str | None]], config: str = 's2twp') -> list[tuple[str, str]]:
    """
    data: list[tuple[str, str | None]]，每個元素為 (不須翻譯區塊, 待翻譯文字)
    config: OpenCC 設定

    return: list[tuple[str, str]]，每個元素為 (不須翻譯區塊, 翻譯後文字)



    OpenCC 設定檔命名規則：[來源]2[目標][選項].json
    - s: 簡體中文 (Simplified)
    - t: OpenCC 標準繁體 (Traditional)
    - tw: 台灣正體 (Taiwan)
    - hk: 香港繁體 (Hong Kong)
    - jp: 日文漢字 (Japanese)
    - p: 選項，連同地區慣用詞彙一起轉換 (Phrases)，無 p 則僅轉換字形
    """
    converter = OpenCC(config)

    translated_data = []

    for (key, value) in data:
        if  value is None:
            translated_data.append((key, None))
        else:

            translated_value = converter.convert(value)
            translated_data.append((key, translated_value))
    
    return translated_data



async def google_translator(data:list[tuple[str, str | None]], source_language: str = "auto", target_language: str = "zh-tw") -> list[tuple[str, str]]:
    """
    data: list[tuple[str, str | None]]，每個元素為 (不須翻譯區塊, 待翻譯文字)
    source_language: 來源語言
    target_language: 目標語言

    return: list[tuple[str, str]]，每個元素為 (不須翻譯區塊, 翻譯後文字)

    使用時需要加await，因為 googletrans 是非同步的。

    Google 常用語言代碼：
    - zh-cn: 簡體中文
    - zh-tw: 繁體中文
    - ja: 日文
    - en: 英文
    """
    

    translated_data = []
    async with googletrans.Translator() as translator:

        for (key, value) in data:
            if  value is None:
                translated_data.append((key, None))
            else:
                translated_value = await translator.translate(value, src=source_language, dest=target_language)
                translated_data.append((key, translated_value.text))

    return translated_data
