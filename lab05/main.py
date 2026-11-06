from logstats import parse_event, count_levels, top_errors, format_report

events = []
lines = []
try:
    with open('events.log', 'r', encoding = 'utf-8') as file :
        for line in file:
            lines.append(line)
            try:
                event = parse_event(line)
                events.append(parse_event(line))
                print(parse_event(line))
            except ValueError:
                continue
    counts = count_levels(lines)
    errors = top_errors(lines, 3)
    total = len(events)

    print(total)
    print(counts["ERRORS"])
    print(counts["BROKEN"])

    report = format_report(counts, errors)
    with open('report.txt', 'w', encoding = 'utf-8') as file:
        file.write(report)
except FileNotFoundError:
    print("Файл не найден")
    