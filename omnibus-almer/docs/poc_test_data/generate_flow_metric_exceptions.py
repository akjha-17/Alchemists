import csv
import random

INPUT_FILE = "flow_metrics_daily.csv"
OUTPUT_FILE = "flow_metric_exceptions.csv"

def get_exception_types(flow_name):

    if "PublishReportToEhr" in flow_name:
        return ["TimeoutException", "IOException"]

    if "SendResultNotification" in flow_name:
        return ["IOException"]

    if "AuthenticateUser" in flow_name:
        return ["AuthorizationException"]

    if "ValidateSampleMetadata" in flow_name:
        return ["ValidationException"]

    if "ValidateResults" in flow_name:
        return ["ValidationException"]

    if "SaveSample" in flow_name:
        return ["DatabaseException"]

    if "SaveResult" in flow_name:
        return ["DatabaseException"]

    return []

with open(INPUT_FILE, encoding="utf-8") as infile, \
     open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as outfile:

    reader = csv.DictReader(infile)

    writer = csv.writer(outfile)

    writer.writerow([
        "metric_id",
        "exception_name",
        "count"
    ])

    rows_written = 0

    for row in reader:

        metric_id = row["metric_id"]
        flow_name = row["flow_name"]

        exception_count = int(row["exception_count"])

        if exception_count == 0:
            continue

        exception_types = get_exception_types(flow_name)

        if len(exception_types) == 0:
            continue

        remaining = exception_count

        for i, exception_name in enumerate(exception_types):

            if i == len(exception_types) - 1:

                count = remaining

            else:

                count = random.randint(
                    1,
                    max(1, remaining - 1)
                )

                remaining -= count

            writer.writerow([
                metric_id,
                exception_name,
                count
            ])

            rows_written += 1

print(f"Created {rows_written} exception links")