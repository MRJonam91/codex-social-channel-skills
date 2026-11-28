#!/usr/bin/env python3
"""Summarize a two-column audience retention CSV with explicit units.

Adapted from the workflow in youtube-agent-skill by Jake Schincariol (MIT).
The copyright notice for that project accompanies this skill.
"""

import argparse
import csv
import json
import math
from pathlib import Path


def number(cell):
    value = float(cell.strip().removesuffix('%').strip().replace(',', '.'))
    if not math.isfinite(value):
        raise ValueError('valore non finito')
    return value


def read_points(path, delimiter, values):
    points = []
    with path.open(encoding='utf-8-sig', newline='') as source:
        rows = csv.reader(source, delimiter=delimiter)
        next(rows, None)
        for line, row in enumerate(rows, start=2):
            if not row or all(not cell.strip() for cell in row):
                continue
            if len(row) != 2:
                raise ValueError(f'riga {line}: attese due colonne')
            try:
                position, audience = map(number, row)
            except ValueError as exc:
                raise ValueError(f'riga {line}: attesi due numeri finiti') from exc
            if values == 'ratio':
                audience *= 100
            if position < 0 or audience < 0 or not math.isfinite(audience):
                raise ValueError(f'riga {line}: posizione o pubblico fuori intervallo')
            if points and position <= points[-1][0]:
                raise ValueError(f'riga {line}: servono posizioni crescenti e univoche')
            points.append((position, audience))
    if len(points) < 2:
        raise ValueError('servono almeno due punti oltre all’intestazione')
    return points


def summarize(points, axis, duration):
    if axis == 'percent' and points[-1][0] > 100:
        raise ValueError('con asse percentuale la posizione massima è 100')
    if axis == 'seconds' and duration and points[-1][0] > duration:
        raise ValueError('l’ultima posizione supera la durata')

    cutoff = 30
    if axis == 'percent':
        cutoff = min(30 / duration * 100, 100) if duration else 10
    opening = [point for point in points if point[0] <= cutoff]

    drops = []
    for earlier, later in zip(points, points[1:]):
        position, audience = later
        drop = earlier[1] - audience
        if drop <= 0:
            continue
        seconds = position if axis == 'seconds' else None
        if axis == 'percent' and duration:
            seconds = position / 100 * duration
        drops.append({
            'from_position': earlier[0],
            'to_position': position,
            'drop_pp': round(drop, 3),
            'at_seconds': round(seconds, 3) if seconds is not None else None,
        })
    drops.sort(key=lambda interval: interval['drop_pp'], reverse=True)

    opening_window = None
    if len(opening) >= 2:
        opening_window = {
            'position': opening[-1][0],
            'drop_pp': round(opening[0][1] - opening[-1][1], 3),
        }
    return {
        'axis': axis,
        'points': len(points),
        'start_position': points[0][0],
        'start_pp': points[0][1],
        'end_position': points[-1][0],
        'end_pp': points[-1][1],
        'opening_window': opening_window,
        'largest_drops': drops[:5],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv', type=Path)
    parser.add_argument('--axis', choices=['seconds', 'percent'], required=True)
    parser.add_argument('--values', choices=['percent', 'ratio'], default='percent')
    parser.add_argument('--duration', type=float, help='Durata del video in secondi')
    parser.add_argument('--delimiter', choices=[',', ';'], default=',')
    args = parser.parse_args()
    if args.duration is not None and (args.duration <= 0 or not math.isfinite(args.duration)):
        parser.error('la durata deve essere un numero finito positivo')

    try:
        points = read_points(args.csv, args.delimiter, args.values)
        result = summarize(points, args.axis, args.duration)
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))
    print(json.dumps(result, ensure_ascii=False, allow_nan=False, indent=2))


if __name__ == '__main__':
    main()
