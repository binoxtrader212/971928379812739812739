def isMarketHoliday(date=None, isStock=False):
    from datetime import datetime
    if date is None:
        date = datetime.now()
    yyyy = str(date.year)
    mmdd = f"{date.month:02}-{date.day:02}"
    commonHolidays = {
        '2025': ['01-01', '01-20', '02-17', '05-26', '07-04', '09-01', '11-27', '12-25'],
        '2026': ['01-01', '01-19', '02-16', '05-25', '07-04', '09-07', '11-26', '12-25']
    }
    goodFridayDates = {
        '2025': ['04-18'], '2026': ['04-03']
    }
    return mmdd in commonHolidays.get(yyyy, []) or (isStock and mmdd in goodFridayDates.get(yyyy, []))
