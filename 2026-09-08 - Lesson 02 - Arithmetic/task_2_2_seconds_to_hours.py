# Lesson 2 - Task 2.2
# A variable holds a duration in seconds: total = 3725.
# Print it as hours, minutes and seconds (1 h 2 min 5 s).

total = 3725

hours = total // 3600
rest = total % 3600          # what is left after taking out the hours
minutes = rest // 60
seconds = rest % 60

print(f"{total} seconds = {hours} h {minutes} min {seconds} s")
