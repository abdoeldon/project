def calculate_heart_rate(beat_times_seconds):
    if len(beat_times_seconds) < 2:
        return None

    ibi_intervals = []
    for i in range(1, len(beat_times_seconds)):
        interval = beat_times_seconds[i] - beat_times_seconds[i-1]
        ibi_intervals.append(interval)

    average_ibi = sum(ibi_intervals) / len(ibi_intervals)
    
    heart_rate_bpm = 60.0 / average_ibi
    
    return heart_rate_bpm

sample_beats = [1.0, 1.8, 2.6, 3.4, 4.2]

hr = calculate_heart_rate(sample_beats)

if hr is not None:
    print(f"معدل نبضات القلب (BPM): {hr:.2f}")