import pykakasi

def add_furigana(text):
    kks = pykakasi.kakasi()
    result = kks.convert(text)
    html_output = ""
    
    for item in result:
        # Only add furigana if the word contains Kanji (orig != hira)
        if item['orig'] != item['hira']:
            html_output += f"<ruby>{item['orig']}<rt style='font-size: 0.6em; color: gray;'>{item['hira']}</rt></ruby>"
        else:
            html_output += item['orig']
            
    return html_output