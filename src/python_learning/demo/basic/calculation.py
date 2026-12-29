def calculate_score(score_array: list) -> str:
    """
    计算成绩的平均分，去掉最高分和最低分后取平均值
    :param score_array: 成绩列表
    :return: 平均分
    """
    if len(score_array) < 3:
        raise ValueError("成绩列表至少需要三个成绩")
    sorted_scores = sorted(score_array)
    trimmed_scores = sorted_scores[1:-1]  # 去掉最高分和最低分
    average_score = sum(trimmed_scores) / len(trimmed_scores)
    print(f"去掉最高分和最低分后的平均成绩为：{average_score}")
    return f"{average_score:.2f}"
