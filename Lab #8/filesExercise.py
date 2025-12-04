def get_variables():
    students = {}
    with open("students.txt", "r") as f:
        next(f)
        for line in f:
            student_id, name = line.strip().split(", ")
            students[student_id] = name

    scores = {}
    with open("scores.txt", "r") as f:
        next(f)
        for line in f:
            student_id, assignment, score = line.strip().split(", ")
            score = int(score)
            if student_id not in scores:
                scores[student_id] = []
            scores[student_id].append(score)

    return students, scores


def calculations(students, scores):
    master_grades = {}
    for student_id, name in students.items():
        score_list = scores.get(student_id, [])
        total_scores = len(score_list)
        sum_scores = sum(score_list)
        avg_score = sum_scores / total_scores if total_scores > 0 else 0
        master_grades[student_id] = [name, total_scores, sum_scores, round(avg_score, 1)]
    return master_grades


def make_new_file(master_grades):
    with open("grades.txt", "w") as f:
        f.write("Student ID,Name,Total Scores,Sum of All Scores,Score Average\n")
        ids = list(master_grades.keys())
        for i, student_id in enumerate(ids):
            name, total, total_sum, avg = master_grades[student_id]
            line = f"{student_id},{name},{total},{total_sum},{avg}"
            if i != len(ids) - 1:
                line += "\n"
            f.write(line)

def main():
    students, scores = get_variables()
    master_grades = calculations(students, scores)
    make_new_file(master_grades)


if __name__ == "__main__":
    main()
