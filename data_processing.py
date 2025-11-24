# 数据处理基础模板
import pandas as pd

def process_data(csv_file):
    """处理CSV数据的万能模板"""
    # 读取数据
    df = pd.read_csv(csv_file)
    
    # 查看基本信息
    print("数据形状:", df.shape)
    print("列名:", df.columns.tolist())
    
    # 处理空值
    df = df.dropna()
    
    # 简单的数据筛选
    result = df[df['score'] > 60]  # 修改列名和条件
    
    return result

# 使用示例
# processed_data = process_data("students.csv")