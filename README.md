# nba-box-score-calculator

#explanation

This program is able to show the statistics of 5 different players with a sixth one being added in at the end it shows the shots taken from each different scoring number while also showing the percentage that each of the players shoot from each. It also shows the adavanced stats of the players such as ts which is their true shooting percentage and efg while also being able to calculate the best person in the list at each shot and the best true shooter.

#stats calculated

it calculates the field goal percentage, three pint percentage, true shooting percentage of players. Many people dont know what these two are but the efg is the effective field goal percentage which is kind of like the normal field goal percentage but gives more credit for three pointers because they're worth more points giving them 1.5 made shots per three. The other is true shooting percentage which just measures how efficient they're in general when it comes to shooting the ball counting all of the different shots together making it the single best stat to compare scorers.

#what it ran
```
nameJokic
fieldgoals made9.9
fieldgoals attempted17.4
3point made1.7
3point attempted4.5
free throw made6.1
free throw attempted7.4
curry: 26.5 pts | fg 8.7/18.6 (46.8%) | 3p 4.4/ 11.3 (38.9%) | efg (58.6%) | ts (63.6%)
flagg: 21.0 pts | fg 8.0/17.1 (46.8%) | 3p 1.0/ 3.5 (28.6%) | efg (49.7%) | ts (54.5%)
lebron: 21.3 pts | fg 8.0/15.7 (51.0%) | 3p 1.3/ 4.2 (31.0%) | efg (55.1%) | ts (58.9%)
maxey: 28.2 pts | fg 9.9/21.4 (46.3%) | 3p 3.1/ 8.6 (36.0%) | efg (53.5%) | ts (58.7%)
doncic: 33.5 pts | fg 10.8/22.8 (47.4%) | 3p 4.0/ 10.8 (37.0%) | efg (56.1%) | ts (61.5%)
adams: 5.9 pts | fg 2.2/4.3 (51.2%) | 3p 0/ 0 (0.0%) | efg (51.2%) | ts (54.6%)
Jokic: 27.6 pts | fg 9.9/17.4 (56.9%) | 3p 1.7/ 4.5 (37.8%) | efg (61.8%) | ts (66.8%)
Best shooter: Jokic (66.8% TS)
```

#how to run

to be able to run this you would need python installed and it was only built in python so extra packages are'nt needed. How you can get the code is going on my github page and clicking the green code button and downloading the zip or you can just clone it with git. And for you to run it you ould just have to open a terminal 

#what was learned

Skills used:

Writing functions that take a player dictionary and return a calculated stat
Storing data as a list of dictionaries and processing every player with a for loop
Using if statements to prevent crashes from dividing by zero (like a center with 0 three-point attempts)
Finding the best value in a list by tracking a "best so far" and updating it inside a loop
Getting user input with input(), converting it with float(), and adding it to the list with .append()
Formatting clean output with f-strings and round()

Lessons from bugs you fixed:

Variables vs. dictionary keys: I got a KeyError from writing player['pts'] when pts was a variable I'd calculated, not a key in the dictionary.
Functions need to return: A function with no return gives back None, which caused a TypeError when I tried to compare it.
Order matters: Python runs top to bottom, so new data has to be added before the loops that use it.
Typed input is text: input() always returns text, so numbers need float() before you can do math with them.