from datetime import datetime, timedelta

def date_window(days: int) -> tuple[str, str]:
    
    current_date = datetime.now()
    start_date = current_date - timedelta(days=days)
    return start_date.strftime("%Y-%m-%d"), current_date.strftime("%Y-%m-%d")