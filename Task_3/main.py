import sys


def parse_log_line(line):
    parts = line.strip().split(maxsplit=3)

    if len(parts) != 4:
        raise ValueError("Invalid log format")

    date = parts[0]
    time = parts[1]
    level = parts[2]
    message = parts[3]

    return {
        "date": date,
        "time": time,
        "level": level,
        "message": message
    }


def load_logs(file_path):
    logs = []

    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            try:
                log = parse_log_line(line)
                logs.append(log)

            except ValueError:
                print(f"Invalid log line: {line.strip()}")

    return logs


def filter_logs_by_level(logs, level):
    result = filter(
        lambda log: log["level"].lower() == level.lower(),
        logs
    )

    return list(result)


def count_logs_by_level(logs):
    counts = {}

    for log in logs:
        level = log["level"]

        if level in counts:
            counts[level] += 1
        else:
            counts[level] = 1

    return counts


def display_log_counts(counts):
    print("Рівень логування | Кількість")
    print("-----------------|----------")

    for level, count in counts.items():
        print(f"{level:<16} | {count}")


def main():
    if len(sys.argv) < 2:
        print("Please enter log file path.")
        return

    file_path = sys.argv[1]

    try:
        logs = load_logs(file_path)

    except FileNotFoundError:
        print("File not found.")
        return

    except OSError:
        print("Error reading file.")
        return

    counts = count_logs_by_level(logs)

    display_log_counts(counts)

    if len(sys.argv) > 2:
        level = sys.argv[2]

        filtered_logs = filter_logs_by_level(logs, level)

        print()
        print(f"Деталі логів для рівня '{level.upper()}':")

        if len(filtered_logs) == 0:
            print("Logs not found.")

        for log in filtered_logs:
            print(
                f"{log['date']} "
                f"{log['time']} - "
                f"{log['message']}"
            )


if __name__ == "__main__":
    main()