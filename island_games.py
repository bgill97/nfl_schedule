from schedule_generation import full_schedule

print(full_schedule)

for week in range(1,19):
    island_games = full_schedule[full_schedule["week"] == week].sample(n=3)
    print(island_games)