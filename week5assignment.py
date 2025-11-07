def add_racer(racers, lap_times, new_racer, new_time):
    racers.append(new_racer)
    lap_times.append(new_time)
def disqualify_racer(racers, lap_times, racer_to_disqualify):
    if racer_to_disqualify not in racers:
          return False
    else:
        for i in range(len(racers)):
             if racers[i]==racer_to_disqualify:
              racers.pop(i)
              lap_times.pop(i)
              return False 
def get_fastest_laps(racers, lap_times, count):
    f_racers=racers[:]
    f_times=lap_times[:]
    fastest_racers=[]
    for i in range(count):
        fastest_v=0
        for i in range(1,len(f_times)):
            if f_times[i] < f_times[fastest_v]:
                fastest_v=i
        fastest_racers.append(f_racers[fastest_v])
        f_racers.pop(fastest_v)
        f_times.pop(fastest_v)
    return fastest_racers
    
def manage_race_results(initial_racers, initial_times, new_racer_data, racer_to_disqualify, top_count):
    n_racers=initial_racers[:]
    n_times=initial_times[:]
    add_racer(n_racers,n_times,new_racer_data[0],new_racer_data[1])
    disqualify_racer(n_racers,n_times,racer_to_disqualify)
    fastest_racer_name=get_fastest_laps(n_racers,n_times,top_count)
    return n_racers, fastest_racer_name
racers = ["Axel", "Blaze", "Cruz", "Dash", "Echo"]
times = [95.42, 94.88, 96.10, 95.90, 94.99]
new_racer = ["Fang", 94.50]
disqualify_name = "Dash"
count = 3
final_racers, fastest_list = manage_race_results(racers, times, new_racer, disqualify_name, count)
print("Final racers:",final_racers)
print("Fastest list:",fastest_list)
