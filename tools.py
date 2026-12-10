import platform
import shutil

systemType = 'cls' if platform.system() == 'Windows' else 'clear'

def choice_process(choice):
    choices = sorted(list(map(lambda x: int(x) - 1, set([x for x in choice.strip().split(' ') if x != '']))))
    return choices

def get_terminal_width():
    # 获取终端宽度，默认为 80
    return shutil.get_terminal_size().columns

def center_text(text, width, fill_char=' '):
    # 计算中英文混合字符串实际显示宽度
    def get_str_width(s):
        width = 0
        for c in s:
            width += 2 if ord(c) > 127 else 1
        return width
    
    real_width = get_str_width(text)
    padding = width - real_width
    left_padding = padding // 2
    return fill_char * left_padding + text + fill_char * (padding - left_padding)



def welcome():
    term_width = get_terminal_width()

    # 左侧边框内部宽度
    content_width = 44

    # 左侧框内的文字
    lines = [
        "云班课辅助工具",
        "",
        "野·人出品",
        "必属精品！",
        "",
        "Version 1.0.0",
        "",
    ]

    # 右侧大号 NB!，仅使用普通 ASCII 字符
    nb_art = [
        "N   N  #####   ",
        "NN  N  #   #   ",
        " N N N  #####   ",
        "N  NN  #   #     ",
        "N   N  #####   ",
        "                 ",
        "                 ",
    ]

    border_top = "╔" + "═" * content_width + "╗"
    border_bottom = "╚" + "═" * content_width + "╝"

    output = [border_top]

    for i, line in enumerate(lines):
        left = "║" + center_text(line, content_width) + "║"

        # 右侧图案与左侧内容并排，完全位于边框之外
        right = nb_art[i] if i < len(nb_art) else ""

        output.append(left + "    " + right)

    output.append(border_bottom)

    print("\n".join(output))
