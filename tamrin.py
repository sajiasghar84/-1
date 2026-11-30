from dataclasses import dataclass, field

PROBATION_LIMIT = 12  # معدل کمتر از این = مشروط


@dataclass
class Student:
    first_name: str
    last_name: str
    courses: list = field(default_factory=list)  # لیستی از (نمره, واحد)

    def gpa(self) -> float:
        total_units = sum(u for _, u in self.courses)
        if total_units == 0:
            return 0.0
        return sum(g * u for g, u in self.courses) / total_units

    def full_name(self) -> str:
        return f"{self.first_name} {self.last_name}"


def read_number(prompt, cast=float, min_value=None, max_value=None):
    while True:
        try:
            value = cast(input(prompt))
        except ValueError:
            print("ورودی نامعتبر است.")
            continue
        if min_value is not None and value < min_value:
            print(f"مقدار باید حداقل {min_value} باشد.")
        elif max_value is not None and value > max_value:
            print(f"مقدار باید حداکثر {max_value} باشد.")
        else:
            return value


def read_text(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("این مقدار نمی‌تواند خالی باشد.")


def add_student(students):
    first = read_text("نام: ")
    last = read_text("نام خانوادگی: ")
    n = read_number("تعداد درس‌ها: ", int, 1)
    courses = []
    for i in range(1, n + 1):
        grade = read_number(f"  نمره درس {i} (۰ تا ۲۰): ", float, 0, 20)
        units = read_number(f"  واحد درس {i}: ", int, 1)
        courses.append((grade, units))
    students.append(Student(first, last, courses))
    print("دانشجو ثبت شد.")


def print_sorted_by_gpa(students):
    # چاپ نام‌خانوادگی‌ها بر اساس معدل (از بیشتر به کمتر)
    for s in sorted(students, key=lambda s: s.gpa(), reverse=True):
        print(f"{s.last_name:<15} {s.gpa():.2f}")


def print_max_min(students):
    best = max(students, key=lambda s: s.gpa())
    worst = min(students, key=lambda s: s.gpa())
    print(f"بیشترین معدل: {best.full_name()} -> {best.gpa():.2f}")
    print(f"کمترین معدل: {worst.full_name()} -> {worst.gpa():.2f}")


def print_all_gpa(students):
    for s in students:
        print(f"{s.full_name():<25} {s.gpa():.2f}")


def print_probation(students):
    result = [s for s in students if s.gpa() < PROBATION_LIMIT]
    if not result:
        print("هیچ دانشجوی مشروطی وجود ندارد.")
    for s in result:
        print(f"{s.full_name():<25} {s.gpa():.2f}")


def main():
    students = []
    menu = """
1) افزودن دانشجو
2) چاپ نام‌خانوادگی‌ها بر اساس معدل
3) بیشترین و کمترین معدل
4) معدل هر دانشجو
5) لیست مشروط‌ها
0) خروج
"""
    while True:
        print(menu)
        choice = input("انتخاب: ").strip()
        if choice == "0":
            break
        if choice == "1":
            add_student(students)
            continue
        if choice not in {"2", "3", "4", "5"}:
            print("گزینه نامعتبر است.")
            continue
        if not students:
            print("ابتدا دانشجو اضافه کنید.")
            continue
        {"2": print_sorted_by_gpa, "3": print_max_min,
         "4": print_all_gpa, "5": print_probation}[choice](students)


if name == "main":
    main()