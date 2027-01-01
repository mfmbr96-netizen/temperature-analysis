"""
Analysis functions (standard library plus tabulate).
"""
import statistics

from tabulate import tabulate


def block_summary(rows, block_size=30):
    """
    Summarise the temperature in blocks of days.

    Parameters
    ----------
    rows : list of dict
        Cleaned data, each row with 'day' and 'temperature'.
    block_size : int
        Number of days per block.

    Returns
    -------
    list of dict
        One dictionary per block with 'block', 'first_day', 'last_day',
        'mean', 'min' and 'max'.
    """
    blocks = {}
    for row in rows:
        number = (row['day'] - 1) // block_size + 1
        blocks.setdefault(number, []).append(row)

    summary = []
    for number in sorted(blocks):
        members = blocks[number]
        values = [row['temperature'] for row in members]
        summary.append({
            'block': number,
            'first_day': members[0]['day'],
            'last_day': members[-1]['day'],
            'mean': statistics.mean(values),
            'min': min(values),
            'max': max(values),
        })
    return summary


def linear_trend(rows):
    """
    Least-squares straight line through the temperature data.

    Returns
    -------
    tuple
        (slope, intercept) where slope is in degrees per day.
    """
    x = [row['day'] for row in rows]
    y = [row['temperature'] for row in rows]
    x_mean = sum(x) / len(x)
    y_mean = sum(y) / len(y)
    numerator = sum((xi - x_mean) * (yi - y_mean) for xi, yi in zip(x, y))
    denominator = sum((xi - x_mean) ** 2 for xi in x)
    slope = numerator / denominator
    intercept = y_mean - slope * x_mean
    return slope, intercept


def text_bar_chart(labels, values, width=40):
    """
    Build a simple horizontal bar chart made of '#' characters.

    Bars are scaled so that the largest value has `width` characters.
    """
    largest = max(values)
    lines = []
    for label, value in zip(labels, values):
        bar = '#' * round(value / largest * width) if largest > 0 else ''
        lines.append(f"{label:>10} | {bar} {value:.1f}")
    return '\n'.join(lines)


def table_text(rows, headers):
    """Format rows (a list of lists) as a plain-text table."""
    return tabulate(rows, headers=headers, floatfmt=".2f")


def html_table(rows, headers):
    """Format rows (a list of lists) as an HTML table string."""
    html = ['<table>', '<tr>']
    html += [f'<th>{h}</th>' for h in headers]
    html.append('</tr>')
    for row in rows:
        html.append('<tr>')
        for value in row:
            text = f'{value:.2f}' if isinstance(value, float) else value
            html.append(f'<td>{text}</td>')
        html.append('</tr>')
    html.append('</table>')
    return ''.join(html)


if __name__ == "__main__":
    # Run from the project root with:  python -m src.analysis
    from src.data_processing import load_processed

    data = load_processed('data/processed/temperature_processed.csv')
    summary = block_summary(data)

    table = [[s['block'], s['first_day'], s['last_day'],
                s['mean'], s['min'], s['max']] for s in summary]
    print(table_text(table, ['Block', 'From', 'To', 'Mean', 'Min', 'Max']))
    print()
    print(text_bar_chart([f"block {s['block']}" for s in summary],
                            [s['mean'] for s in summary]))
    slope, intercept = linear_trend(data)
    print(f"\nOverall trend: {slope * 365:.2f} C per 365 days")