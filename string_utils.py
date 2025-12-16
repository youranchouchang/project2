def count_a_strings(text):
    """统计以 'a' 开头且长度 ≥5 的单词数量"""
    words = text.split()
    count = 0
    for word in words:
        if word.startswith('a') and len(word) >= 5:
            count += 1
    return count

# 测试代码
if __name__ == "__main__":
    sample_text = "Antelope always asks about advanced algorithms"
    print(count_a_strings(sample_text))  # 应输出 3