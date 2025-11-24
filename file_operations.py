# 文件读写万能模板
def read_file(filename):
    """读取文件内容"""
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        print(f"文件 {filename} 不存在")
        return ""

def write_file(filename, content):
    """写入文件内容"""
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(content)

# 使用示例
content = read_file("test.txt")
write_file("output.txt", "Hello World!")