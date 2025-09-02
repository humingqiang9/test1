#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import datetime

def print_current_datetime():
  """Выводит текущую дату и время."""
  now = datetime.datetime.now()
  print(f"Текущая дата и время: {now}")

if __name__ == "__main__":
  print_current_datetime()