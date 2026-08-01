#!/bin/sh
set -e

python -m pytest
python -m reports.report_generator.generate_report