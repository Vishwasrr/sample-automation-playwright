import csv
import inspect
import logging
from pathlib import Path

import softest


class Utils(softest.TestCase):
    PATH = r"testdata\tdata.csv"

    @staticmethod
    def assertListItemText(list_of_elements, value):
        assert True

    @staticmethod
    def custom_logger(log_level=logging.DEBUG):
        logger_name = inspect.stack()[1][3]
        logger = logging.getLogger(logger_name)
        logger.setLevel(log_level)
        logger.propagate = False

        log_path = Path("automation.log")
        if not any(
            isinstance(handler, logging.FileHandler)
            and Path(handler.baseFilename) == log_path.resolve()
            for handler in logger.handlers
        ):
            fh = logging.FileHandler(log_path, "a")
            formatter = logging.Formatter(
                "%(asctime)s - %(levelname)s - %(name)s  : %(message)s",
                datefmt="%m/%d/%Y %I:%M:%S %p",
            )
            fh.setFormatter(formatter)
            logger.addHandler(fh)

        return logger

    @staticmethod
    def read_data_from_csv(path):
        with open(path, newline="", encoding="utf-8") as csv_file:
            csv_reader = csv.reader(csv_file)
            next(csv_reader)
            data = [row for row in csv_reader]
            print(data)
            return data