from collections import defaultdict
from datetime import datetime

FMT = "%Y-%m-%d %H:%M:%S"


class LoginLog:
    def init(self):
        self.records = []  # لیستی از (زمان, نام کاربری)

    def add(self, time_str, username):
        username = username.strip()
        if not username:
            raise ValueError("empty username")
        t = datetime.strptime(time_str, FMT)
        self.records.append((t, username))

    def load_file(self, path):
        # هر خط: 2026-11-30 08:15:00 ali
        skipped = 0
        with open(path, encoding="utf-8") as f:
            for line in f:
                if not line.strip():
                    continue
                parts = line.split()
                try:
                    if len(parts) < 3:
                        raise ValueError
                    self.add(f"{parts[0]} {parts[1]}", " ".join(parts[2:]))
                except ValueError:
                    skipped += 1
        if skipped:
            print(f"{skipped} خط نامعتبر نادیده گرفته شد.")

    def per_user_per_day(self):
        data = defaultdict(lambda: defaultdict(int))
        for t, user in self.records:
            data[t.date()][user] += 1
        return data

    def report_counts(self):
        data = self.per_user_per_day()
        for day in sorted(data):
            print(f"\nروز {day}:")
            for user, count in sorted(data[day].items()):
                print(f"  {user}: {count} بار")

    def report_unique_per_day(self):
        data = self.per_user_per_day()
        for day in sorted(data):
            users = sorted(data[day])
            print(f"\nروز {day}: {len(users)} کاربر منحصربه‌فرد")
            print("  " + "، ".join(users))

    def report_single_login(self):
        counts = defaultdict(int)
        for _, user in self.records:
            counts[user] += 1
        singles = sorted(u for u, c in counts.items() if c == 1)
        print("کاربران با فقط یک ورود:", "، ".join(singles) if singles else "ندارد")

    def report_gaps(self, threshold=3):
        times = defaultdict(list)
        for t, user in self.records:
            times[user].append(t)
        found = False
        for user in sorted(times):
            ts = sorted(times[user])
            if len(ts) > threshold:
                found = True
                print(f"\n{user} ({len(ts)} ورود):")
                for a, b in zip(ts, ts[1:]):
                    print(f"  {a:%Y-%m-%d %H:%M:%S} -> {b:%Y-%m-%d %H:%M:%S} : {b - a}")
        if not found:
            print(f"کاربری با بیش از {threshold} ورود وجود ندارد.")


def main():
    log = LoginLog()
    menu = """
1) افزودن ورود (دستی)
2) خواندن از فایل
3) تعداد ورود هر کاربر در هر روز
4) کاربران منحصربه‌فرد هر روز
5) کاربرانی که فقط یک بار وارد شدند
6) فاصله زمانی ورودهای کاربران با بیش از ۳ ورود
0) خروج
"""
    while True:
        print(menu)
        choice = input("انتخاب: ").strip()
        try:
            if choice == "0":
                break
            elif choice == "1":
                time_str = input("زمان (YYYY-MM-DD HH:MM:SS): ").strip()
                user = input("نام کاربری: ").strip()
                log.add(time_str, user)
                print("ثبت شد.")
            elif choice == "2":
                log.load_file(input("مسیر فایل: ").strip())
                print("فایل خوانده شد.")
            elif choice in {"3", "4", "5", "6"}:
                if not log.records:
                    print("داده‌ای ثبت نشده است.")
                    continue
                {"3": log.report_counts, "4": log.report_unique_per_day,
                 "5": log.report_single_login, "6": log.report_gaps}[choice]()
            else:
                print("گزینه نامعتبر است.")
        except ValueError:
            print("فرمت زمان یا نام کاربری نادرست است.")
        except OSError:
            print("فایل پیدا نشد.")


if name == "main":
    main()
