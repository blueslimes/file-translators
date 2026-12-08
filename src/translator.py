import googletrans

from opencc import OpenCC


def opencc_translator(data: list[tuple[list[str], list[bool]]], config: str = 's2twp') -> list[tuple[list[str], list[bool]]]:
    """
    data: list[tuple[list[str], list[bool]]]，每個元素為 一行的 (segments, translate)，兩個 list 以相同索引互相對應。
    config: OpenCC 設定

    return: list[tuple[list[str], list[bool]]]，每個元素為 一行的 (segments, translate)，兩個 list 以相同索引互相對應。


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
    for (segments, translate) in data:
        translated_segments = []
        for i, (segment, need_translate) in enumerate(zip(segments, translate)):
            if need_translate:
                translated_segments.append(converter.convert(segment))
            else:
                translated_segments.append(segment)
        translated_data.append((translated_segments, translate))
    
    return translated_data



async def google_translator(data:list[tuple[list[str], list[bool]]], source_language: str = "auto", target_language: str = "zh-tw") -> list[tuple[list[str], list[bool]]]:
    """
    data: list[tuple[list[str], list[bool]]]，每個元素為 一行的 (segments, translate)，兩個 list 以相同索引互相對應。
    source_language: 來源語言
    target_language: 目標語言

    return: list[tuple[list[str], list[bool]]]，每個元素為 一行的 (segments, translate)，兩個 list 以相同索引互相對應。

    使用時需要加await，因為 googletrans 是非同步的。

    Google 常用語言代碼：
    - zh-cn: 簡體中文
    - zh-tw: 繁體中文
    - ja: 日文
    - en: 英文
    """
    
    translated_data = []
    async with googletrans.Translator() as translator:
        for (segments, translate) in data:
            translated_segments = []
            for i, (segment, need_translate) in enumerate(zip(segments, translate)):
                if need_translate:
                    translating = await translator.translate(segment, src=source_language, dest=target_language)
                    translated_segment = translating.text
                    translated_segments.append(translated_segment)
                else:
                    translated_segments.append(segment)
            translated_data.append((translated_segments, translate))

    return translated_data
