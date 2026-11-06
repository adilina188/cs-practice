def parse_event(line):
    line = line.strip().split(' ')
    if len(line) < 3:
        raise ValueError("Неверный формат")
    else:
        time, level, *message = line
        message =' '.join(message).strip()
        year = time.split('-')
        if level not in ("ERROR","WARNING","INFO","DEBUG","BROKEN"):
            raise ValueError("Неизвестный уровень")
        if not(year[0].isdigit()):
            raise ValueError("Неверный формат времени")
        return {"time" : time, "level" : level, "message" : message}
    return {}

def count_levels(lines):
    counts = {"BROKEN": 0}
    for line in lines:
        if not line.strip():
            continue
        try:
            event = parse_event(line)
            level = event["level"]
            if level not in counts:
                counts[level] = 0
            counts[level] += 1
        except ValueError:
            counts["BROKEN"] += 1
    return counts

def top_errors(lines, n):
    errors = {}
    for line in lines:
        if not line.strip():
            continue
        
        parts = line.split(' ', 2)
        if len(parts) < 3:
            continue
        if parts[1] == "ERROR":
            event = parse_event(line)
            message = event["message"]
            if message not in errors:
                errors[message] = 0
            errors[message] += 1
    result = []
    for message in errors:
        result.append([message, errors[message]])
    result.sort(key = lambda x: (-x[1], x[0]))
    return result[:n]

def format_report(counts, errors):
    report = "Отчет по журналу\n\n"
    for level in sorted(counts):
        report += level + ": " + str(counts[level]) + "\n"
    report += "\nЧастые ошибки: \n"
    for error in errors:
        report += "- " + error[0] + " - " + str(error[1]) + "\n"
    return report