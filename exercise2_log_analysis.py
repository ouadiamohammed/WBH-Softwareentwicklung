#!/usr/bin/env python3

"""
exercise2_log_analysis

This exercise provides utilities for parsing, filtering and exporting log data stored in a CSV file.
Logs are grouped by severity level (INFO, WARNING, ERROR), are filtered by a date range and written back to csv files per log level.
"""

from datetime import datetime
import csv
import argparse
import os
from typing import Iterator, Dict, Set
import logging

LEVELS: Set[str] = {"INFO", "WARNING", "ERROR"}
TIMESTAMP_FORMAT: str= "%Y-%m-%dT%H:%M:%S"

logger = logging.getLogger(__name__)

def parse_log(file_path: str, strict: bool= False) -> Dict[str, Dict[datetime, str]]:
    """
    Reads the CSV file and groups entries by log level.

    Parameters
    ----------
    file_path: str
        The path to the CSV file.
    strict: bool
        raises on first parse error if True otherwise logs and continues
    Returns
    -------
    Dict[str, Dict[datetime, str]]
        A dictionary mapping levels to a dictionary of datetime as a key and the log data as the value. 
    """
    logs: Dict[str, Dict[datetime, str]]= {level: {} for level in LEVELS}
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            reader: Iterator[Dict[str, str]] = csv.DictReader(file)
            for row_number, row in enumerate(reader, start=2):
                try:
                    if row is None:
                        raise ValueError("Empty row")
                    timestamp_str: str= row.get('timestamp', '').strip()
                    level: str= row.get('level', '').strip()
                    message: str= row.get('message', '').strip()
                    
                    if not timestamp_str:
                        raise ValueError("Missing timestamp")
                    if level not in LEVELS:
                        raise ValueError(f"Invalid log level '{level}'")
                    date_time: datetime= datetime.strptime(timestamp_str, TIMESTAMP_FORMAT)
                    logs[level][date_time] = message
                except Exception as err:
                    logger.warning("Parse error at line %d: %s", row_number, err)
                    if strict:
                        raise
                    
    except FileNotFoundError:
        logger.error("Input file not found: %s", file_path)
        raise
    except Exception:
        logger.error("Unexpected error while reading logs")
        raise
    return logs


def filter_logs(logs: Dict[str, Dict[datetime, str]], start_date: str, end_date: str) -> Dict[str, Dict[datetime, str]]:
    """
    Filtering the log entries by timestamp range
    
    Parameters
    ----------
    logs: Dict[str, Dict[datetime, str]]
        A dictionary mapping levels to a dictionary of datetime as a key and the log data as the value. 
    start_date: datetime
        The start date used for filtering.
    end_date: datetime
        The end date used for filtering.

    Returns
    -------
    Dict[str, Dict[datetime, str]]
        A dictionary mapping levels to a dictionary of datetime as a key and the log data as the value. 
    """
    filtered_logs: Dict[str, Dict[datetime, str]]= {level: {} for level in LEVELS}
    try:
        start_dt: datetime= datetime.strptime(start_date, TIMESTAMP_FORMAT)
        end_dt: datetime= datetime.strptime(end_date, TIMESTAMP_FORMAT)
        if start_dt > end_dt:
            raise ValueError("Start date must be less or equal to end date")
        for level in logs:
            filtered_logs[level] = {timestamp: message for timestamp, message in logs[level].items() if start_dt <= timestamp <= end_dt}
    except Exception as e:
        logger.error("%s", e)
        raise

    return filtered_logs

def write_logs_to_csv(logs: Dict[datetime, str], output_file: str, delimiter: str=' ') -> None:
    """
    Write logs entries to a CSV file sorted by timestamp.
    
    Parameters
    ----------
    logs: Dict[datetime, str]
        dictionary of datetime as a key and the log data as the value
    output_file: str
        The  output file to write the logs entries
    delimiter: str
        The delimiter
    """
    try:
        with open(output_file, 'w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file, delimiter=delimiter)
            writer.writerow(['timestamp', 'message'])
            for timestamp in sorted(logs.keys()):
                writer.writerow([timestamp.strftime(TIMESTAMP_FORMAT), logs[timestamp]])
    except FileNotFoundError:
        logger.error("Output file not found: %s", output_file)
        raise

def main() -> int:
    logging.basicConfig(level=logging.WARNING, format="%(levelname)s: %(message)s")
    parser: argparse.ArgumentParser = argparse.ArgumentParser(
        description="Parse and filter log files based in date range.",
        epilog=(
            "Example usage:\n"
            "   python exercise2_log_analysis.py log.csv . -s 2024-08-30T00:00:00 -e 2024-08-30T23:59:59"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter
    )

    parser.add_argument('input_csv', help='Path to the input_csv log file (CSV format).')
    parser.add_argument('output_dir', help='Path to the output_dir filtered log files (CSV format).')
    parser.add_argument('-s', '--start-date', required=True ,help='Start date for filtering logs (YYYY-MM-DDTHH:MM:SS).')
    parser.add_argument('-e', '--end-date', required=True ,help='End date for filtering logs (YYYY-MM-DDTHH:MM:SS).')

    args: argparse.Namespace= parser.parse_args()
    try:
        os.makedirs(args.output_dir, exist_ok=True)

        logs: Dict[str, Dict[datetime, str]]= parse_log(args.input_csv)
        filtered_logs: Dict[str, Dict[datetime, str]]= filter_logs(logs, args.start_date, args.end_date) if args.start_date and args.end_date else logs

        for level in LEVELS:
            output_file: str= os.path.join(args.output_dir, f'{level.lower()}_logs.csv')
            write_logs_to_csv(filtered_logs[level], output_file)
    except Exception:
        return 1
    return 0

if __name__ == '__main__':
    main()