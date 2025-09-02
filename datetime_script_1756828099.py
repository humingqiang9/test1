#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import datetime

def main():
    """Выводит текущую дату и время."""
    current_time = datetime.datetime.now()
    print(f"Текущая дата и время: {current_time}")

if __name__ == "__main__":
    main()